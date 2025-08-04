import pandas as pd 

class GetData:

    df = pd.read_csv('data/tweets_dataset.csv') # Loading CSV file into DataFrame.

    # <<< Return the DataFrame >>>
    def get_df(self):
        return self.df
    
    



