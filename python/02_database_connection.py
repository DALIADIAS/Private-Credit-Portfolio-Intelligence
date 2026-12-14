import psycopg2
from getpass import getpass

password = getpass("Enter PostgreSQL password: ")

try:
    with psycopg2.connect(
        host="localhost",
        port=5432,
        database="private_credit_intelligence",
        user="postgres",
        password=password
    ) as connection:

        with connection.cursor() as cursor:
            cursor.execute("SELECT COUNT(*) FROM loans;")
            total_loans = cursor.fetchone()[0]

            print("DATABASE CONNECTION SUCCESSFUL")
            print("Total Loans:", total_loans)

    connection.close()

except psycopg2.Error as error:
    print("DATABASE CONNECTION FAILED")
    print(error)