import requests
import pandas as pd

response = requests.get("https://jsonplaceholder.typicode.com/posts",timeout=10)

response.raise_for_status()

data = response.json()

df = pd.DataFrame(data)

print(df.head())

df.to_csv("posts.csv",index=False)