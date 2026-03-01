# 🚗 Car Price Predictor

A Streamlit web app that predicts used car prices using an XGBoost regression model trained on the Car Price Prediction dataset.

---

## 📁 Project Structure

```
project/
├── app.py                    # Streamlit UI
├── car_price_model.pkl       # Exported trained model (you generate this)
├── car_price_prediction.csv  # Original dataset (only needed for training)
├── car_price.ipynb           # Training notebook
└── README.md
```

---

## ⚙️ Setup & Installation

### 1. Clone or download the project

```bash
git clone https://github.com/your-username/car-price-predictor.git
cd car-price-predictor
```

### 2. Install dependencies

```bash
pip install streamlit xgboost scikit-learn pandas numpy
```

Or use a requirements file:

```bash
pip install -r requirements.txt
```

**requirements.txt**
```
streamlit
xgboost
scikit-learn
pandas
numpy
```

---

## 🧠 Export the Trained Model

Before running the app, export the trained model from your Jupyter notebook by adding this cell at the end of `car_price.ipynb` and running it:

```python
import pickle

with open("car_price_model.pkl", "wb") as f:
    pickle.dump(best_model, f)

print("Model saved successfully!")
```

Make sure `car_price_model.pkl` is placed in the same directory as `app.py`.

---

## 🚀 Running the App

```bash
streamlit run app.py
```

The app will open automatically in your browser at `http://localhost:8501`.

---

## 🔍 Features Used for Prediction

| Feature | Type | Description |
|---|---|---|
| Manufacturer | Categorical | Car brand (e.g. TOYOTA, BMW) |
| Category | Categorical | Body type (e.g. Sedan, Jeep, Hatchback) |
| Gear Box Type | Categorical | Transmission (Automatic, Manual, etc.) |
| Drive Wheels | Categorical | 4x4, Front, or Rear |
| Engine Volume | Numeric | Engine size in litres |
| Mileage | Numeric | Distance driven in km |
| Cylinders | Numeric | Number of engine cylinders |
| Doors | Numeric | Number of doors |
| Airbags | Numeric | Number of airbags |
| Leather Interior | Binary | Yes / No |
| Car Age | Numeric | Derived from production year (2025 − year) |

> **Note:** Fuel type, Color, Wheel side, Levy, Model, and ID were dropped during preprocessing.

---

## 📊 Model Performance

| Metric | Value |
|---|---|
| Algorithm | XGBoost Regressor |
| Tuning | GridSearchCV (5-fold CV) |
| Best Parameters | `learning_rate=0.1`, `max_depth=7`, `n_estimators=200`, `subsample=0.8` |
| R² Score | ~0.76 |
| MAE | ~$3,576 |

---

## 🖥️ App Demo

- Fill in car details using the form on the left and right columns
- Click **Predict Price** to get an estimated market value
- Expand **Input Summary** to review all entered values
- If the model file is missing, the app runs in demo mode with a placeholder result

---

## 📌 Notes

- The model was trained on a Georgian used car dataset, so predictions are most accurate for that market range
- Price outliers were likely removed during preprocessing — very exotic or rare vehicles may give less accurate estimates
- The app computes **Car Age** automatically from the production year you enter

---

## 📜 License

MIT License. Free to use and modify.