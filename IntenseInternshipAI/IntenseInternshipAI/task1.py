import pandas as pd
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("Loading name.basics...")
person_names_df = pd.read_csv("name.basics.tsv.gz", 
                       sep='\t', 
                       usecols=['nconst', 'primaryName'], 
                       na_values='\\N')

keanu_name= person_names_df[person_names_df['primaryName'] == 'Keanu Reeves']
keanu_id = keanu_name['nconst'].values[0]

print("Loading title.principals...")
principals_df = pd.read_csv(
    "title.principals.tsv.gz",
    sep='\t',
    usecols=['tconst', 'nconst', 'category'],
    na_values='\\N')

keanu_titles = principals_df[
    (principals_df['nconst'] == keanu_id) &
    (principals_df['category'].isin(['actor', 'self']))
]['tconst']

print("Loading title.basics...")
basics_df = pd.read_csv(
    "title.basics.tsv.gz",
    sep='\t',
    usecols=['tconst', 'primaryTitle', 'titleType', 'startYear'],
    na_values='\\N')

movies_df = basics_df[basics_df['titleType'] == 'movie']
keanu_movies_df = movies_df[movies_df['tconst'].isin(keanu_titles)]

print("Loading title.ratings...")
ratings_df = pd.read_csv(
    "title.ratings.tsv.gz",
    sep='\t',
    na_values='\\N')

keanu_rated = keanu_movies_df.merge(ratings_df, on='tconst', how='inner')

threshold = keanu_rated['averageRating'].quantile(0.80)

top_20 = keanu_rated[keanu_rated['averageRating'] >= threshold]
top_20 = top_20.sort_values('averageRating', ascending=False)
print(f"Borderline rating for top 20%: {threshold}")
print(f"Number of movies in top 20%: {len(top_20)}")
for i, row in top_20.iterrows():
    print(f"{row['primaryTitle']} {row['startYear']} {row['averageRating']}")