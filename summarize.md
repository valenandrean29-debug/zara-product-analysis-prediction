# Linear Regression Model Performance Summary

This document summarizes the performance of the **Linear Regression** model used to predict `Sales Volume` for the Zara dataset.

## Model Results

| Model | R² Score | Mean Absolute Error (MAE) | Performance |
| :--- | :--- | :--- | :--- |
| **Linear Regression** | **-0.18** | **~689.7** | **Poor** (Slightly better than Random Forest, but still unusable) |

> **Note:** A negative R² score means the model's predictions are worse than simply drawing a horizontal line at the average sales volume.

## Why Linear Regression Failed

Even though Linear Regression is simpler and less prone to overfitting than Random Forest on small datasets, it still failed to find a valuable predictive pattern. The root causes are data-related:

### 1. Extremely Small Dataset
*   **Total Rows:** 252 (cleaned to ~247).
*   **Training Data:** Only ~197 rows (80%).
*   **Impact:** This is too small for reliable statistical modeling. The model cannot generalize.

### 2. Lack of Predictive Features (Low Variance)
Key features provided **zero information**:
*   **Brand:** 100% "Zara".
*   **Product Category:** 100% "Clothing".
*   **Currency:** 100% "USD".

The model relied heavily on **Price** and **Terms**, but these alone were insufficient to predict sales volume accurately.

### 3. Noise in Sales Data
`Sales Volume` is driven by external factors not in the dataset (marketing, trendiness, visual appeal, competitor pricing), making it inherently noisy and hard to predict with just internal product attributes.

## Recommendations for Improvement

To build a working model, focus on improving the **data**:

1.  **Increase Dataset Size:** Collect data for at least **1,000 - 5,000 products**.
2.  **Diverse Data:** Include products from **multiple brands** and **multiple categories** (e.g., Accessories, Shoes, Home) to introduce contrast.
3.  **Add Richer Features:**
    *   **Discount %**
    *   **Review Scores & Count**
    *   **Days Since Launch**
