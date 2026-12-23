import snowflake.connector

conn = snowflake.connector.connect(
    user='alphajp',
    password='@@Jogendra26@@',
    account='vxhbisp-we59452',
    warehouse='COMPUTE_WH',
    database='COMPANY_DB',
    schema='PUBLIC'
)

cursor = conn.cursor()

cursor.execute("""select * from customers""")

rows = cursor.fetchall()

for row in rows:
    print(row)
    
cursor.close()
conn.close()