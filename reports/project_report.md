# E-Commerce Customer Segmentation using Machine Learning

## Objective

The objective of this project is to segment customers based on their purchasing behavior using RFM (Recency, Frequency, Monetary) analysis and the K-Means clustering algorithm. This helps businesses identify different customer groups and make better marketing decisions.

---

# Dataset

Dataset Used: Online Retail Dataset

The dataset contains customer transactions including:

- Invoice Number
- Stock Code
- Description
- Quantity
- Invoice Date
- Unit Price
- Customer ID
- Country

---

# Data Cleaning

The following preprocessing steps were performed:

- Removed rows with missing Customer IDs
- Removed duplicate records
- Removed cancelled orders
- Removed records with zero or negative Quantity
- Removed records with zero or negative Unit Price
- Converted InvoiceDate into DateTime format

---

# Exploratory Data Analysis (EDA)

Several visualizations were created to understand customer purchasing behavior.

## Observation 1 – Top Countries

The dataset is highly dominated by customers from the United Kingdom. This indicates that most transactions were made in the UK, while customers from other countries contributed only a small percentage of the total orders.

---

## Observation 2 – Quantity Distribution

The Quantity distribution shows that most orders contain small purchase quantities, while a few transactions involve very large quantities, resulting in a right-skewed distribution.

---

## Observation 3 – Quantity Box Plot

The Quantity box plot shows the presence of several outliers. Most transactions involve small purchase quantities, while a few transactions contain unusually large quantities, representing bulk purchases. Negative quantities, which represented returned or cancelled orders, were removed during the data cleaning process.

---

## Observation 4 – Unit Price Distribution

Most products have relatively low prices, while only a few products are sold at very high prices, resulting in a positively skewed distribution.

---

## Observation 5 – Unit Price Box Plot

The UnitPrice box plot contains several outliers. Most products have relatively low prices, while a few products have exceptionally high prices. Records with zero or negative prices were removed during the data cleaning stage to improve data quality.

---

## Observation 6 – Monthly Orders

The monthly orders graph shows fluctuations in customer purchasing activity across different months. Some months experienced noticeably higher order volumes, indicating seasonal demand.

---

## Observation 7 – Monthly Revenue

The monthly revenue graph shows variations in revenue over time. Certain months generated significantly higher revenue, suggesting periods of increased customer spending.

---

# Feature Engineering

The following new features were created:

- Total Revenue
- Recency
- Frequency
- Monetary

These features were used to build the RFM model.

---

# Customer Segmentation

The Elbow Method was used to determine the optimal number of clusters.

## Observation

The Elbow Method graph shows a clear bend around K = 3. Therefore, three clusters were selected for K-Means clustering.

---

## K-Means Clustering

Customers were successfully divided into three groups based on:

- Recency
- Frequency
- Monetary Value

The customer segmentation graph clearly visualizes these groups.

---

# Conclusion

This project successfully performed customer segmentation using RFM analysis and the K-Means clustering algorithm.

After cleaning the dataset and conducting exploratory data analysis, customer behavior was analyzed based on Recency, Frequency, and Monetary values. The Elbow Method identified three optimal clusters, allowing customers to be grouped into meaningful segments.

These customer segments can help businesses:

- Identify high-value customers
- Improve customer retention
- Design personalized marketing campaigns
- Increase revenue through targeted promotions

Overall, this project demonstrates how machine learning can be used to analyze customer purchasing behavior and support data-driven business decisions.