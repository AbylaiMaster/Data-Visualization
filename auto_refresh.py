import time
import random
import uuid
from sqlalchemy import create_engine, Table, MetaData, insert
from datetime import datetime, timedelta

DB_USER = "postgres"
DB_PASSWORD = "0000"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "data_visualization"

engine = create_engine(f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

metadata = MetaData()
orders_table = Table("olist_orders_dataset", metadata, autoload_with=engine)
reviews_table = Table("olist_order_reviews_dataset", metadata, autoload_with=engine)
payments_table = Table("olist_order_payments_dataset", metadata, autoload_with=engine)

def insert_review():
    with engine.begin() as conn:
        order = conn.execute(
            orders_table.select().order_by(orders_table.c.order_purchase_timestamp.desc())
        ).first()
        if not order:
            return
        stmt = insert(reviews_table).values(
            review_creation_date=datetime.now(),
            review_answer_timestamp=None,
            review_score=random.randint(1, 5),
            review_id=uuid.uuid4(),
            order_id=order.order_id,
            review_comment_title="Auto review",
            review_comment_message="This is an auto-generated review."
        )
        conn.execute(stmt)

def insert_payment():
    with engine.begin() as conn:
        order = conn.execute(
            orders_table.select().order_by(orders_table.c.order_purchase_timestamp.desc())
        ).first()
        if not order:
            return
        stmt = insert(payments_table).values(
            order_id=order.order_id,
            payment_sequential=random.randint(1, 3),
            payment_installments=random.choice([1, 2, 3, 4, 5, 6]),
            payment_value=round(random.uniform(10.0, 500.0), 2),
            payment_type=random.choice(["credit_card", "debit_card", "boleto", "voucher"])
        )
        conn.execute(stmt)

while True:
    insert_review()
    insert_payment()
    time.sleep(random.randint(5, 20))
