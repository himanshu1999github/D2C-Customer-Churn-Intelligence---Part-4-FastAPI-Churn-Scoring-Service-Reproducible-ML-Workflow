from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
import pandas as pd
import joblib

app = FastAPI(
    title="Customer Churn Prediction API",
    version="1.0"
)

model = joblib.load("model.pkl")

TRAIN_COLUMNS = [
    'recency_days',
    'frequency_180d',
    'monetary_180d',
    'return_rate_180d',
    'avg_discount_pct_180d',
    'avg_rating_180d',
    'category_diversity_180d',
    'ticket_count_90d',
    'negative_ticket_rate_90d',
    'avg_resolution_hours_90d',
    'days_since_signup',
    'sessions_30d',
    'product_views_30d',
    'cart_adds_30d',
    'wishlist_adds_30d',
    'abandoned_carts_30d',
    'email_opens_30d',
    'campaign_clicks_30d',
    'last_visit_days_ago',
    'city_tier_Tier 2',
    'city_tier_Tier 3',
    'age_group_25-34',
    'age_group_35-44',
    'age_group_45+',
    'acquisition_channel_Influencer',
    'acquisition_channel_Instagram',
    'acquisition_channel_Marketplace',
    'acquisition_channel_Organic',
    'acquisition_channel_Referral',
    'loyalty_tier_Platinum',
    'loyalty_tier_Silver',
    'preferred_category_Fragrance',
    'preferred_category_Hair Care',
    'preferred_category_Makeup',
    'preferred_category_Skin Care',
    'preferred_category_Wellness',
    'marketing_consent_Yes'
]


class CustomerFeatures(BaseModel):
    recency_days: int
    frequency_180d: int
    monetary_180d: float
    return_rate_180d: float
    avg_discount_pct_180d: float
    avg_rating_180d: float
    category_diversity_180d: int
    ticket_count_90d: int
    negative_ticket_rate_90d: float
    avg_resolution_hours_90d: float
    days_since_signup: int
    sessions_30d: int
    product_views_30d: int
    cart_adds_30d: int
    wishlist_adds_30d: int
    abandoned_carts_30d: int
    email_opens_30d: int
    campaign_clicks_30d: int
    last_visit_days_ago: int

    city_tier: str
    age_group: str
    acquisition_channel: str
    loyalty_tier: str
    preferred_category: str
    marketing_consent: str


def prepare_input(customer):
    df = pd.DataFrame([customer])

    df = pd.get_dummies(
        df,
        columns=[
            "city_tier",
            "age_group",
            "acquisition_channel",
            "loyalty_tier",
            "preferred_category",
            "marketing_consent"
        ],
        drop_first=True
    )

    for col in TRAIN_COLUMNS:
        if col not in df.columns:
            df[col] = 0

    df = df[TRAIN_COLUMNS]

    return df


def get_risk_explanation(prob):
    if prob >= 0.70:
        return (
            "Customer shows strong churn indicators including low engagement or weak purchase behavior."
        )

    elif prob >= 0.40:
        return (
            "Customer shows moderate churn indicators and should be monitored."
        )

    return (
        "Customer currently appears relatively stable."
    )


@app.get("/health")
def health():
    return {
        "status": "ok"
    }


@app.post("/predict")
def predict(customer: CustomerFeatures):

    df = prepare_input(customer.dict())

    probability = float(
        model.predict_proba(df)[0][1]
    )

    prediction = int(
        probability >= 0.40
    )

    if probability >= 0.70:
        risk_level = "high"
    elif probability >= 0.40:
        risk_level = "medium"
    else:
        risk_level = "low"

    return {
        "churn_probability": round(probability, 4),
        "predicted_class": prediction,
        "risk_level": risk_level,
        "risk_explanation": get_risk_explanation(probability)
    }


@app.post("/batch_predict")
def batch_predict(customers: List[CustomerFeatures]):

    results = []

    for customer in customers:

        df = prepare_input(customer.dict())

        probability = float(
            model.predict_proba(df)[0][1]
        )

        prediction = int(
            probability >= 0.40
        )

        if probability >= 0.70:
            risk_level = "high"
        elif probability >= 0.40:
            risk_level = "medium"
        else:
            risk_level = "low"

        results.append({
            "churn_probability": round(probability, 4),
            "predicted_class": prediction,
            "risk_level": risk_level,
            "risk_explanation": get_risk_explanation(probability)
        })

    return results