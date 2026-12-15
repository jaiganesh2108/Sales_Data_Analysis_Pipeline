import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

def load_data(df):
    user = os.getenv('DB_USER')
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    database = os.getenv("DB_NAME")

    connection_string = (
        f"mysql+pymysql://{user}:{password}"
        f"@{host}:{port}/{database}"
    )

    engine = create_engine(connection_string)

    # Full refresh: clear old records before loading

    with engine.begin() as connection:
        connection.execute(text("delete from sales"))

        df.to_sql(
            name="sales",
            con=connection,
            if_exists="append",
            index=False
        )

    print("Data loaded into MySQL successfully!")