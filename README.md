 Data Immersion & Wrangling Project

Project Overview

This project focuses on "Data Immersion and Data Wrangling", the first and most important stage of any data analytics workflow. The objective is to transform raw sales data into a clean, consistent, and analysis-ready dataset by performing data profiling, quality assessment, cleaning, and feature engineering using Python and Pandas.

 Objectives:

* Understand the structure of the provided dataset.
* Assess data quality by identifying missing values, duplicates, inconsistent formatting, and data type issues.
* Clean and preprocess the data.
* Create additional useful features for analysis.
* Export a final cleaned dataset for further analytics.

Dataset Information:

The dataset contains sales transaction records with customer and product information.

 Columns

| Column Name   | Description                      |
| ------------- | -------------------------------- |
| Order_ID      | Unique identifier for each order |
| Order_Date    | Date when the order was placed   |
| Customer_ID   | Unique customer identifier       |
| Customer_Name | Customer's name                  |
| Age           | Customer age                     |
| Gender        | Customer gender                  |
| City          | Customer city                    |
| Product       | Product purchased                |
| Category      | Product category                 |
| Quantity      | Number of units purchased        |
| Unit_Price    | Price per unit                   |
| Total_Sales   | Total sales amount               |

 Technologies Used

* Python 3.x
* Jupyter Notebook
* Pandas
* NumPy
* Matplotlib
* OpenPyXL

Project Workflow

 1. Data Access & Familiarization:

* Loaded the Excel dataset
* Explored dataset structure
* Identified rows and columns
* Reviewed data types
* Created a data dictionary

2. Data Quality Assessment:

* Checked missing values
* Identified duplicate records
* Validated data types
* Detected inconsistent values
* Examined potential outliers

3. Data Cleaning:

* Removed duplicate records
* Filled missing values
* Standardized text formatting
* Converted date columns
* Trimmed extra spaces
* Corrected inconsistent values

 4. Feature Engineering

Created new features including:

* Year
* Month
* Day
* Age Group
* Revenue Category
 5. Data Analysis

Performed basic exploratory analysis including:

* Total Revenue
* Top Selling Products
* Category-wise Sales
* City-wise Sales
* Monthly Sales Trend

 Project Structure

```text
Task-1/
│
├── ApexPlanet_DataAnalytics_Dataset.xlsx
├── Data_Immersion_Wrangling_Project.ipynb
├── Data_Dictionary.xlsx
├── Cleaned_Sales_Dataset.csv
├── README.md
```

 Output Files:

* Cleaned_Sales_Dataset.csv
* Data_Dictionary.xlsx
* Data_Immersion_Wrangling_Project.ipynb

 Key Skills Demonstrated:

* Data Cleaning
* Data Wrangling
* Data Profiling
* Exploratory Data Analysis (EDA)
* Feature Engineering
* Python Programming
* Pandas
* Data Visualization
 Learning Outcomes:

Through this project, the following skills were developed:

* Understanding real-world datasets
* Handling missing and duplicate data
* Standardizing inconsistent records
* Performing feature engineering
* Preparing datasets for business analytics and machine learning

Future Enhancements:

* Interactive dashboard using Power BI or Tableau
* Automated data quality reporting
* Advanced statistical analysis
* Predictive sales forecasting using Machine Learning
