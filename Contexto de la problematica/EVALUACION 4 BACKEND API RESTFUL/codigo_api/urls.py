from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)
from .views import (
    CustomTokenObtainPairView,
    CustomTokenRefreshView,
    DelegacionViewSet,
    VecinoViewSet,
    ActividadViewSet,
)

router = DefaultRouter()
router.register(r'delegaciones', DelegacionViewSet, basename='delegacion')
router.register(r'vecinos', VecinoViewSet, basename='vecino')
router.register(r'gestiones', ActividadViewSet, basename='actividad')

urlpatterns = [
    # Autenticacion JWT (JSON Web Tokens)
    path('token/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', CustomTokenRefreshView.as_view(), name='token_refresh'),

    # Documentacion Interactiva OpenAPI / Swagger / ReDoc
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger_ui'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger_docente'),
    path('redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),

    # Endpoints RESTful CRUD
    path('v1/', include(router.urls)),
]
