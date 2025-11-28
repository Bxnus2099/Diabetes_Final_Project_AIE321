import pandas as pd
from sqlalchemy import create_engine
import gspread
from gspread_dataframe import set_with_dataframe

# -----------------------------
# 1. Connect PostgreSQL
# -----------------------------
engine = create_engine(
    "postgresql+psycopg2://postgres:Bonus456654@localhost:5433/diabetes_dataset"
)
query = "SELECT * FROM production.diabetes_summary;"
df = pd.read_sql(query, engine)
print(f"DataFrame loaded: {df.shape[0]} rows, {df.shape[1]} columns")

# -----------------------------
# 2. Connect to Google Sheets via Service Account
# -----------------------------
gc = gspread.service_account(
    filename="C:/Users/User/OneDrive/Documents/Diabetes_Code_AIE321/service_account.json"
)

# -----------------------------
# 3. Open Google Sheet
# -----------------------------
sh = gc.open("Diabetes Dataset")
worksheet = sh.sheet1

# -----------------------------
# 4. Write DataFrame to Google Sheets
# -----------------------------
set_with_dataframe(worksheet, df)
print("DataFrame uploaded to Google Sheets successfully!")
