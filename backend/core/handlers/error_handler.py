from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler


def error_handler(exc: Exception, context: dict):


    handlers ={
        'JWTException': jwt_validation_error_handler,
        'Http404': not_found_handler,
        'PermissionDenied': forbidden_handler
        
    }

    response = exception_handler(exc, context)
    exc_class = exc.__class__.__name__

    if exc_class in handlers:
        return handlers[exc_class](exc, context)

    return response

def jwt_validation_error_handler(exc, context):
    return Response({'detail': 'JWT недійсний або прострочений'}, status=status.HTTP_401_UNAUTHORIZED)

def not_found_handler(exc, context):
    return Response({'detail': 'Запитуваний ресурс не знайдено.'}, status=status.HTTP_404_NOT_FOUND)

def forbidden_handler(exc, context):
    return Response({'detail': 'У вас немає прав для виконання цієї дії.'},  status=status.HTTP_403_FORBIDDEN)
