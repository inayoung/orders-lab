import pandas as pd

orders = pd.read_csv('orders.csv')
# selected = orders
selected = orders[orders['status'] == 'paid']

print(len(selected), selected["amount"].sum())
