from django.db.models import Q
from rest_framework import viewsets, permissions
from rest_framework.exceptions import PermissionDenied
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from drf_spectacular.utils import (
    extend_schema,
    extend_schema_view,
    OpenApiParameter,
    OpenApiExample,
    OpenApiResponse,
)
from drf_spectacular.types import OpenApiTypes

from organizacion.models import Delegacion
from actividades.models import Vecino, Actividad
from .permissions import IsAdminOrReadOnly, IsAdminUserRole
from .serializers import (
    DelegacionAdminSerializer,
    DelegacionPublicSerializer,
    VecinoAdminSerializer,
    VecinoPublicSerializer,
    ActividadAdminSerializer,
    ActividadUserSerializer,
)


def es_usuario_admin(user):
    """Comprueba si el usuario autenticado tiene privilegios de Administrador."""
    if not user or not user.is_authenticated:
        return False
    return user.is_superuser or user.groups.filter(name='Administrador').exists()


def obtener_delegaciones_autorizadas_api(user):
    """
    Retorna None si el usuario tiene visibilidad comunal completa (Administrador o rol COMUNAL),
    o un conjunto con los IDs de delegacion permitidos para mitigar vulnerabilidades BOLA/IDOR.
    """
    if not user or not user.is_authenticated:
        return set()
    if es_usuario_admin(user):
        return None

    perfil = getattr(user, 'perfil', None)
    if perfil and perfil.rol and perfil.rol.alcance_autorizado == 'COMUNAL':
        return None

    permitidas = set()
    if perfil:
        permitidas.update(perfil.delegaciones_autorizadas.values_list('id_delegacion', flat=True))
        if perfil.delegacion_activa_id:
            permitidas.add(perfil.delegacion_activa_id)

    funcionario = getattr(user, 'funcionario', None)
    if funcionario and funcionario.id_delegacion_id:
        permitidas.add(funcionario.id_delegacion_id)

    return permitidas


