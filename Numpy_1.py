import numpy as np
import csv

products, price, stock, discount = [], [], [], []

# 1. 讀取資料
with open("Stock_1.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        products.append(row["Product"])
        price.append(float(row["Price"]))
        stock.append([float(row["Stock_A"]), float(row["Stock_B"]), float(row["Stock_C"])])
        discount.append(float(row["Discount"]))

# 2. 轉為 NumPy 運算
products = np.array(products)
price = np.array(price)
stock = np.array(stock)
discount = np.array(discount)

total_stock = stock.sum(axis=1)
total_value = price * total_stock
discount_price = price * discount
hot, low = np.argmax(total_stock), np.argmin(total_stock)

# 3. 寫入結果
with open("Stock_OK.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["Product", "Total_Stock", "Total_Value", "Discount_Price", "Hot", "Low"])
    for i in range(len(products)):
        h = "V" if i == hot else ""
        l = "V" if i == low else ""
        w.writerow([products[i], total_stock[i], total_value[i], discount_price[i], h, l])

print("--- 執行成功！已生成 Stock_OK.csv ---")
