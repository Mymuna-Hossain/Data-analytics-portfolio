
import pandas as pd
from sqlalchemy import create_engine

# Read cleaned CSV file
df = pd.read_csv(
    "cleaned_online_retail.csv",
    dtype={
        "InvoiceNo": str,
        "StockCode": str,
        "CustomerID": str
    },
    parse_dates=["InvoiceDate"]
)

print("CSV loaded successfully!")
print("Total rows:", len(df))

# Connect to MySQL
engine = create_engine(
    "mysql+pymysql://root:mymuna1610@localhost:3306/online_retail_analysis"
)

# Import data into existing table
df.to_sql(
    name="online_retail",
    con=engine,
    if_exists="append",
    index=False,
    chunksize=1000
)

print("Data imported successfully!")

engine.dispose()
