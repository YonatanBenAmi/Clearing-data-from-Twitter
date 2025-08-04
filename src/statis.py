import pandas as pd
from get_data import GetData

class Statistics:

    def Statistics(self):
        self.get_data = GetData() # Loading DataFrame from GetData class.
    
    # <<< Returns a dictionary of the number of tweets at several positions. >>>
    def amount_tweets_on_twitter(self)->dict:
        pass

    # <<< Returns the average length of a tweet. >>>
    def average_tweet_length(self):
        pass

    # <<< Returns the number of longest selected tweets. >>>
    def the_longest_tweets(self, feature:str, num_tweets=3):
        pass

    # <<< Returns the most common words in tweets. >>>
    def the_most_common_words_in_tweets(self, num_words=10):
        pass

    # <<< Returns a dictionary with a number of words with a capital letter in several positions. >>>
    def amount_capitalized_words()->dict:
        pass