# 🛒 E-Commerce Customer Segmentation using Machine Learning

## 📌 Project Overview

This project analyzes customer purchasing behavior using the **Online Retail Dataset** and segments customers into different groups using **RFM (Recency, Frequency, Monetary) Analysis** and the **K-Means Clustering** algorithm.

Customer segmentation helps businesses identify valuable customers, improve retention, and create personalized marketing strategies.

---

## 🚀 Features

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Customer Purchase Analysis
- RFM Feature Engineering
- Data Standardization
- Elbow Method for Optimal Clusters
- K-Means Customer Segmentation
- Customer Segment Visualization
- Export of Segmented Customer Data

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn

---

## 📂 Project Structure

```
Ecommerce Customer Segmentation
│
├── data/
│   └── OnlineRetail.csv
│
├── images/
│   ├── top_countries.png
│   ├── quantity_distribution.png
│   ├── quantity_boxplot.png
│   ├── unitprice_distribution.png
│   ├── unitprice_boxplot.png
│   ├── monthly_orders.png
│   ├── monthly_revenue.png
│   ├── elbow_method.png
│   └── customer_segments.png
│
├── reports/
│   ├── customer_segments.csv
│   └── project_report.md
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 📊 Exploratory Data Analysis

The following visualizations were created:

- Top 10 Countries by Orders
- Quantity Distribution
- Quantity Box Plot
- Unit Price Distribution
- Unit Price Box Plot
- Monthly Orders
- Monthly Revenue

---

## 🤖 Machine Learning

### RFM Analysis

Customers were evaluated using:

- **Recency** – Days since last purchase
- **Frequency** – Number of purchases
- **Monetary** – Total amount spent

---

### Elbow Method

The Elbow Method was used to determine the optimal number of clusters.

**Optimal Number of Clusters = 3**

---

### K-Means Clustering

Customers were successfully divided into **three customer segments** based on their purchasing behavior.

---

## 📈 Results

The project generated:

- Customer Segmentation Graph
- Elbow Method Graph
- Monthly Revenue Analysis
- Monthly Orders Analysis
- Customer Segments CSV Report

---

## 📷 Project Screenshots

### Elbow Method

![Elbow Method](images/elbow_method.png)

### Customer Segmentation

![Customer Segments](images/customer_segments.png)

### Monthly Revenue

![Monthly Revenue](images/monthly_revenue.png)

## 💡 Business Benefits

This project helps businesses:

- Identify high-value customers
- Improve customer retention
- Create personalized marketing campaigns
- Increase sales through targeted promotions
- Better understand customer purchasing behavior

---

## ▶️ How to Run

1. Clone the repository.

2. Install the required libraries.

```
pip install -r requirements.txt
```

3. Run the project.

```
python main.py
```

---

## 📌 Dataset

Online Retail Dataset

---

## 👨‍💻 Author

**Rishabh Srivastav**