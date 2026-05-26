import sqlite3
from google import genai

# Gemini Client
client = genai.Client(
    api_key="AIzaSyA8oGcrWNHTQhVBOWuC0aPurAWCs7EXyEQ"
)

# Create / Connect Database
conn = sqlite3.connect("sales.db")

cursor = conn.cursor()

# Create customer table
cursor.execute("""
CREATE TABLE IF NOT EXISTS customer(
    customer_id INTEGER PRIMARY KEY,
    name TEXT,
    email TEXT,
    join_date TEXT
)
""")

# Create sales table
cursor.execute("""
CREATE TABLE IF NOT EXISTS sales(
    sale_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    product TEXT,
    amount REAL,
    sale_date TEXT,
    FOREIGN KEY(customer_id) REFERENCES customer(customer_id)
)
""")

# Insert sample customer data
cursor.execute("""
INSERT OR IGNORE INTO customer VALUES
(1,'Rahul','rahul@gmail.com','2025-01-01')
""")

# Insert sample sales data
cursor.execute("""
INSERT OR IGNORE INTO sales VALUES
(1,1,'Laptop',50000,'2025-05-01')
""")

conn.commit()

# Natural language question
question = "Show highest sales amount"

# Prompt for Gemini
prompt = f"""
Convert the following natural language question into SQL query.

Question:
{question}

Tables:

customer(
customer_id,
name,
email,
join_date
)

sales(
sale_id,
customer_id,
product,
amount,
sale_date
)

Return ONLY SQL query.
"""

# Generate SQL using Gemini
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

# Clean SQL Query
sql_query = response.text.strip()

sql_query = sql_query.replace("```sql", "")
sql_query = sql_query.replace("```", "")
sql_query = sql_query.strip()

# Print generated SQL
print("Generated SQL:")
print(sql_query)

# Execute SQL Query
try:
    result = cursor.execute(sql_query).fetchall()

    if result:
        print("\nQuery Result:")
        print(result)
    else:
        print("No results found.")

except Exception as e:
    print("Error executing query:")
    print(e)

# Close DB connection
conn.close()