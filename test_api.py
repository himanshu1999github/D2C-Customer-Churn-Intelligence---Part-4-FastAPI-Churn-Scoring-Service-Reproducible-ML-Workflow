from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200


def test_predict():

    payload = {
        "recency_days": 30,
        "frequency_180d": 5,
        "monetary_180d": 2500,
        "return_rate_180d": 0.05,
        "avg_discount_pct_180d": 0.20,
        "avg_rating_180d": 4.2,
        "category_diversity_180d": 3,
        "ticket_count_90d": 1,
        "negative_ticket_rate_90d": 0.0,
        "avg_resolution_hours_90d": 10,
        "days_since_signup": 300,
        "sessions_30d": 10,
        "product_views_30d": 40,
        "cart_adds_30d": 5,
        "wishlist_adds_30d": 2,
        "abandoned_carts_30d": 1,
        "email_opens_30d": 3,
        "campaign_clicks_30d": 1,
        "last_visit_days_ago": 5,
        "city_tier": "Tier 1",
        "age_group": "25-34",
        "acquisition_channel": "Organic",
        "loyalty_tier": "Platinum",
        "preferred_category": "Skin Care",
        "marketing_consent": "Yes"
    }

    response = client.post(
        "/predict",
        json=payload
    )

    assert response.status_code == 200


def test_batch_predict():

    payload = [
        {
            "recency_days": 30,
            "frequency_180d": 5,
            "monetary_180d": 2500,
            "return_rate_180d": 0.05,
            "avg_discount_pct_180d": 0.20,
            "avg_rating_180d": 4.2,
            "category_diversity_180d": 3,
            "ticket_count_90d": 1,
            "negative_ticket_rate_90d": 0.0,
            "avg_resolution_hours_90d": 10,
            "days_since_signup": 300,
            "sessions_30d": 10,
            "product_views_30d": 40,
            "cart_adds_30d": 5,
            "wishlist_adds_30d": 2,
            "abandoned_carts_30d": 1,
            "email_opens_30d": 3,
            "campaign_clicks_30d": 1,
            "last_visit_days_ago": 5,
            "city_tier": "Tier 1",
            "age_group": "25-34",
            "acquisition_channel": "Organic",
            "loyalty_tier": "Platinum",
            "preferred_category": "Skin Care",
            "marketing_consent": "Yes"
        }
    ]

    response = client.post(
        "/batch_predict",
        json=payload
    )

    assert response.status_code == 200