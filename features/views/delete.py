from rest_framework import status
from rest_framework.parsers import FormParser, JSONParser, MultiPartParser
from rest_framework.response import Response

from core.permissions import AuthenticatedAPIView
from features.models import Features, SlideImage, SlideProductImage


class DeleteFeatureView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, feature_id):
        try:
            features = Features.objects.get(id=feature_id)
        except Features.DoesNotExist:
            return Response(
                {"msg": "Feature not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        features.delete()
        return Response({"msg": "Feature deleted!"}, status=status.HTTP_204_NO_CONTENT)


class DeleteSlideImageView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, slideimage_id):
        try:
            slideimage = SlideImage.objects.get(id=slideimage_id)
        except SlideImage.DoesNotExist:
            return Response(
                {"msg": "SlideImage not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        slideimage.delete()
        return Response(
            {"msg": "SlideImage deleted!"}, status=status.HTTP_204_NO_CONTENT
        )


class DeleteSlideProductImageView(AuthenticatedAPIView):
    parser_classes = (JSONParser, MultiPartParser, FormParser)

    def delete(self, request, slideproductimage_id):
        try:
            slideimage = SlideImage.objects.get(id=slideproductimage_id)
        except SlideProductImage.DoesNotExist:
            return Response(
                {"msg": "Slide Image not found!"}, status=status.HTTP_404_NOT_FOUND
            )

        slideimage.delete()
        return Response(
            {"msg": "Slide Image deleted!"}, status=status.HTTP_204_NO_CONTENT
        )
