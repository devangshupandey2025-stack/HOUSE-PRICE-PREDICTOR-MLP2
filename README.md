# 🏠 House Price Predictor

A Machine Learning project that predicts house prices based on property area using **Linear Regression** and **Scikit-Learn**.

---

## 📌 Project Overview

House prices are often influenced by factors such as location, amenities, and property size. In this project, we focus on one of the most important features: **area (square feet)**.

Using historical housing data, a Linear Regression model is trained to learn the relationship between property area and house price. The trained model can then estimate the price of a house for any given area.

This project demonstrates the complete Machine Learning workflow, including data preparation, model training, evaluation, visualization, and user interaction.

---

## 🎯 Objectives

* Build a Linear Regression model using Scikit-Learn
* Split data into training and testing sets
* Train the model on historical housing data
* Evaluate model performance using standard regression metrics
* Predict house prices for custom user inputs
* Visualize the relationship between area and price using Matplotlib

---

## 🛠️ Technologies Used

* Python
* NumPy
* Scikit-Learn
* Matplotlib

---

## 📊 Dataset

### Feature (X)

* House Area (sq ft)

### Target (y)

* House Price (Lakhs)

Example:

| Area (sq ft) | Price (Lakhs) |
| ------------ | ------------- |
| 600          | 30            |
| 800          | 40            |
| 1000         | 52            |
| 1200         | 60            |
| 1500         | 75            |

---

## 🤖 Machine Learning Workflow

1. Data Preparation
2. Train-Test Split
3. Model Training using Linear Regression
4. Prediction on Test Data
5. Model Evaluation
6. User-Based Price Prediction
7. Data Visualization

---

## 📈 Evaluation Metrics

The model is evaluated using:

### Mean Absolute Error (MAE)

Measures the average prediction error.

### Mean Squared Error (MSE)

Measures the average squared prediction error.

### Root Mean Squared Error (RMSE)

Measures prediction error in the original unit scale.

### R² Score

Measures how well the model explains the variance in the data.

---

## 📐 Linear Regression Equation

The model learns a best-fit line of the form:

**Price = m × Area + b**

Where:

* **m** = Slope (Coefficient)
* **b** = Intercept

The learned equation is displayed after model training.

---

## 📷 Visualization

The project generates:

* Scatter Plot of Actual Data
* Regression Line showing the learned relationship

This visualization helps understand how well the model fits the data.

---

## ⚠️ Extrapolation Warning

If a user enters an area outside the range of the training dataset, the program displays a warning.

Example:

```text
Enter area in sq ft: 5000

Warning: Prediction is outside training range.
Predicted Price: 269.42 lakhs
```

This highlights an important Machine Learning concept: predictions outside the training range may be less reliable.

---

## 🚀 How to Run

### Clone the Repository

```bash
git clone <repository-url>
cd House-Price-Predictor
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Project

```bash
python code.py
```

---

## 📦 Requirements

```text
numpy
scikit-learn
matplotlib
```

---

## 💡 Sample Output

```text
<-------MODEL METRICS / EVALUATION------->

Mean Absolute Error: 2.1564
Mean Squared Error: 7.8542
Root Mean Squared Error: 2.8025
R² Score: 0.9912

<------MODEL MATHEMATICS----->

Slope: 0.0543
Intercept: -2.1178

Price = 0.0543 × Area + (-2.1178)

Enter area in sq ft: 1700

Predicted Price: 90.19 lakhs
```

---

## 🎓 Learning Outcomes

Through this project, I learned:

* Data preprocessing using NumPy
* Train-Test Splitting
* Linear Regression using Scikit-Learn
* Model evaluation using MAE, MSE, RMSE, and R² Score
* Model interpretation using coefficients and intercepts
* Data visualization with Matplotlib
* Building an end-to-end Machine Learning project

---

## 📁 Project Structure

```text
House-Price-Predictor/
│
├── code.py
├── requirements.txt
├── README.md
└── images/
    └── graph.png
```

---

![Regression Graph](images/Figure_1.png)

## 👨‍💻 Author

Built as part of my Machine Learning learning journey using Python, NumPy, Matplotlib, and Scikit-Learn.
