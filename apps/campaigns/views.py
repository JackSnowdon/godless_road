from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.campaigns.models import Campaign
from apps.campaigns.serializers import (
    CampaignListSerializer,
    CampaignStateSerializer,
)
from apps.campaigns.services import (
    InsufficientSuppliesError,
    TimeService,
)


class CampaignListView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request: Request) -> Response:
        status_filter = request.query_params.get("status")

        campaigns = Campaign.objects.filter(user=request.user)

        if status_filter:
            valid_statuses = Campaign.Status.values

            if status_filter not in valid_statuses:
                raise ValidationError(
                    {"status": "Invalid campaign status."}
                )

            campaigns = campaigns.filter(status=status_filter)

        serializer = CampaignListSerializer(campaigns, many=True)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK,
        )


class CampaignStateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request: Request, pk: int) -> Response:
        campaign = get_object_or_404(
            Campaign,
            pk=pk,
            user=request.user,
        )

        serializer = CampaignStateSerializer(campaign)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK,
        )


class CampaignAdvanceTimeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request: Request, pk: int) -> Response:
        campaign = get_object_or_404(
            Campaign,
            pk=pk,
            user=request.user,
        )

        time_service = TimeService(campaign)

        try:
            time_service.advance_block()
        except InsufficientSuppliesError as error:
            return Response(
                {"detail": str(error)},
                status=status.HTTP_400_BAD_REQUEST,
            )

        campaign.refresh_from_db()

        serializer = CampaignStateSerializer(campaign)

        return Response(
            serializer.data,
            status=status.HTTP_200_OK,
        )