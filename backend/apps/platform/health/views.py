from django.http import JsonResponse


def health_check(request):
    return JsonResponse(
        {
            "success": True,
            "data": {
                "status": "healthy",
                "service": "Vora API",
                "version": "0.1.0",
            },
        }
    )