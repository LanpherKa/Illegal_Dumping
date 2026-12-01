import pandas as pd


def create_df(file):
    df = pd.read_csv(file)
    df_sorted = df.sort_values(by="count", ascending=False)
    return df_sorted

#df = create_df("data/zip_2024.csv")

def create_filtered(file, zipcode):
    df = pd.read_csv(file)
    filtered_df = df[df['zipcode'] == zipcode]
    return filtered_df

def map_df(file):
    df = pd.read_csv(file)
    lat_lon= df[['lat', 'lon']]
    return lat_lon


