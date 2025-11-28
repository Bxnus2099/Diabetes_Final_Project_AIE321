import pandas as pd
from sqlalchemy import create_engine, text
import os

# ----------------------------
# 1. CONFIG
# ----------------------------
DB_HOST = "localhost"
DB_PORT = "5433"  # <- เปลี่ยนเป็น 5433 ถ้าใช้ port mapping แบบใหม่
DB_USER = "postgres"
DB_PASSWORD = "Bonus456654"
DB_NAME = "diabetes_dataset"
TABLE_NAME = "diabetes_dataset"
SCHEMA = "raw_data"
DATASET_PATH = r"C:\Users\User\OneDrive\Documents\Diabetes_Code_AIE321\diabetes_dataset.csv"


# ----------------------------
# 2. CONNECT POSTGRES
# ----------------------------
engine = create_engine(
    f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# ----------------------------
# 3. CREATE SCHEMA IF NOT EXISTS
# ----------------------------
with engine.connect() as conn:
    conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {SCHEMA};"))
    print("Schema created or already exists.")

# ----------------------------
# 4. LOAD CSV INTO DATAFRAME
# ----------------------------
df = pd.read_csv(DATASET_PATH)
print("DataFrame loaded:", df.shape)

# ----------------------------
# 5. LOAD DATA INTO raw_data.TABLE_NAME
# ----------------------------
df.to_sql(
    TABLE_NAME,
    engine,
    schema=SCHEMA,
    if_exists="replace",   # replace / append เลือกแบบที่ต้องการ
    index=False
)

print(f"Table {SCHEMA}.{TABLE_NAME} loaded successfully!")
