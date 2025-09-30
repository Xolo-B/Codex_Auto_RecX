import sqlalchemy
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.orm import declarative_base
import pandas as pd 

# Define the base class for declarative models
Base = declarative_base()

# Define the Archive model corresponding to your schema
class Archive(Base):
    __tablename__ = 'archive'

    # Add a primary key column, as it's required for tables
    id = Column(Integer, primary_key=True, autoincrement=True)

    # Map Python attributes to the specific column names from your schema
    source_owner = Column('Source Owner', String, nullable=False)
    reason_code = Column('Reason Code', String, nullable=False)
    respondent_reason_code = Column('Respondent Reason Code', String, nullable=True)
    im_acct = Column('IM Acct', String, nullable=False)
    em_acct = Column('EM Acct', String, nullable=False)
    em = Column('EM', String, nullable=False)
    ccy = Column('CCY', String, nullable=False)
    im_local_amt = Column('IM Local Amt', String, nullable=True)
    em_local_amt = Column('EM Local Amt', String, nullable=True)
    value_date = Column('Value Date', String, nullable=False) # Consider using DateTime
    stmt_date = Column('Stmt Date', String, nullable=False) # Consider using DateTime
    trade_date = Column('Trade Date', String, nullable=True) # Consider using DateTime
    tran_code = Column('Tran Code', String, nullable=True)
    tran_description = Column('Tran Description', String, nullable=True)
    tran_purpose = Column('Tran Purpose', String, nullable=True)
    age = Column('Age', String, nullable=False) # Consider using Integer
    group_age = Column('Group Age', String, nullable=False) # Consider using Integer
    security_id = Column('Security ID', String, nullable=False)
    explanation = Column('Explanation', String, nullable=False)
    respondent_explanation = Column('Respondent Explanation', String, nullable=True)
    summary_code = Column('Summary Code', String, nullable=False)
    respondent_summary_code = Column('Respondent Summary Code', String, nullable=True)
    ref_1 = Column('Ref 1', String, nullable=True)
    ref_2 = Column('Ref 2', String, nullable=True)
    ref_3 = Column('Ref 3', String, nullable=True)
    ref_4 = Column('Ref 4', String, nullable=True)
    quantity = Column('Quantity', String, nullable=False) # Consider using Float
    im_usd_total = Column('IM USD Total', String, nullable=True) # Consider using Float
    em_usd_total = Column('EM USD Total', String, nullable=True) # Consider using Float
    base_ccy = Column('Base CCY', String, nullable=False)
    im_recon_base_ccy_amt = Column('IM Recon Base CCY Amt', String, nullable=True) # Consider using Float
    em_recon_base_ccy_amt = Column('EM Recon Base CCY Amt', String, nullable=True) # Consider using Float
    im_local_total = Column('IM Local Total', String, nullable=True) # Consider using Float
    em_local_total = Column('EM Local Total', String, nullable=True) # Consider using Float
    local_total_diff = Column('Local Total Diff', String, nullable=False) # Consider using Float
    group_indicator = Column('Group Indicator', String, nullable=False)
    primary_indicator = Column('Primary Indicator', String, nullable=False)
    bps_of_tmv = Column('BPS of TMV', String, nullable=True) # Consider using Float
    bps_of_tmv_range = Column('BPS of TMV - Range', String, nullable=True)
    security_description = Column('Security Description', String, nullable=False)
    asset_type = Column('Asset Type', String, nullable=True)
    norm_tran_code = Column('Norm Tran Code', String, nullable=True)
    orig_trade_id = Column('Orig Trade ID', String, nullable=True)
    client = Column('Client', String, nullable=False)
    service_location = Column('Service Location', String, nullable=False)
    acct_name = Column('Acct Name', String, nullable=False)
    account_type = Column('Account Type', String, nullable=True)
    group_codes = Column('Group Code(s)', String, nullable=False)
    set_name = Column('Set Name', String, nullable=False)
    message_feed_name = Column('Message Feed Name', String, nullable=False)
    parent_acct = Column('Parent Acct', String, nullable=True)
    account_manager = Column('Account Manager', String, nullable=False)
    portfolio_manager = Column('Portfolio Manager', String, nullable=True)
    broker_description = Column('Broker Description', String, nullable=True)
    as_of_date = Column('As Of Date', String, nullable=False) # Consider using DateTime
    recon_name = Column('Recon Name', String, nullable=False)
    report_run_date = Column('Report Run Date', String, nullable=False) # Consider using DateTime
    explanation_last_update_date_gmt_bst = Column('Explanation Last Update Date (GMT/BST)', String, nullable=True) # Consider using DateTime
    explanation_last_updated_by = Column('Explanation Last Updated By', String, nullable=True)
    case_explanation_last_update_date_gmt_bst = Column('Case Explanation Last Update Date (GMT/BST)', String, nullable=True) # Consider using DateTime
    case_explanation_last_updated_by = Column('Case Explanation Last Updated By', String, nullable=True)
    cash_id = Column('Cash ID', String, nullable=False)
    case_id = Column('Case ID', String, nullable=False)
    acct_sub_portfolio = Column('Acct Sub Portfolio', String, nullable=True)
    local_matching_amount = Column('Local Matching Amount', String, nullable=False) # Consider using Float
    group_usd_total = Column('Group USD Total', String, nullable=False) # Consider using Float
    absolute_usd_total_range = Column('Absolute USD Total Range', String, nullable=False)
    combined_reason_code = Column('Combined Reason Code.', String, nullable=False)
    combined_summary_code = Column('Combined Summary Code.', String, nullable=False)

     # --- NEW COLUMNS ---
    # 1. Report version datetime (you provide this value)
    report_datetime = Column('Report DateTime', DateTime, nullable=False)
    
    # 2. Record creation timestamp (database sets this automatically)
    record_created_at = Column('Record Created At', DateTime, server_default=func.now())


    def __repr__(self):
        return f"<Archive(id={self.id}, im_acct='{self.im_acct}', em_acct='{self.em_acct}')>"

# --- Main part of the script ---
if __name__ == "__main__":
    # Create an engine to connect to a new SQLite database named 'archive.db'
    # The file will be created automatically if it doesn't exist.
    db_file = 'plmcash.db'
    engine = create_engine('sqlite:///plmcash.db')

    # Create the 'archive' table in the database based on the model definition
    Base.metadata.create_all(engine)

    # --- 3. Prepare your DataFrame ---
    # In your code, you would load your actual data here.

    df = pd.DataFrame(data)


    print("\nSample DataFrame to be loaded:")
    print(df)


    # --- 4. Load the DataFrame into the SQL Table ---
    # Use the df.to_sql() method. This is the key step.
    try:
        df.to_sql(
            name='archive',          # The name of the table in the database.
            con=engine,              # The SQLAlchemy engine connection.
            if_exists='append',      # 'append': add new values. 'replace': drop table and recreate. 'fail': do nothing if table exists.
            index=False              # Do not write the DataFrame's index as a column in the SQL table.
        )
        print("\nDataFrame successfully loaded into the 'archive' table.")
    except Exception as e:
        print(f"\nAn error occurred: {e}")





    print("Database 'archive.db' and table 'archive' created successfully.")
    print(f"SQLAlchemy version: {sqlalchemy.__version__}")