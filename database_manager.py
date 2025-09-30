import pandas as pd
from sqlalchemy import create_engine, Column, Integer, String, DateTime, func
from sqlalchemy.orm import declarative_base, sessionmaker
from contextlib import contextmanager
from datetime import datetime

class DatabaseHandler:
    """
    A class to handle all interactions with the SQLAlchemy database.
    """
    def __init__(self, db_url: str):
        """
        Initializes the DatabaseHandler.
        Args:
            db_url (str): The database connection string (e.g., 'sqlite:///archive.db').
        """
        self.engine = create_engine(db_url)
        self._Session = sessionmaker(bind=self.engine)

    @contextmanager
    def session_scope(self):
        """Provide a transactional scope around a series of operations."""
        session = self._Session()
        try:
            yield session
            session.commit()
        except Exception as e:
            session.rollback()
            print(f"Error in session: {e}")
            raise
        finally:
            session.close()

    def setup_database(self, base):
        """
        Creates all tables in the database based on the provided Base.
        Args:
            base: The declarative base from your models.
        """
        try:
            base.metadata.create_all(self.engine)
            print("Database and tables created successfully.")
        except Exception as e:
            print(f"Error setting up database: {e}")

    def load_dataframe(self, df: pd.DataFrame, table_name: str, if_exists: str = 'append'):
        """
        Loads a pandas DataFrame into a specified table.
        Args:
            df (pd.DataFrame): The DataFrame to load.
            table_name (str): The name of the target table.
            if_exists (str): How to behave if the table already exists.
                             Options: 'fail', 'replace', 'append'. Defaults to 'append'.
        """
        try:
            df.to_sql(
                name=table_name,
                con=self.engine,
                if_exists=if_exists,
                index=False
            )
            print(f"DataFrame successfully loaded into '{table_name}' table.")
        except Exception as e:
            print(f"Error loading DataFrame: {e}")

    def add_record(self, record):
        """
        Adds a single ORM record object to the database.
        Args:
            record: An instance of an ORM model (e.g., an Archive object).
        """
        with self.session_scope() as session:
            session.add(record)
        print(f"Record {record} added successfully.")

    def query(self, model, **filters):
        """
        Queries the database for records of a given model, with optional filters.
        Args:
            model: The ORM model class to query (e.g., Archive).
            **filters: Keyword arguments to filter the query (e.g., client='Client X').
        Returns:
            A list of query result objects.
        """
        with self.session_scope() as session:
            query = session.query(model)
            if filters:
                query = query.filter_by(**filters)
            return query.all()


if __name__ == "__main__":
    # --- Initialization ---
    DB_URL = 'sqlite:///archive_managed.db'
    db_handler = DatabaseHandler(DB_URL)

    # --- Setup ---
    # Create the 'archive' table (if it doesn't exist)
    db_handler.setup_database(Base)

    # --- Loading a DataFrame ---
    report_time = datetime.now()
    data = {
        'Source Owner': ['DF Owner A', 'DF Owner B'],
        'IM Acct': ['DF_IM100', 'DF_IM101'],
        'Client': ['Client Alpha', 'Client Beta'],
        'Report DateTime': [report_time] * 2
    }
    my_df = pd.DataFrame(data)
    
    # Use the handler to load the data
    db_handler.load_dataframe(my_df, 'archive')
    
    # --- Adding a Single Record ---
    single_record = Archive(
        source_owner='Single Owner C',
        im_acct='SINGLE_IM102',
        client='Client Gamma',
        report_datetime=report_time
    )
    # Use the handler to add the record
    db_handler.add_record(single_record)

    # --- Querying Data ---
    print("\n--- Querying all records ---")
    all_archive_items = db_handler.query(Archive)
    for item in all_archive_items:
        print(item)

    print("\n--- Querying with a filter ---")
    gamma_records = db_handler.query(Archive, client='Client Gamma')
    for item in gamma_records:
        print(item)