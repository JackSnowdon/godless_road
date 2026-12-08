import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

from apps.campaigns.models import Campaign


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def user():
    user_model = get_user_model()

    return user_model.objects.create_user(
        username="campaign-player",
        password="campaign-password-123",
    )


@pytest.fixture
def campaign(user):
    return Campaign.objects.create(
        user=user,
        scenario_slug="act-0-the-broken-road",
    )


@pytest.fixture
def other_user():
    user_model = get_user_model()

    return user_model.objects.create_user(
        username="other-player",
        password="other-password-123",
    )


@pytest.fixture
def other_campaign(other_user):
    return Campaign.objects.create(
        user=other_user,
        scenario_slug="act-0-the-broken-road",
    )