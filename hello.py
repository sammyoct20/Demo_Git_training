##test the file changes - test data - This file changed to check the merge feature

def greet(name):
    return f"Hello, {name}!"
 
print(greet("GitHub"))


import os

# Test the file changes
# This file changed to check the merge feature

def greet(name):
    return f"Hello, {name}!"

# Get DB_Pwd supplied by GitHub Actions
db_password = os.environ["DB_Pwd"]

print(greet("GitHub"))

if db_password:
    print("Database password received successfully.")

# Use db_password when making your database connection
# Never print db_password
