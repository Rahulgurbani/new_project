import pandas as pd

class Reconciler:

    def __init__(self, transactions, settlements):
        self.transactions = transactions
        self.settlements = settlements

    def find_missing_settlements(self):
        txn_ids = set(self.transactions['txn_id'])
        settlement_ids = set(self.settlements['txn_id'])

        missing = txn_ids - settlement_ids
        return self.transactions[self.transactions['txn_id'].isin(missing)]

    def find_duplicates(self):
        duplicates = self.settlements[self.settlements.duplicated(subset=['txn_id'], keep=False)]
        return duplicates

    def find_rounding_issues(self):
        merged = pd.merge(
            self.transactions,
            self.settlements,
            on="txn_id",
            suffixes=("_txn", "_settle")
        )

        merged["diff"] = abs(merged["amount_txn"] - merged["amount_settle"])

        return merged[merged["diff"] > 0.01]

    def find_cross_month(self):
        merged = pd.merge(self.transactions, self.settlements, on="txn_id")

        merged["txn_month"] = pd.to_datetime(merged["date_x"]).dt.month
        merged["settle_month"] = pd.to_datetime(merged["date_y"]).dt.month

        return merged[merged["txn_month"] != merged["settle_month"]]

    def find_invalid_refunds(self):
        refunds = self.settlements[self.settlements["amount"] < 0]

        txn_ids = set(self.transactions["txn_id"])

        return refunds[~refunds["txn_id"].isin(txn_ids)]