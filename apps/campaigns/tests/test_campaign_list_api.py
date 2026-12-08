import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient

from apps.campaigns.models import Campaign


pytestmark = pytest.mark.django_db


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def other_user():
    user_model = get_user_model()

    return user_model.objects.create_user(
        username="other_player",
        password="other-password-123",
    )


@pytest.fixture
def other_campaign(other_user):
    return Campaign.objects.create(
        user=other_user,
        scenario_slug="act-0-the-broken-road",
    )


def test_campaign_list_requires_authentication(api_client):
    url = reverse("campaign-list")

    response = api_client.get(url)

    assert response.status_code == status.HTTP_403_FORBIDDEN


def test_campaign_list_returns_owned_campaigns(
    api_client,
    campaign,
    other_campaign,
):
    api_client.force_authenticate(user=campaign.user)

    url = reverse("campaign-list")

    response = api_client.get(url)

    assert response.status_code == status.HTTP_200_OK

    campaign_ids = [item["id"] for item in response.data]

    assert campaign.pk in campaign_ids
    assert other_campaign.pk not in campaign_ids


def test_campaign_list_filters_active_campaigns(
    api_client,
    campaign,
    other_campaign,
):
    api_client.force_authenticate(user=campaign.user)

    url = reverse("campaign-list")
    url += "?status=active"

    response = api_client.get(url)

    assert response.status_code == status.HTTP_200_OK

    campaign_ids = [item["id"] for item in response.data]

    assert campaign.pk in campaign_ids
    assert other_campaign.pk not in campaign_ids


def test_campaign_list_filters_completed_campaigns(
    api_client,
    campaign,
):
    campaign.status = Campaign.Status.COMPLETED
    campaign.save()

    api_client.force_authenticate(user=campaign.user)

    url = reverse("campaign-list")
    url += "?status=completed"

    response = api_client.get(url)

    assert response.status_code == status.HTTP_200_OK

    campaign_ids = [item["id"] for item in response.data]

    assert campaign.pk in campaign_ids


def test_campaign_list_rejects_invalid_status_filter(
    api_client,
    campaign,
):
    api_client.force_authenticate(user=campaign.user)

    url = reverse("campaign-list")
    url += "?status=nonsense"

    response = api_client.get(url)

    assert response.status_code == status.HTTP_400_BAD_REQUEST