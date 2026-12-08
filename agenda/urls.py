from django.urls import path
from django.views.generic import RedirectView
from . import views

app_name = 'agenda'

urlpatterns = [
    path('', RedirectView.as_view(pattern_name='agenda:resumen_agenda', permanent=False), name='raiz_agenda'),
    path('nuevo/', views.formulario_compromiso, name='formulario_compromiso'),
    path('compromiso/<int:compromiso_id>/', views.detalle_compromiso, name='detalle_compromiso'),
    path('resumen/', views.resumen_agenda, name='resumen_agenda'),
    path('cambiar-estado/<int:compromiso_id>/<str:nuevo_estado>/', views.cambiar_estado_compromiso, name='cambiar_estado_compromiso'),
]