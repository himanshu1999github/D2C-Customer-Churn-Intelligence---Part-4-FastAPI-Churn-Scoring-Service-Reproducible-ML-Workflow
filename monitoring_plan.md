# Monitoring Plan

## Overview

Building the API is only one part of the project. After deployment it is important to keep checking whether the model is still performing well and whether the predictions remain useful for the business.

Customer behaviour changes over time so model performance can slowly degrade if it is not monitored.

This document outlines the main areas that should be tracked after deployment.

---

## 1. Data Drift Monitoring

One of the first things to monitor is data drift.

If the incoming customer data starts looking very different from the data used during training then prediction quality may decrease.

Key features to monitor:

* recency_days
* frequency_180d
* monetary_180d
* return_rate_180d
* sessions_30d
* campaign_clicks_30d

The production data distribution should be compared against the training data on a regular basis.

If major differences start appearing the model may need further investigation or retraining.

---

## 2. Prediction Monitoring

Apart from monitoring the input data it is also useful to monitor model predictions.

Important metrics include:

* Average churn probability
* Percentage predicted as churn
* Percentage predicted as non churn
* Weekly prediction trends

Large or sudden changes may indicate data quality problems or changes in customer behaviour.

---

## 3. Business Impact Monitoring

A model can have good technical metrics but still fail to deliver business value.

For that reason business outcomes should also be tracked.

Recommended metrics:

* Actual churn rate
* Retention campaign success rate
* Revenue retained through interventions
* Conversion rate of high risk customers after retention actions

The final goal is not just accurate predictions. The goal is to improve retention outcomes.

---

## 4. API Health Monitoring

The API itself should also be monitored to make sure it remains reliable.

Things to track:

* API uptime
* Response time
* Failed requests
* Validation errors
* Internal server errors

A target uptime above 99% would be a reasonable goal.

---

## 5. Retraining Strategy

No machine learning model stays accurate forever.

Retraining should be considered when:

* Recall drops noticeably
* ROC-AUC drops noticeably
* Data drift becomes significant
* Customer behaviour changes substantially
* New acquisition channels are introduced
* New products change customer behaviour patterns

For this project quarterly retraining would be a reasonable starting point.

---

## Responsible Usage

This API is intended to support customer retention decisions.

The prediction score should be treated as a risk signal and not as a final decision.

The model should not be used for:

* Denying customer service
* Restricting customer access
* Financial decision making
* Replacing human judgement

Human review should always remain part of the process.

---

## Final Notes

Machine learning projects do not end after deployment. Monitoring is important because customer behaviour business conditions and data patterns can change over time.

By tracking model performance business outcomes and API reliability the churn prediction system can remain useful and effective long after deployment.
