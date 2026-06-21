import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

# Configuration
num_transactions = 5000
start_date = datetime(2023, 1, 1)
end_date = datetime(2023, 6, 30)

# Product Catalog
products = [
    {"product_id": 1, "product_category": "Coffee", "product_type": "Brewed Coffee", "product_detail": "Drip Coffee", "unit_price": 2.50},
    {"product_id": 2, "product_category": "Coffee", "product_type": "Brewed Coffee", "product_detail": "Iced Coffee", "unit_price": 3.00},
    {"product_id": 3, "product_category": "Coffee", "product_type": "Espresso", "product_detail": "Espresso Shot", "unit_price": 2.00},
    {"product_id": 4, "product_category": "Coffee", "product_type": "Espresso", "product_detail": "Latte", "unit_price": 4.50},
    {"product_id": 5, "product_category": "Coffee", "product_type": "Espresso", "product_detail": "Cappuccino", "unit_price": 4.25},
    {"product_id": 6, "product_category": "Coffee", "product_type": "Espresso", "product_detail": "Mocha", "unit_price": 4.75},
    {"product_id": 7, "product_category": "Tea", "product_type": "Loose Leaf", "product_detail": "Earl Grey", "unit_price": 3.25},
    {"product_id": 8, "product_category": "Tea", "product_type": "Loose Leaf", "product_detail": "Green Tea", "unit_price": 3.25},
    {"product_id": 9, "product_category": "Tea", "product_type": "Tea Latte", "product_detail": "Chai Latte", "unit_price": 4.50},
    {"product_id": 10, "product_category": "Bakery", "product_type": "Pastry", "product_detail": "Croissant", "unit_price": 3.50},
    {"product_id": 11, "product_category": "Bakery", "product_type": "Pastry", "product_detail": "Muffin", "unit_price": 3.25},
    {"product_id": 12, "product_category": "Bakery", "product_type": "Pastry", "product_detail": "Scone", "unit_price": 3.00},
    {"product_id": 13, "product_category": "Bakery", "product_type": "Cookie", "product_detail": "Chocolate Chip Cookie", "unit_price": 2.50},
]

stores = [
    {"store_id": 1, "store_location": "Downtown"},
    {"store_id": 2, "store_location": "Uptown"},
    {"store_id": 3, "store_location": "Riverside"}
]

data = []

current_date = start_date
date_range = (end_date - start_date).days

for i in range(1, num_transactions + 1):
    # Random date within range
    days_offset = random.randint(0, date_range)
    tx_date = start_date + timedelta(days=days_offset)
    
    # Random time with weights for morning/afternoon rush
    hour_choices = list(range(6, 21)) # 6 AM to 8 PM
    hour_weights = [5, 10, 15, 12, 8, 5, 5, 8, 10, 8, 5, 3, 2, 2, 2] # Higher weights for 7-9 AM and 2-4 PM
    tx_hour = random.choices(hour_choices, weights=hour_weights)[0]
    tx_minute = random.randint(0, 59)
    tx_second = random.randint(0, 59)
    tx_time = f"{tx_hour:02d}:{tx_minute:02d}:{tx_second:02d}"
    
    # Store
    store = random.choice(stores)
    
    # Product
    product = random.choice(products)
    
    # Quantity (mostly 1 or 2)
    qty = random.choices([1, 2, 3, 4], weights=[70, 20, 7, 3])[0]
    
    data.append({
        "transaction_id": i,
        "transaction_date": tx_date.strftime("%Y-%m-%d"),
        "transaction_time": tx_time,
        "transaction_qty": qty,
        "store_id": store["store_id"],
        "store_location": store["store_location"],
        "product_id": product["product_id"],
        "unit_price": product["unit_price"],
        "product_category": product["product_category"],
        "product_type": product["product_type"],
        "product_detail": product["product_detail"]
    })

df = pd.DataFrame(data)

# Calculate Total Bill
df['total_bill'] = df['transaction_qty'] * df['unit_price']

# Save to CSV
df.to_csv("coffee_shop_sales.csv", index=False)
print("Dataset generated successfully: coffee_shop_sales.csv")
