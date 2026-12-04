import re
from rest_framework import serializers
from organizacion.models import Delegacion
from actividades.models import Vecino, Actividad


def mask_rut(rut_str):
    if not rut_str:
        return 'Sin RUT'
    clean = str(rut_str).strip()
    if len(clean) >= 4:
        return clean[:3] + '.***.***-' + clean[-1]
    return '***-X'


def mask_phone(phone_str):
    if not phone_str:
        return 'No registrado'
    return '+56 9 ****-****'


def mask_email(email_str):
    if not email_str:
        return 'No registrado'
    parts = email_str.split('@')
    if len(parts) == 2:
        user_part, domain = parts
        masked_user = user_part[0] + '****' if len(user_part) > 1 else '****'
        return f"{masked_user}@{domain}"
    return 'c*****@***.***'


def validar_formato_rut(valor):
    """Valida que el RUT tenga estructura chilena valida (7-8 digitos + guion + DV)."""
    if not valor or not str(valor).strip():
        raise serializers.ValidationError('El RUT es obligatorio.')
    texto = str(valor).strip()
    if '*' in texto:
        raise serializers.ValidationError('No puede ingresar un RUT enmascarado.')
    sin_puntos = texto.replace('.', '').replace(' ', '').upper()
    if not re.match(r'^\d{7,8}-[\dK]$', sin_puntos):
        raise serializers.ValidationError(
            'Formato de RUT inválido. Utilice el formato 12.345.678-9 o 12345678-9.'
        )
    return texto


def _restaurar_enmascarados_en_edicion(instance, data, campos_sensibles):
    """
    Evita que una peticion PUT/PATCH enviada con valores previamente enmascarados
    sobrescriba o corrompa datos reales en base de datos.
    """
    if instance is None or not isinstance(data, dict):
        return data
    copia = data.copy()
    for campo in campos_sensibles:
        if campo in copia:
            val = copia.get(campo)
            if isinstance(val, str) and ('*' in val or '[PROTEGIDO' in val):
                copia[campo] = getattr(instance, campo)
    return copia


