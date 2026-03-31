import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_data():
    transactions = []
    settlements = []

    base_date = datetime(2025, 3, 1)

    for i in range(100):
        txn_id = f"T{i}"
        amount = round(random.uniform(100, 1000), 2)
        date = base_date + timedelta(days=random.randint(0, 25))

        transactions.append({
            "txn_id": txn_id,
            "amount": amount,
            "date": date
        })

        # normal settlement (1-2 days later)
        settlement_date = date + timedelta(days=random.randint(1, 2))

        settlements.append({
            "txn_id": txn_id,
            "amount": amount,
            "date": settlement_date
        })

    # --- Inject issues ---

    # 1. Settlement next month
    settlements.append({
        "txn_id": "T_next_month",
        "amount": 500,
        "date": datetime(2025, 4, 2)
    })

    transactions.append({
        "txn_id": "T_next_month",
        "amount": 500,
        "date": datetime(2025, 3, 30)
    })

    # 2. Duplicate settlement
    settlements.append(settlements[0])

    # 3. Refund without original
    settlements.append({
        "txn_id": "refund_1",
        "amount": -200,
        "date": base_date
    })

    # 4. Rounding issue
    transactions.append({
        "txn_id": "T_round",
        "amount": 100.005,
        "date": base_date
    })

    settlements.append({
        "txn_id": "T_round",
        "amount": 100.00,
        "date": base_date
    })

    return pd.DataFrame(transactions), pd.DataFrame(settlements)


if __name__ == "__main__":
    t, s = generate_data()
    t.to_csv("/Users/prratyush/Desktop/rahul/ai_concilialtion/data/settlements.csv", index=False)
    s.to_csv("/Users/prratyush/Desktop/rahul/ai_concilialtion/data/transactions.csv", index=False)