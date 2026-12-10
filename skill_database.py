import sqlite3
import pandas as pd

raw_data = {
    'id': [1, 2, 3, 3],
    'name': [' Ananya ', 'Dev', 'Kavya ', 'Kavya '],
    'gpa': ['3.8', '3.4', '3.9', '3.9']
}

df = pd.DataFrame(raw_data)

df = df.drop_duplicates()
df['name'] = df['name'].str.strip()
df['gpa'] = pd.to_numeric(df['gpa'])

conn = sqlite3.connect(':memory:')

df.to_sql('students', conn, if_exists='replace', index=False)

result = pd.read_sql_query(
    'SELECT * FROM students WHERE gpa >= ?',
    conn,
    params=(3.5,)
)

print("Cleaned Database Records:")
print(result)

conn.close()