class CustomTokenObtainPairView(TokenObtainPairView):
    @extend_schema(
        tags=['Autenticación JWT'],
        summary='Obtener par de tokens JWT (Access y Refresh)',
        description=(
            'Valida las credenciales de usuario y retorna un token de acceso (`access`, '
            'vigente por 60 minutos) y un token de renovación (`refresh`, vigente por 24 horas). '
            'Copie el valor de `access` en el botón Authorize de Swagger.'
        ),
        examples=[
            OpenApiExample(
                'Credenciales Administrador',
                value={'username': 'admin', 'password': 'admin'},
                request_only=True,
            ),
            OpenApiExample(
                'Respuesta Exitosa JWT',
                value={
                    'refresh': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...',
                    'access': 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...',
                },
                response_only=True,
                status_codes=['200'],
            ),
        ],
        responses={
            200: OpenApiResponse(description='Tokens JWT emitidos exitosamente'),
            400: OpenApiResponse(description='Faltan campos requeridos (username/password)'),
            401: OpenApiResponse(description='Credenciales inválidas o cuenta inactiva'),
        },
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


class CustomTokenRefreshView(TokenRefreshView):
    @extend_schema(
        tags=['Autenticación JWT'],
        summary='Renovar Access Token mediante Refresh Token',
        description='Emite un nuevo token de acceso sin requerir reingreso de contraseña.',
        responses={
            200: OpenApiResponse(description='Nuevo Access Token emitido'),
            401: OpenApiResponse(description='Refresh Token inválido o expirado'),
        },
    )
    def post(self, request, *args, **kwargs):
        return super().post(request, *args, **kwargs)


@extend_schema_view(
    list=extend_schema(
        summary='Listar todas las delegaciones municipales',
        description=(
            'Aplica serializadores diferenciados: administradores visualizan dirección, responsable y '
            'fecha de creación; usuarios con mínimos privilegios solo visualizan datos públicos.'
        ),
        tags=['Mantenedor 1: Delegaciones'],
        responses={
            200: DelegacionPublicSerializer(many=True),
            401: OpenApiResponse(description='No autenticado (Falta Bearer token)'),
        },
    ),
    retrieve=extend_schema(
        summary='Obtener detalle de una delegación municipal',
        tags=['Mantenedor 1: Delegaciones'],
        responses={
            200: DelegacionPublicSerializer,
            401: OpenApiResponse(description='No autenticado'),
            404: OpenApiResponse(description='Delegación no encontrada'),
        },
    ),
    create=extend_schema(
        summary='Crear una nueva delegación municipal (Solo Administrador)',
        tags=['Mantenedor 1: Delegaciones'],
        examples=[
            OpenApiExample(
                'Ejemplo Creación Delegación',
                value={
                    'nombre': 'Delegación Municipal Rural Norte',
                    'direccion': 'Ruta 5 Norte Km 15',
                    'comuna': 'La Serena',
                    'ambito': 'Rural',
                    'responsable': 'Patricia Carmona',
                    'foco_estrategico': 'Conectividad y Fomento Productivo',
                    'estado': 'Activa',
                },
                request_only=True,
            ),
            OpenApiExample(
                'Delegación Creada',
                value={
                    'id_delegacion': 5,
                    'codigo': 'D05',
                    'nombre': 'Delegación Municipal Rural Norte',
                    'direccion': 'Ruta 5 Norte Km 15',
                    'comuna': 'La Serena',
                    'ambito': 'Rural',
                    'responsable': 'Patricia Carmona',
                    'foco_estrategico': 'Conectividad y Fomento Productivo',
                    'estado': 'Activa',
                    'fecha_creacion': '2026-12-04T08:00:00-03:00',
                },
                response_only=True,
                status_codes=['201'],
            ),
        ],
        responses={
            201: DelegacionAdminSerializer,
            400: OpenApiResponse(description='Error de validación en campos'),
            401: OpenApiResponse(description='No autenticado (Falta Bearer token)'),
            403: OpenApiResponse(description='No autorizado (Requiere rol Administrador)'),
        },
    ),
    update=extend_schema(
        summary='Actualizar completamente una delegación municipal (Solo Administrador)',
        tags=['Mantenedor 1: Delegaciones'],
        responses={
            200: DelegacionAdminSerializer,
            400: OpenApiResponse(description='Datos inválidos'),
            401: OpenApiResponse(description='No autenticado'),
            403: OpenApiResponse(description='Requiere rol Administrador'),
            404: OpenApiResponse(description='Delegación no encontrada'),
        },
    ),
    partial_update=extend_schema(
        summary='Actualización parcial de una delegación (Solo Administrador)',
        tags=['Mantenedor 1: Delegaciones'],
    ),
    destroy=extend_schema(
        summary='Eliminar una delegación municipal (Solo Administrador)',
        tags=['Mantenedor 1: Delegaciones'],
        responses={
            204: OpenApiResponse(description='Delegación eliminada correctamente'),
            401: OpenApiResponse(description='No autenticado'),
            403: OpenApiResponse(description='Requiere rol Administrador'),
            404: OpenApiResponse(description='Delegación no encontrada'),
            409: OpenApiResponse(description='Conflicto: la delegación posee dependencias activas'),
        },
    ),
)
class DelegacionViewSet(viewsets.ModelViewSet):
    """
    CRUD RESTful para la entidad Delegacion Municipal (Mantenedor 1).
    Permite lectura pública/operacional a operadores autenticados (ocultando direccion y responsable)
    y acceso completo + mutaciones reservadas al perfil Administrador.
    """
    queryset = Delegacion.objects.all().order_by('id_delegacion')
    permission_classes = [IsAdminOrReadOnly]

    def get_serializer_class(self):
        if es_usuario_admin(self.request.user):
            return DelegacionAdminSerializer
        return DelegacionPublicSerializer


@extend_schema_view(
    list=extend_schema(
        summary='Listar vecinos del padrón comunal',
        description=(
            'Aplica serializadores diferenciados: los administradores visualizan RUT, '
            'teléfonos, correos y dirección domiciliaria reales; usuarios con mínimos privilegios '
            'no visualizan ninguno de estos datos sensibles (Ley 19.628).'
        ),
        tags=['Mantenedor 2: Vecinos / Padrón'],
        responses={
            200: VecinoPublicSerializer(many=True),
            401: OpenApiResponse(description='No autenticado'),
        },
    ),
    retrieve=extend_schema(
        summary='Obtener detalle de un vecino',
        description='Retorna la ficha del vecino. Campos sensibles (RUT, teléfono, correo y dirección) ocultos si el solicitante no es Administrador.',
        tags=['Mantenedor 2: Vecinos / Padrón'],
        responses={
            200: VecinoPublicSerializer,
            401: OpenApiResponse(description='No autenticado'),
            404: OpenApiResponse(description='Vecino no encontrado'),
        },
    ),
    create=extend_schema(
        summary='Registrar un nuevo vecino en el padrón',
        tags=['Mantenedor 2: Vecinos / Padrón'],
        examples=[
            OpenApiExample(
                'Ejemplo Registro Vecino',
                value={
                    'rut': '16.543.210-9',
                    'nombre': 'Elena Morales Silva',
                    'telefono': '+56987654321',
                    'correo': 'elena.morales@gmail.com',
                    'direccion': 'Pasaje Los Pinos 789',
                    'territorio': 'Las Compañías',
                },
                request_only=True,
            ),
            OpenApiExample(
                'Respuesta Registro (Vista Operador Sin Datos Sensibles)',
                value={
                    'id_vecino': 15,
                    'nombre': 'Elena Morales Silva',
                    'territorio': 'Las Compañías',
                    'fecha_registro': '2026-12-04T08:00:00-03:00',
                },
                response_only=True,
                status_codes=['201'],
            ),
        ],
        responses={
            201: VecinoAdminSerializer,
            400: OpenApiResponse(description='Error en formato de RUT o datos obligatorios'),
            401: OpenApiResponse(description='No autenticado'),
        },
    ),
    update=extend_schema(summary='Actualizar ficha completa del vecino', tags=['Mantenedor 2: Vecinos / Padrón']),
    partial_update=extend_schema(summary='Actualización parcial de la ficha del vecino', tags=['Mantenedor 2: Vecinos / Padrón']),
    destroy=extend_schema(
        summary='Eliminar vecino del padrón (Solo Administrador)',
        tags=['Mantenedor 2: Vecinos / Padrón'],
        responses={
            204: OpenApiResponse(description='Vecino eliminado'),
            403: OpenApiResponse(description='Requiere rol Administrador'),
            404: OpenApiResponse(description='Vecino no encontrado'),
            409: OpenApiResponse(description='Conflicto por dependencias en base de datos'),
        },
    ),
)
class VecinoViewSet(viewsets.ModelViewSet):
    """
    CRUD RESTful para la entidad Vecino / Padron Ciudadano (Mantenedor 2).
    Implementa proteccion de datos sensibles mediante Serializadores Diferenciados:
    - Administrador: VecinoAdminSerializer (datos completos sin censura).
    - Operador/Estandar: VecinoPublicSerializer (oculta RUT, telefono, correo y direccion de casa).
    """
    queryset = Vecino.objects.all().order_by('id_vecino')
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if es_usuario_admin(self.request.user):
            return VecinoAdminSerializer
        return VecinoPublicSerializer

    def get_permissions(self):
        if self.action == 'destroy':
            return [IsAdminUserRole()]
        return [permissions.IsAuthenticated()]


@extend_schema_view(
    list=extend_schema(
        summary='Listar gestiones y actividades territoriales (Transacción Central)',
        description=(
            'Listado de gestiones del SGR filtrado por alcance territorial (BOLA/IDOR). '
            'Para Administradores expone auditoría y revisión interna completa. '
            'Para operadores oculta RUT, teléfono, correo, dirección domiciliaria, contacto y notas internas.'
        ),
        tags=['Transacción: Gestiones Municipales'],
        parameters=[
            OpenApiParameter(
                name='estado',
                type=OpenApiTypes.STR,
                location=OpenApiParameter.QUERY,
                description='Filtrar gestiones por estado (Pendiente, En Proceso, Realizado)',
                required=False,
            ),
        ],
        responses={
            200: ActividadUserSerializer(many=True),
            401: OpenApiResponse(description='No autenticado'),
        },
    ),
    retrieve=extend_schema(
        summary='Obtener detalle de una gestión municipal',
        tags=['Transacción: Gestiones Municipales'],
        responses={
            200: ActividadUserSerializer,
            401: OpenApiResponse(description='No autenticado'),
            404: OpenApiResponse(description='Gestión no encontrada o fuera de su delegación'),
        },
    ),
    create=extend_schema(
        summary='Registrar una nueva gestión municipal',
        tags=['Transacción: Gestiones Municipales'],
        examples=[
            OpenApiExample(
                'Ejemplo Registro Gestión',
                value={
                    'fecha': '2026-11-25',
                    'id_delegacion': 1,
                    'id_funcionario': 1,
                    'solicitante': 'Elena Morales Silva',
                    'rut_solicitante': '16.543.210-9',
                    'telefono': '+56987654321',
                    'correo': 'elena.morales@gmail.com',
                    'direccion': 'Pasaje Los Pinos 789',
                    'territorio': 'Las Compañías',
                    'contacto': 'Presidenta JJVV Los Pinos',
                    'id_tipo': 1,
                    'solicitud': 'Reparación urgente de matriz de agua potable en vereda',
                    'accion': 'Coordinado en terreno con cuadrilla municipal y empresa sanitaria',
                    'responsable': 'Patricia Carmona',
                    'item_evaluacion': 'Operatividad Barrial',
                    'ingreso_tubo': True,
                    'area_apoyo_tubo': 'Operaciones y Emergencias',
                    'estado': 'Pendiente',
                    'tipo_impacto': 'Cuantitativa',
                },
                request_only=True,
            ),
        ],
        responses={
            201: ActividadAdminSerializer,
            400: OpenApiResponse(description='Datos incompletos o inválidos'),
            401: OpenApiResponse(description='No autenticado'),
            403: OpenApiResponse(description='No autorizado para operar en esa delegación'),
        },
    ),
    update=extend_schema(summary='Actualizar completamente una gestión municipal', tags=['Transacción: Gestiones Municipales']),
    partial_update=extend_schema(summary='Actualización parcial de una gestión municipal', tags=['Transacción: Gestiones Municipales']),
    destroy=extend_schema(
        summary='Eliminar una gestión municipal (Solo Administrador)',
        tags=['Transacción: Gestiones Municipales'],
        responses={
            204: OpenApiResponse(description='Gestión eliminada'),
            403: OpenApiResponse(description='Requiere rol Administrador'),
            404: OpenApiResponse(description='Gestión no encontrada'),
        },
    ),
)
class ActividadViewSet(viewsets.ModelViewSet):
    """
    CRUD RESTful para la Transaccion Central del Negocio: Actividades / Gestiones.
    Controla el ciclo de atencion, aislamiento territorial (BOLA/IDOR) y
    Serializadores Diferenciados entre perfil Administrador y Operador.
    """
    queryset = Actividad.objects.all()
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        qs = Actividad.objects.all().select_related(
            'id_delegacion', 'id_funcionario', 'id_tipo', 'id_vecino'
        ).order_by('-id_actividad')

        if getattr(self, 'swagger_fake_view', False):
            return qs.none()

        delegaciones_ids = obtener_delegaciones_autorizadas_api(self.request.user)
        if delegaciones_ids is not None:
            if delegaciones_ids:
                qs = qs.filter(
                    Q(id_delegacion_id__in=delegaciones_ids) | Q(usuario_creador=self.request.user)
                )
            else:
                qs = qs.filter(usuario_creador=self.request.user)

        estado_param = self.request.query_params.get('estado')
        if estado_param:
            qs = qs.filter(estado__iexact=estado_param.strip())

        return qs

    def get_serializer_class(self):
        if es_usuario_admin(self.request.user):
            return ActividadAdminSerializer
        return ActividadUserSerializer

    def get_permissions(self):
        if self.action == 'destroy':
            return [IsAdminUserRole()]
        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        user = self.request.user if self.request.user.is_authenticated else None
        delegaciones_ids = obtener_delegaciones_autorizadas_api(user)
        delegacion_enviada = serializer.validated_data.get('id_delegacion')
        if (
            delegaciones_ids is not None
            and delegaciones_ids
            and delegacion_enviada is not None
            and delegacion_enviada.pk not in delegaciones_ids
        ):
            raise PermissionDenied(
                'No tiene autorización para registrar gestiones en una delegación externa a su asignación.'
            )
        serializer.save(usuario_creador=user)
