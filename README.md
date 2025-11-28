# Diabetes Data Pipeline (CSV → PostgreSQL → Google Sheets → Looker Studio)

โปรเจคนี้เป็นระบบอัตโนมัติ (Automated Data Pipeline) สำหรับ:
- นำเข้าข้อมูลผู้ป่วยเบาหวานจากไฟล์ `diabetes_dataset.csv`
- โหลดข้อมูลเข้า PostgreSQL
- ทำความสะอาดและแปลงข้อมูลด้วย Python
- ส่งข้อมูลชุดสุดท้ายขึ้น Google Sheets เพื่อนำไปทำ Dashboard ใน Looker Studio

---

## 1. เทคโนโลยีที่ใช้

- Python 3
- PostgreSQL (รันด้วย Docker)
- Docker & Docker Compose
- Pandas, SQLAlchemy
- Google Sheets API (ผ่าน Service Account)
- gspread, gspread-dataframe

---

## 2. โครงสร้างโปรเจค

```text
DIABETES_CODE_AIE321/
├─ postgres_data/          # โฟลเดอร์เก็บ data ของ PostgreSQL (สร้างอัตโนมัติ)
├─ venv/                   # virtual environment (สร้างจากฝั่งผู้ใช้)
├─ diabetes_dataset.csv    # ไฟล์ข้อมูลจาก Kaggle
├─ docker-compose.yml      # ไฟล์สั่งรัน Docker
├─ ingest.py               # โหลด CSV เข้า PostgreSQL (schema: raw_data)
├─ transform.py            # ทำความสะอาด + แปลงข้อมูล (schema: production)
├─ publish.py              # ส่งข้อมูลจาก PostgreSQL ขึ้น Google Sheets
├─ pipeline.py             # รัน ingest → transform → publish ให้ครบในคำสั่งเดียว
├─ requirements.txt        # รายชื่อ Python packages
├─ service_account.json    # (ไฟล์ Credentials สำหรับ Google Sheets - ห้าม commit)
└─ README.md
