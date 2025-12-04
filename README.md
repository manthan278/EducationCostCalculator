# 🎓 Education Cost Calculator API

This is a FastAPI-based API that calculates the **inflation-adjusted education costs** for **college (2 years)** or **university (4 years)**. It provides detailed cost breakdowns for **tuition, accommodation, food, and other expenses**.

## 🚀 Features
- RESTful API with **FastAPI**
- Calculates **future education costs** using inflation rates
- Supports **2-year (College) and 4-year (University)** programs
- JSON-based input/output
---

## 📦 Installation & Setup

### **Python Version**
```sh
python 3.12
```

### **1️⃣ Clone the Repository**
```sh
git clone https://github.com/yourusername/education-cost-api.git
cd education-cost-api
```

### **2️⃣ Create a Virtual Environment (Optional)**
```sh
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### **3️⃣ Install Dependencies**
```sh
pip install -r requirements.txt
```

### **4️⃣ Run the FastAPI Server**
```sh
fastapi dev main.py
```

- The API will be available at **`http://127.0.0.1:8000`**
- Interactive API docs: **`http://127.0.0.1:8000/docs`** 📝

---


### **5️⃣ Set Environment Variables**

Set up the following environment variables:

```sh
# Application settings
YEAR=2024

# Costs
TUITION_COLLEGE=10000.0
TUITION_UNIVERSITY=20000.0
ACCOMMODATION_COST_YEAR1=5000.0
ACCOMMODATION_COST_YEAR2_4=4000.0
FOOD_COST_YEAR1=3000.0
FOOD_COST_YEAR2_4=2500.0
OTHER_COST=1000.0

# Inflation rates
TUITION_RATE=0.03
ACCOMMODATION_RATE=0.02
FOOD_RATE=0.015
OTHER_RATE=0.01

# DATABASE URL
DATABASE_URL=
# API KEY for static authentication without login or registration of users.
API_KEY= 
```

### ** 6 Setup Alembic for Database Migrations **

```sh
# Initialize Alembic
alembic init alembic


# Create an Initial Migration

alembic revision --autogenerate -m "Initial migration"

# Apply the Migration

alembic upgrade head

```
