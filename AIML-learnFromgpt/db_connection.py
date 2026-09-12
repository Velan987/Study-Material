#!/usr/bin/env python3

import psycopg2


# Replace these values with your local PostgreSQL connection details.
DB_HOST = "10.126.112.3"
DB_PORT = 5432
DB_NAME = "testdatabase"
DB_USER = "postgres"
DB_PASSWORD = "b7?b2g^v\7{9T"
DB_SSLMODE = "disable"


def main():
    connection = None
    try:
        connection = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            dbname=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD,
            sslmode=DB_SSLMODE,
            connect_timeout=10,
        )

        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()

        if result == (1,):
            print("PostgreSQL connection successful")
        else:
            print(f"Connection succeeded, but SELECT 1 returned: {result}")
    except Exception as error:
        print(f"PostgreSQL connection failed: {error}")
        raise SystemExit(1)
    finally:
        if connection is not None:
            connection.close()


if __name__ == "__main__":
    main()
