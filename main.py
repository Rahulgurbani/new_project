import pandas as pd
from src.reconciler import Reconciler

transactions = pd.read_csv("/Users/prratyush/Desktop/rahul/ai_concilialtion/data/settlements.csv")
settlements = pd.read_csv("/Users/prratyush/Desktop/rahul/ai_concilialtion/data/settlements.csv")

reconciler = Reconciler(transactions, settlements)

print("\nMissing Settlements:")
print(reconciler.find_missing_settlements())

print("\nDuplicates:")
print(reconciler.find_duplicates())

print("\nRounding Issues:")
print(reconciler.find_rounding_issues())

print("\nCross Month Settlements:")
print(reconciler.find_cross_month())

print("\nInvalid Refunds:")
print(reconciler.find_invalid_refunds())