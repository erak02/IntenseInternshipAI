import pandas as pd
import os
from sentence_transformers import SentenceTransformer
from sentence_transformers import util

os.chdir(os.path.dirname(os.path.abspath(__file__)))

df = pd.read_csv("data-manga.csv")
df = df.dropna(subset=['description'])

print("Loading AI model...")
model = SentenceTransformer('all-MiniLM-L6-v2')
query = "space vampires"
descriptions = df['description'].tolist()

print("Computing embeddings...")
descriptions_embeddings = model.encode(descriptions, show_progress_bar=True)

query_embedding = model.encode(query)

print("Computing similarities...")
similarities = util.cos_sim(query_embedding, descriptions_embeddings)[0]
top_50_indices = similarities.argsort(descending=True)[:50]
top_50 = df.iloc[top_50_indices.tolist()][['title', 'description']]
for i, row in top_50.iterrows():
    print(f"{row['title']}")
