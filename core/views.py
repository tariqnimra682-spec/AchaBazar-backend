
from django.http import JsonResponse

def home(request):
    return JsonResponse({
        "message": "Welcome to AchaBazar API",
        "status": "Success",
        "apps": [
            "accounts",
            "products",
            "cart",
            "orders"
        ]
    })
