from rest_framework import status
from rest_framework.parsers import JSONParser
from rest_framework.response import Response
from rest_framework.views import APIView
from visits.models import Visit
from visits.serializers import VisitSerializer

class VisitCreateOrUpdateView(APIView):
    parser_classes = (JSONParser,)

    def post(self, request):
        try:
            visit, created = Visit.objects.get_or_create(pk=1)
            visit.increment()

            serializer = VisitSerializer(visit)
            return Response(serializer.data, status=status.HTTP_200_OK)

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )



class VisitGetView(APIView):
    parser_classes = (JSONParser,)

    def get(self, _):
        try:
            visit = Visit.objects.get(pk=1)
            serializer = VisitSerializer(visit)
            return Response(serializer.data, status=status.HTTP_200_OK)

        except Visit.DoesNotExist:
            return Response(
                {"error": "Visit with pk=1 does not exist."},
                status=status.HTTP_404_NOT_FOUND
            )

        except Exception as e:
            return Response(
                {"error": str(e)},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            )