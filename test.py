from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:postgres@localhost:5432/sales_dw"
)

try:
    conn = engine.connect()
    print("Connected Successfully!")
    conn.close()
except Exception as e:
    print("Connection Failed")
    print(e)