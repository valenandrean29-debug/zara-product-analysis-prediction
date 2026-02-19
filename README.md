# Zara Sales Volume Prediction & Analysis 📊

This project aims to analyze sales trends and predict the sales volume of Zara products using machine learning techniques. It involves exploratory data analysis (EDA), data cleaning, feature engineering, and model training.

## 🚀 Project Overview

The goal of this project is to understand the factors driving sales volume for Zara clothing items. The workflow includes:
1.  **Exploratory Data Analysis (EDA):** Understanding the dataset structure, handling missing values, and identifying outliers.
2.  **Data Cleaning:** Removing irrelevant columns, handling outliers using the IQR method, and preparing the data for modeling.
3.  **Visualization:** Analyzing sales distribution across promotions and seasonality.
4.  **Machine Learning:** Training a Linear Regression model to predict sales volume based on product attributes.

## 📂 Project Structure

-   `eda.py`: Performs initial data exploration, cleaning (e.g., outlier removal), and saves the processed dataset to `zara clothes cleaned.csv`.
-   `salesanalysis.py`: Visualizes total sales volume by **Promotion** and **Seasonal** factors using bar charts.
-   `volumeprediction.py`: Implements a Linear Regression model to predict sales volume. Includes feature encoding (One-Hot Encoding) for categorical variables.
-   `zara clothes.csv`: The raw dataset containing product information.
-   `zara clothes cleaned.csv`: The cleaned dataset used for model training.
-   `summarize.md`: A detailed report on the model's performance and findings.

## 🛠️ Technologies Used

-   **Python 3.x**
-   **Pandas:** For data manipulation and analysis.
-   **Matplotlib & Seaborn:** For data visualization.
-   **Scikit-learn:** For machine learning model building and evaluation.

## 📊 Key Findings

-   **Price Sensitivity:** Price is a significant factor, but the relationship is complex.
-   **Model Performance:** The Linear Regression model yielded an R² score of **-0.18**.
    -   *Insight:* The negative score indicates that the model struggles to generalize, primarily due to the **small dataset size (~250 rows)** and the lack of variance in key features like `Brand` (all "Zara") and `Category` (all "Clothing").
    -   *Recommendation:* Future improvements require a larger, more diverse dataset with additional features like review ratings or discount percentages.

## ⚙️ Setup & Usage

1.  **Install Dependencies:**
    ```bash
    pip install pandas matplotlib seaborn scikit-learn
    ```

2.  **Run Data Cleaning:**
    ```bash
    python eda.py
    ```
    This will generate the `zara clothes cleaned.csv` file.

3.  **Run Sales Analysis:**
    ```bash
    python salesanalysis.py
    ```
    This will display charts showing sales trends.

4.  **Run Prediction Model:**
    ```bash
    python volumeprediction.py
    ```
    This will train the model and output the performance metrics (R² score, MAE).

---
*Created by [Your Name]*
