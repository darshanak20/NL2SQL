import sqlite3

connection = sqlite3.connect('student.db')

# create a cursor object
cursor = connection.cursor()

table_info = """
CREATE TABLE STUDENT (
    NAME VARCHAR(25),
    CLASS VARCHAR(25),
    SECTION VARCHAR(25),
    MARKS INT
)
"""

cursor.execute(table_info)
cursor.execute("INSERT INTO STUDENT VALUES('Krish','Data Science','A',90)")
cursor.execute("INSERT INTO STUDENT VALUES('Sudhanshu','Data Science','B',100)")
cursor.execute("INSERT INTO STUDENT VALUES('Darius','Data Science','A',86)")
cursor.execute("INSERT INTO STUDENT VALUES('Vikash','DEVOPS','A',50)")
cursor.execute("INSERT INTO STUDENT VALUES('Dipesh','DEVOPS','A',35)")

connection.commit()

# Display all records
print("The inserted records are:")

data = cursor.execute("SELECT * FROM STUDENT")

for row in data:
    print(row)

connection.commit()
connection.close()

