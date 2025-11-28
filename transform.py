import pandas as pd
from sqlalchemy import create_engine, text

# Database connection
DB_USER = "postgres"
DB_PASSWORD = "Bonus456654"
DB_HOST = "localhost"
DB_PORT = "5433"
DB_NAME = "diabetes_dataset"

engine = create_engine(f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

# อ่าน table จาก schema raw_data
table_name = "diabetes_dataset"
schema_raw = "raw_data"

with engine.connect() as conn:
    df = pd.read_sql(f"SELECT * FROM {schema_raw}.{table_name}", conn)

print("Data loaded:", df.shape)

# -----------------------------
# แปลง type และจัดการ Missing Values
# -----------------------------
df['year'] = df['year'].astype(int)
df['age'] = df['age'].astype(float)
df['bmi'] = pd.to_numeric(df['bmi'], errors='coerce')

df.fillna({
    'bmi': df['bmi'].mean(),
    'hbA1c_level': df['hbA1c_level'].mean(),
    'blood_glucose_level': df['blood_glucose_level'].mean()
}, inplace=True)

# สร้างคอลัมน์ใหม่ (optional)
df['age_group'] = pd.cut(df['age'], bins=[0, 18, 35, 50, 65, 100], labels=['0-18','19-35','36-50','51-65','65+'])
df['high_risk'] = ((df['hypertension'] == 1) | (df['heart_disease'] == 1)).astype(int)

# -----------------------------
# เขียนข้อมูลเต็ม 16 คอลัมน์กลับ PostgreSQL
# -----------------------------
schema_prod = "production"
table_prod = "diabetes_summary"

with engine.connect() as conn:
    conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema_prod}"))
    conn.commit()

# เขียน DataFrame ทั้งหมด (16 columns) ลง production schema
df.to_sql(table_prod, engine, schema=schema_prod, if_exists='replace', index=False)
print(f"Full data saved to {schema_prod}.{table_prod} ({df.shape[1]} columns)")
