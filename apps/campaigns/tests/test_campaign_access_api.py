import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APIClient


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


def test_state_requires_authentication(api_client, campaign):
    url = reverse(
        "campaign-state",
        kwargs={"pk": campaign.pk},
    )

    response = api_client.get(url)

    assert response.status_code == status.HTTP_403_FORBIDDEN


def test_advance_time_requires_authentication(api_client, campaign):
    url = reverse(
        "campaign-advance-time",
        kwargs={"pk": campaign.pk},
    )

    response = api_client.post(url)

    assert response.status_code == status.HTTP_403_FORBIDDEN


def test_owner_can_view_campaign_state(api_client, campaign):
    api_client.force_authenticate(user=campaign.user)

    url = reverse(
        "campaign-state",
        kwargs={"pk": campaign.pk},
    )

    response = api_client.get(url)

    assert response.status_code == status.HTTP_200_OK
    assert response.data["campaign_id"] == campaign.pk


def test_owner_can_advance_time(api_client, campaign):
    api_client.force_authenticate(user=campaign.user)

    url = reverse(
        "campaign-advance-time",
        kwargs={"pk": campaign.pk},
    )

    response = api_client.post(url)

    assert response.status_code == status.HTTP_200_OK


def test_non_owner_cannot_view_campaign_state(
    api_client,
    campaign,
    other_user,
):
    api_client.force_authenticate(user=other_user)

    url = reverse(
        "campaign-state",
        kwargs={"pk": campaign.pk},
    )

    response = api_client.get(url)

    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_non_owner_cannot_advance_time(
    api_client,
    campaign,
    other_user,
):
    api_client.force_authenticate(user=other_user)

    url = reverse(
        "campaign-advance-time",
        kwargs={"pk": campaign.pk},
    )

    response = api_client.post(url)

    assert response.status_code == status.HTTP_404_NOT_FOUND