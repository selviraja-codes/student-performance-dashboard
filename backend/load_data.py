import pandas as pd
import mysql.connector
from config import Config

# Load CSV
df = pd.read_csv('data/students.csv')

# Connect to MySQL
conn = mysql.connector.connect(
    host=Config.DB_HOST,
    user=Config.DB_USER,
    password=Config.DB_PASSWORD,
    database=Config.DB_NAME
)

cursor = conn.cursor()

# Insert data
for _, row in df.iterrows():
    cursor.execute("""
        INSERT INTO students (
            gender, race_ethnicity, parental_level_of_education,
            lunch, test_preparation_course,
            math_score, reading_score, writing_score
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    """, tuple(row))

conn.commit()
cursor.close()
conn.close()

print("Data inserted successfully!")