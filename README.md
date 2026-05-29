# Internship AI Tasks

Three Python-based AI and data analysis tasks completed as part of an internship application.


## Technologies
- Python 3.10
- pandas
- scikit-learn
- sentence-transformers
- seaborn
- matplotlib
- numpy


## Datasets
- **Task 1** – IMDB dataset: https://datasets.imdbws.com/
- **Task 2** – Manga query dataset: https://huggingface.co/datasets/Madnesss/manga-query/tree/main
- **Task 3** – Walmart sales dataset: https://huggingface.co/datasets/Ammok/walmart_sales_prediction/tree/main


## Setup

1. **Install dependencies**:
   ```
   pip install pandas (task1, task2, task3)
   pip install sentence-transformers (task2)
   pip install scikit-learn  (task3)
   pip install seaborn (task3)
   pip install matplotlib (task3)
   pip install numpy (task3)
   ```

2. **Download datasets** and place them in the same folder as the .py files:
   - Task 1: download `name.basics.tsv.gz`, `title.basics.tsv.gz`, `title.principals.tsv.gz`, `title.ratings.tsv.gz` files from https://datasets.imdbws.com/
   - Task 2: download `data-manga.csv` from the HuggingFace page
   - Task 3: download `Walmart.csv` from the HuggingFace page

3. **Run each task**:
   ```
   python task1.py
   python task2.py
   python task3.py
   ```


## Hardest Part

The part I spent most time on was finding the right libraries for each task, as there are many options.

**Task 1** was slightly confusing because I had to work with 4 DataFrames at the same time, each requiring the right columns to be extracted and merged.

**Task 2** required some time to understand how the SentenceTransformer model works and how text gets converted into vectors for comparing with other vectors.

**Task 3** was probably the hardest task, required a lot of math operations and finding the right libraries for visualization was quite difficult.
