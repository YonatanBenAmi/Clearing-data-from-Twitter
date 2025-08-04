import pandas as pd
from get_data import GetData

class Statistics:

    def __init__(self):
        self.get_data = GetData() # Loading DataFrame from GetData class.
    

    # <<< Returns the number of tweets in a category. >>> (1)
    def get_amount_tweets_by_category(self, category)->int:
        column = self.get_data.get_column()
        return column.value_counts()[category]

    # <<< Returns the number of tweets with an empty category. >>> (1)
    def get_amount_tweets_empty_biased(self)->int:
        column = self.get_data.get_column()
        return column.isnull().sum()
    
    # <<< Returns a dictionary of the number of tweets at several positions. >>> (1)
    def amount_tweets_on_twitter(self)->dict:
        dict_amount_tweets = {"by category (0)": self.get_amount_tweets_by_category(0) ,
                             "by category (1)": self.get_amount_tweets_by_category(1) ,
                              "empty biased": self.get_amount_tweets_empty_biased(),
                              "total": self.get_data.get_column().count()}
        return dict_amount_tweets
    
    # <<< Returns the average length (words) of a tweet by cetegory. >>> (2)
    def get_average_tweet_length_by_category(self, category):
        df = self.get_data.get_df()
        df = df[['Biased',"Text"]].groupby("Biased").get_group(category)["Text"]
        count_words = 0
        count_row = df.count()
        for i in df:
            count_words += len(i.split())
        return count_words // count_row
        
        
    # <<< Returns the average length (words) of a tweet. >>> (2)
    def average_tweet_length(self)->dict:
        dict_avg_tweet = {"by_category_0": self.get_average_tweet_length_by_category(0),
                          "by_category_1": self.get_average_tweet_length_by_category(1),
                          "total": (self.get_average_tweet_length_by_category(0) + self.get_average_tweet_length_by_category(1)) // 2}
        return dict_avg_tweet

    # <<< Returns the number of longest selected tweets. >>> (3)
    def the_longest_tweets(self, category, num_tweets=3):
        df = self.get_data.get_df()
        df = df[['Biased',"Text"]].groupby("Biased").get_group(category)["Text"]
        longest_tweets = df.sort_values(ascending=False).head(3)
        return longest_tweets



    # <<< Returns the most common words in tweets. >>>
    def the_most_common_words_in_tweets(self, num_words=10):
        pass

    # <<< Returns a dictionary with a number of words with a capital letter in several positions. >>>
    def amount_capitalized_words()->dict:
        pass

a = Statistics()

print(a.the_longest_tweets(0))