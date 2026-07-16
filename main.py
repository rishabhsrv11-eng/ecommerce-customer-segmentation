import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("===== STARTING PROGRAM =====")

# Load dataset
df = pd.read_csv("data/OnlineRetail.csv", encoding="ISO-8859-1")

# Remove rows with missing CustomerID
df = df.dropna(subset=["CustomerID"])

# Remove duplicate rows
df = df.drop_duplicates()
print("Dataset Shape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nFirst 5 Rows:")
print(df.head())
plt.figure(figsize=(10,6))

top_countries = df["Country"].value_counts().head(10)

sns.barplot(
    x=top_countries.values,
    y=top_countries.index
)

plt.title("Top 10 Countries by Number of Orders")
plt.xlabel("Number of Orders")
plt.ylabel("Country")
plt.savefig("images/top_countries.png")
plt.show()



# Write the next EDA code here
# --------------------------

# Example
print(df.describe())
# plt.figure(figsize=(8,5))
# sns.histplot(df["Quantity"], bins=50)

# plt.title("Distribution of Quantity")
# plt.xlabel("Quantity")
# plt.ylabel("Frequency")

plt.show()
# Distribution of Quantity

plt.figure(figsize=(8,5))

sns.histplot(df["Quantity"], bins=50)

plt.title("Distribution of Quantity")

plt.xlabel("Quantity")

plt.ylabel("Frequency")
plt.savefig("images/quantity_distribution.png")
plt.show()

# Box Plot of Quantity

plt.figure(figsize=(8,5))

sns.boxplot(x=df["Quantity"])

plt.title("Box Plot of Quantity")

plt.xlabel("Quantity")
plt.savefig("images/quantity_boxplot.png")
plt.show()

# Distribution of Unit Price

plt.figure(figsize=(8,5))

sns.histplot(df["UnitPrice"], bins=50)

plt.title("Distribution of Unit Price")

plt.xlabel("Unit Price")

plt.ylabel("Frequency")
plt.savefig("images/unitprice_distribution.png")
plt.show()

 #Box Plot of Unit Price

plt.figure(figsize=(8,5))

sns.boxplot(x=df["UnitPrice"])

plt.title("Box Plot of Unit Price")

plt.xlabel("Unit Price")
plt.savefig("images/unitprice_boxplot.png")
plt.show()

# Convert InvoiceDate to datetime
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
# Create Month column
df["Month"] = df["InvoiceDate"].dt.to_period("M")
monthly_orders = df.groupby("Month")["InvoiceNo"].count()
plt.figure(figsize=(10,5))

monthly_orders.plot(kind="line", marker="o")

plt.title("Monthly Number of Orders")
plt.xlabel("Month")
plt.ylabel("Number of Orders")

plt.xticks(rotation=45)
plt.savefig("images/monthly_orders.png")
plt.show()

# Monthly Revenue

df["Revenue"] = df["Quantity"] * df["UnitPrice"]

monthly_revenue = df.groupby("Month")["Revenue"].sum()

plt.figure(figsize=(10,5))

monthly_revenue.plot(marker='o')

plt.title("Monthly Revenue")

plt.xlabel("Month")

plt.ylabel("Revenue")

plt.xticks(rotation=45)
plt.savefig("images/monthly_revenue.png")
plt.show()

 #Remove cancelled invoices
df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]

# Remove negative or zero Quantity
df = df[df['Quantity'] > 0]

# Remove negative or zero UnitPrice
df = df[df['UnitPrice'] > 0]

print(df.shape)
# Create TotalPrice
df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

print(df[["Quantity","UnitPrice","TotalPrice"]].head())
# Create TotalPrice
df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]

print(df[["Quantity","UnitPrice","TotalPrice"]].head())
# Create reference date
reference_date = df["InvoiceDate"].max() + pd.Timedelta(days=1)

print("Reference Date:", reference_date)
# Create RFM table
rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (reference_date - x.max()).days,
    "InvoiceNo": "nunique",
    "TotalPrice": "sum"
})
lambda x: (reference_date - x.max()).days
rfm.columns = ["Recency", "Frequency", "Monetary"]
print(rfm.head())
rfm = df.groupby("CustomerID").agg({
    "InvoiceDate": lambda x: (reference_date - x.max()).days,
    "InvoiceNo": "nunique",
    "TotalPrice": "sum"
})

rfm.columns = ["Recency", "Frequency", "Monetary"]

print(rfm.head())
print(rfm.head())

print(rfm.describe())
plt.figure(figsize=(8,5))
sns.histplot(rfm["Recency"], bins=30)

plt.title("Distribution of Recency")
plt.xlabel("Recency (Days)")
plt.ylabel("Number of Customers")

plt.show()
plt.figure(figsize=(8,5))
sns.histplot(rfm["Frequency"], bins=30)

plt.title("Distribution of Frequency")
plt.xlabel("Frequency")
plt.ylabel("Number of Customers")

plt.show()
plt.figure(figsize=(8,5))
sns.histplot(rfm["Monetary"], bins=30)

plt.title("Distribution of Monetary")
plt.xlabel("Amount Spent")
plt.ylabel("Number of Customers")

plt.show()
plt.figure(figsize=(15,5))

plt.subplot(1,3,1)
sns.boxplot(x=rfm["Recency"])
plt.title("Recency")

plt.subplot(1,3,2)
sns.boxplot(x=rfm["Frequency"])
plt.title("Frequency")

plt.subplot(1,3,3)
sns.boxplot(x=rfm["Monetary"])
plt.title("Monetary")

plt.show()
from sklearn.preprocessing import StandardScaler

# Create scaler
scaler = StandardScaler()

# Scale the RFM data
rfm_scaled = scaler.fit_transform(rfm)

print(rfm_scaled[:5])
from sklearn.cluster import KMeans

inertia = []

for k in range(1, 11):
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    kmeans.fit(rfm_scaled)
    inertia.append(kmeans.inertia_)

print(inertia)

plt.figure(figsize=(8,5))
plt.plot(range(1,11), inertia, marker="o")

plt.title("Elbow Method")
plt.xlabel("Number of Clusters")
plt.ylabel("Inertia")

plt.grid(True)
plt.savefig("images/elbow_method.png")
plt.show()

# Apply K-Means
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)

rfm["Cluster"] = kmeans.fit_predict(rfm_scaled)

print(rfm.head())
print(rfm.groupby("Cluster").mean())
print(rfm.groupby("Cluster").mean())
plt.figure(figsize=(8,6))

sns.scatterplot(
    data=rfm,
    x="Frequency",
    y="Monetary",
    hue="Cluster",
    palette="Set1"
)

plt.title("Customer Segments")
plt.savefig("images/customer_segments.png")
plt.show()

rfm.to_csv("reports/customer_segments.csv")
print("Customer segments saved successfully!")