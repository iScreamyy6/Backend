from django.db import IntegrityError
from django.db.models.deletion import ProtectedError, RestrictedError
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import exception_handler


def custom_exception_handler(exc, context):
    """
    Manejador global de excepciones para garantizar respuestas JSON uniformes,
    codigos HTTP adecuados y mensajes descriptivos ante errores de negocio o BD.
    """
    response = exception_handler(exc, context)

    if response is not None:
        return response

    if isinstance(exc, (ProtectedError, RestrictedError)):
        return Response(
            {
                'detail': (
                    'No es posible eliminar el registro porque tiene dependencias '
                    'activas asociadas en el sistema (funcionarios o gestiones).'
                ),
                'code': 'protected_error',
            },
            status=status.HTTP_409_CONFLICT,
        )

    if isinstance(exc, IntegrityError):
        return Response(
            {
                'detail': 'Error de integridad en base de datos: verifique valores únicos o referencias válidas.',
                'code': 'integrity_error',
            },
            status=status.HTTP_400_BAD_REQUEST,
        )

    return Response(
        {
            'detail': 'Ha ocurrido un error interno inesperado al procesar la solicitud.',
            'code': 'internal_server_error',
        },
        status=status.HTTP_500_INTERNAL_SERVER_ERROR,
    )
