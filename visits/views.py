from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from .models import VisitCount

@csrf_exempt
def increment_visit(request):
    if request.method == "POST":
        VisitCount.increment()
        return JsonResponse({"message": "Visit counted"})
    return JsonResponse({"error": "Invalid request"}, status=400)