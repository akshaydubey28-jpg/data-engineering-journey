import pandas as pd
import sqlite3
#python dataframe to sqlite database
data = {
    "name": ["akshay", "sachin", "rohit", "virat"],
    "stock": [100, 200, 300, 400],
    "sector": ["it", "finance", "healthcare", "entertainment"],
    "returns": [10, 20, 30, 40],
    "invetment": [1000, 2000, 3000, 4000],
}
df = pd.DataFrame(data)
conn = sqlite3.connect("data.db")
#create a table in the database
# 2. SQLite database mein table bana ke save karo
conn = sqlite3.connect("practice.db")
df.to_sql("employees", conn, if_exists="replace", index=False)
conn.close()

print("Table ready!")
print(df)