# ==============================================================================
# MANTENEDOR 1: DELEGACIONES MUNICIPALES
# ==============================================================================
class DelegacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Delegacion
        fields = [
            'id_delegacion',
            'codigo',
            'nombre',
            'direccion',
            'comuna',
            'ambito',
            'responsable',
            'foco_estrategico',
            'estado',
            'fecha_creacion',
        ]
        read_only_fields = ['id_delegacion', 'codigo', 'fecha_creacion']
        extra_kwargs = {
            'nombre': {'help_text': 'Nombre oficial de la delegación municipal.'},
            'direccion': {'help_text': 'Dirección física de la sede territorial.'},
            'comuna': {'help_text': 'Comuna a la que pertenece la delegación (ej: La Serena).'},
            'ambito': {'help_text': 'Ámbito territorial: Urbano, Rural o Zona Cívica.'},
            'responsable': {'help_text': 'Nombre del delegado o encargado territorial.'},
            'estado': {'help_text': 'Estado operativo de la delegación (Activa / Inactiva).'},
        }

    def validate_nombre(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError('El nombre de la delegación no puede estar vacío.')
        return value.strip()


# ==============================================================================
# MANTENEDOR 2: VECINOS Y PADRON CIUDADANO (SERIALIZADORES DIFERENCIADOS)
# ==============================================================================
class VecinoAdminSerializer(serializers.ModelSerializer):
    """
    Perfil Administrador: Acceso total e irrestricto a los datos personales,
    contacto, correo y direccion real de los vecinos.
    """
    class Meta:
        model = Vecino
        fields = [
            'id_vecino',
            'rut',
            'nombre',
            'telefono',
            'correo',
            'direccion',
            'territorio',
            'fecha_registro',
        ]
        read_only_fields = ['id_vecino', 'fecha_registro']
        extra_kwargs = {
            'rut': {'help_text': 'RUT chileno del vecino (ej: 15.987.654-3).'},
            'nombre': {'help_text': 'Nombre completo del vecino o dirigente.'},
            'telefono': {'help_text': 'Teléfono de contacto (ej: +56912345678).'},
            'correo': {'help_text': 'Correo electrónico personal del vecino.'},
            'direccion': {'help_text': 'Domicilio o pasaje en la comuna.'},
            'territorio': {'help_text': 'Sector o territorio municipal correspondiente.'},
        }

    def validate_rut(self, value):
        return validar_formato_rut(value)

    def validate_nombre(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError('El nombre del vecino es obligatorio.')
        return value.strip()


class VecinoPublicSerializer(serializers.ModelSerializer):
    """
    Perfil Operador / Estandar: Permite registrar y actualizar vecinos, pero en
    todas las respuestas JSON enmascara campos sensibles de identidad y contacto
    (RUT, Telefono, Correo) en conformidad a la Ley 19.628 de Proteccion de Datos.
    """
    class Meta:
        model = Vecino
        fields = [
            'id_vecino',
            'rut',
            'nombre',
            'telefono',
            'correo',
            'direccion',
            'territorio',
            'fecha_registro',
        ]
        read_only_fields = ['id_vecino', 'fecha_registro']
        extra_kwargs = {
            'rut': {'help_text': 'RUT chileno del vecino (visible enmascarado para operadores).'},
            'nombre': {'help_text': 'Nombre completo del vecino o dirigente.'},
            'telefono': {'help_text': 'Teléfono de contacto (protegido en salidas).'},
            'correo': {'help_text': 'Correo electrónico (protegido en salidas).'},
        }

    def to_internal_value(self, data):
        data = _restaurar_enmascarados_en_edicion(self.instance, data, ('rut', 'telefono', 'correo'))
        return super().to_internal_value(data)

    def validate_rut(self, value):
        return validar_formato_rut(value)

    def validate_nombre(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError('El nombre del vecino es obligatorio.')
        return value.strip()

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['rut'] = mask_rut(instance.rut)
        data['telefono'] = mask_phone(instance.telefono)
        data['correo'] = mask_email(instance.correo)
        return data


# ==============================================================================
# TRANSACCION DEL NEGOCIO: GESTIONES Y ACTIVIDADES TERRITORIALES
# ==============================================================================
class ActividadAdminSerializer(serializers.ModelSerializer):
    """
    Perfil Administrador: Auditoria completa, datos de contacto sin censura,
    revisor interno, notas de observacion de evidencia y enlaces a Tubo de Trabajo.
    """
    delegacion_nombre = serializers.ReadOnlyField(source='id_delegacion.nombre')
    funcionario_nombre = serializers.ReadOnlyField(source='id_funcionario.nombre')
    tipo_nombre = serializers.ReadOnlyField(source='id_tipo.nombre')

    class Meta:
        model = Actividad
        fields = [
            'id_actividad',
            'codigo',
            'fecha',
            'id_delegacion',
            'delegacion_nombre',
            'id_funcionario',
            'funcionario_nombre',
            'id_vecino',
            'solicitante',
            'rut_solicitante',
            'telefono',
            'correo',
            'direccion',
            'territorio',
            'contacto',
            'id_tipo',
            'tipo_nombre',
            'solicitud',
            'accion',
            'responsable',
            'item_evaluacion',
            'ingreso_tubo',
            'id_compromiso',
            'fecha_limite_tubo',
            'area_apoyo_tubo',
            'estado',
            'codigo_evidencia',
            'estado_evidencia',
            'tipo_impacto',
            'observacion_revision',
            'fecha_revision',
            'usuario_creador',
            'usuario_revisor',
        ]
        read_only_fields = [
            'id_actividad',
            'codigo',
            'codigo_evidencia',
            'fecha_revision',
            'usuario_creador',
            'usuario_revisor',
        ]

    def validate_rut_solicitante(self, value):
        if value:
            return validar_formato_rut(value)
        return value


class ActividadUserSerializer(serializers.ModelSerializer):
    """
    Perfil Operador / Estandar: Permite registrar y actualizar gestiones operacionales,
    pero protege datos personales del vecino solicitante en las respuestas JSON y excluye
    campos confidenciales de auditoria interna.
    """
    delegacion_nombre = serializers.ReadOnlyField(source='id_delegacion.nombre')
    funcionario_nombre = serializers.ReadOnlyField(source='id_funcionario.nombre')
    tipo_nombre = serializers.ReadOnlyField(source='id_tipo.nombre')

    class Meta:
        model = Actividad
        fields = [
            'id_actividad',
            'codigo',
            'fecha',
            'id_delegacion',
            'delegacion_nombre',
            'id_funcionario',
            'funcionario_nombre',
            'id_vecino',
            'solicitante',
            'rut_solicitante',
            'telefono',
            'correo',
            'direccion',
            'territorio',
            'contacto',
            'id_tipo',
            'tipo_nombre',
            'solicitud',
            'accion',
            'responsable',
            'item_evaluacion',
            'ingreso_tubo',
            'estado',
            'estado_evidencia',
            'tipo_impacto',
        ]
        read_only_fields = ['id_actividad', 'codigo', 'estado_evidencia']

    def to_internal_value(self, data):
        data = _restaurar_enmascarados_en_edicion(
            self.instance, data, ('rut_solicitante', 'telefono', 'correo', 'contacto')
        )
        return super().to_internal_value(data)

    def validate_rut_solicitante(self, value):
        if value:
            return validar_formato_rut(value)
        return value

    def to_representation(self, instance):
        data = super().to_representation(instance)
        data['rut_solicitante'] = mask_rut(instance.rut_solicitante)
        data['telefono'] = mask_phone(instance.telefono)
        data['correo'] = mask_email(instance.correo)
        data['contacto'] = '[PROTEGIDO - LEY 19.628]' if instance.contacto else 'Sin contacto'
        return data
