# Customer Churn Prediction API

## Project Overview

This project is the deployment part of the Customer Churn Intelligence project.

In Part 3 a churn prediction model was trained using customer behaviour transaction history engagement metrics and support data. In this part the trained model is exposed through a FastAPI service so predictions can be generated in real time.

The API can be used by CRM systems retention teams or other applications that need churn risk predictions.

The API returns:

* Churn probability
* Predicted class
* Risk level
* Simple risk explanation

---

## Project Structure

```text id="fdh82a"
Part4/
├── app/
│   └── main.py
├── tests/
│   └── test_api.py
├── model.pkl
├── requirements.txt
├── monitoring_plan.md
└── README.md
```

---

## Model Information

**Model Type**

* Logistic Regression

**Target Variable**

```text id="lmd8ka"
churn_next_60d
```

**Prediction Threshold**

```text id="fka61p"
0.40
```

**Output Classes**

```text id="h7w3gk"
0 = Non-Churn
1 = Churn
```

---

## Installation

Install the required packages:

```bash id="e7x12u"
pip install -r requirements.txt
```

---

## Running the API

Move into the project directory:

```bash id="qt7yfm"
cd Part4
```

Start the FastAPI server:

```bash id="lm4c9w"
uvicorn app.main:app --reload
```

The API should start on:

```text id="d7n4c1"
http://127.0.0.1:8000
```

Interactive API docs are available at:

```text id="r4vb71"
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### GET /health

Simple health check endpoint.

Example response:

```json id="5cp66h"
{
  "status": "ok"
}
```

---

### POST /predict

Predict churn risk for a single customer.

The endpoint accepts customer information and returns:

* Churn probability
* Predicted class
* Risk level
* Risk explanation

Example response:

```json id="h8s6po"
{
  "churn_probability": 0.0726,
  "predicted_class": 0,
  "risk_level": "low",
  "risk_explanation": "Customer currently appears relatively stable."
}
```

---

### POST /batch_predict

Generate predictions for multiple customers in a single request.

**Input**

Array of customer records.

**Output**

Array of prediction results.

This endpoint is useful when scoring larger customer groups instead of sending requests one by one.

---

## Running Tests

Run the test suite using:

```bash id="4m2hyo"
pytest tests/test_api.py
```

Current tests include:

* Health endpoint test
* Single prediction test
* Batch prediction test

---

## Input Validation

The API uses Pydantic models for request validation.

Validation covers:

* Required fields
* Data types
* Request structure

Invalid requests automatically return validation errors.

---

## Reproducibility

The project includes everything required to run the API on another machine:

* requirements.txt
* model.pkl
* Automated tests

This makes it easy to recreate the environment and verify results.

---

## Data Source

The model was originally trained using the D2C customer churn dataset used throughout the project.

The API loads the saved model generated during Part 3 and uses it to create predictions.

---

## Responsible Usage

This API should be treated as a decision support tool and not as a fully automated decision system.

The churn score can help identify customers that may need attention but final actions should still involve business judgement.

The output should not be used for:

* Legal decisions
* Financial decisions
* Service denial
* Fully automated customer actions

---

## Project Summary

This project demonstrates how a machine learning churn model can be deployed as a production style API using FastAPI.

The service provides real time churn predictions and can be integrated into retention workflows CRM tools or customer engagement platforms.
