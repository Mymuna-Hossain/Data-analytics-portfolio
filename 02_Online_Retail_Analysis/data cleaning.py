import pandas as pd

# Load dataset
df = pd.read_excel("Online Retail.xlsx")

# Show first 5 rows
print(df.head())

# Show dataset information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nMissing Values:")
print(df.isnull().sum())
# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())
# Remove duplicate rows
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print("Total Rows:", len(df))

print("Remaining Duplicates:", df.duplicated().sum())
# Remove duplicate rows
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print("Total Rows:", len(df))

print("Remaining Duplicates:", df.duplicated().sum())
# Check missing values percentage
missing_percentage = (df.isnull().sum() / len(df)) * 100

print("\nMissing Values Percentage:")
print(missing_percentage)
# Remove rows with missing Description
df = df.dropna(subset=['Description'])

print("\nAfter Handling Missing Description:")
print("Total Rows:", len(df))

print("\nRemaining Missing Values:")
print(df.isnull().sum())

# Check cancelled orders
cancelled_orders = df[df['InvoiceNo'].astype(str).str.startswith('C')]

print("\nCancelled Orders:")
print("Total Cancelled Transactions:", len(cancelled_orders))

print("\nSample Cancelled Orders:")
print(cancelled_orders.head())
# Separate Cancelled and Normal Orders

cancelled_orders = df[df['InvoiceNo'].astype(str).str.startswith('C')]

normal_orders = df[~df['InvoiceNo'].astype(str).str.startswith('C')]

print("\nNormal Transactions:", len(normal_orders))
print("Cancelled Transactions:", len(cancelled_orders))
# Remove Cancelled Orders from Main Dataset

df = normal_orders.copy()

print("\nAfter Removing Cancelled Orders:")
print("Total Rows:", len(df))
# Check Invalid Values

print("\nNegative Quantity:", (df['Quantity'] < 0).sum())

print("Zero Quantity:", (df['Quantity'] == 0).sum())

print("Negative UnitPrice:", (df['UnitPrice'] < 0).sum())

print("Zero UnitPrice:", (df['UnitPrice'] == 0).sum())

# Check Negative Quantity Records

negative_quantity = df[df['Quantity'] < 0]

print("\nNegative Quantity Records:")
print(negative_quantity.head(10))

print("\nTotal Negative Quantity Records:", len(negative_quantity))
# Display Important Columns of Negative Quantity Records

print(negative_quantity[['InvoiceNo', 'Description', 'Quantity', 'UnitPrice']].head(10))

# Remove Negative Quantity and Negative UnitPrice

df = df[
    (df['Quantity'] >= 0) &
    (df['UnitPrice'] >= 0)
].copy()

print("\nAfter Removing Negative Values:")
print("Total Rows:", len(df))

print("Negative Quantity:", (df['Quantity'] < 0).sum())
print("Negative UnitPrice:", (df['UnitPrice'] < 0).sum())
# Create Revenue Column

df['Revenue'] = df['Quantity'] * df['UnitPrice']

print("\nRevenue Column Added:")
print(df[['Quantity', 'UnitPrice', 'Revenue']].head())

# Export Cleaned Dataset

df.to_csv("cleaned_online_retail.csv", index=False)

print("\nCleaned Dataset Exported Successfully!")