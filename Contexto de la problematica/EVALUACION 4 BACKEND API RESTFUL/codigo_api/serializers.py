import re
from rest_framework import serializers
from organizacion.models import Delegacion
from actividades.models import Vecino, Actividad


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


def _preservar_sensibles_en_edicion(instance, data, campos_sensibles):
    """
    Si un usuario con minimos privilegios realiza PUT/PATCH sin incluir campos sensibles
    (porque no los visualiza en GET) o enviando placeholders, preserva los valores reales
    almacenados en la instancia existente.
    """
    if instance is None or not isinstance(data, dict):
        return data
    copia = data.copy()
    for campo in campos_sensibles:
        val = copia.get(campo, None)
        if campo not in copia or (isinstance(val, str) and ('*' in val or '[PROTEGIDO' in val)):
            copia[campo] = getattr(instance, campo)
    return copia


def _ocultar_campos_salida(data, campos_sensibles):
    """Elimina completamente los campos sensibles del diccionario JSON retornado."""
    for campo in campos_sensibles:
        data.pop(campo, None)
    return data


# ==============================================================================
# MANTENEDOR 1: DELEGACIONES MUNICIPALES (SERIALIZADORES DIFERENCIADOS)
# ==============================================================================
class DelegacionAdminSerializer(serializers.ModelSerializer):
    """
    Perfil Administrador: Acceso completo a todos los campos de la delegacion,
    incluyendo direccion fisica, responsable directo y fecha de creacion.
    """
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


class DelegacionPublicSerializer(serializers.ModelSerializer):
    """
    Perfil Usuario / Minimos Privilegios: Expone unicamente informacion publica
    y operacional de la delegacion, ocultando direccion, responsable y metadata interna.
    """
    class Meta:
        model = Delegacion
        fields = [
            'id_delegacion',
            'codigo',
            'nombre',
            'comuna',
            'ambito',
            'foco_estrategico',
            'estado',
        ]
        read_only_fields = fields


# Alias para compatibilidad retroactiva
DelegacionSerializer = DelegacionAdminSerializer


# ==============================================================================
# MANTENEDOR 2: VECINOS Y PADRON CIUDADANO (SERIALIZADORES DIFERENCIADOS)
# ==============================================================================
class VecinoAdminSerializer(serializers.ModelSerializer):
    """
    Perfil Administrador: Acceso total e irrestricto a los datos personales,
    RUT, telefono, correo y direccion domiciliaria real de los vecinos.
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
    Perfil Usuario / Minimos Privilegios: Permite registrar o actualizar datos
    operacionales, pero oculta por completo en la respuesta JSON los campos sensibles:
    RUT, telefono, correo y direccion de casa (Ley 19.628).
    """
    CAMPOS_SENSIBLES = ('rut', 'telefono', 'correo', 'direccion')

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
            'rut': {'help_text': 'RUT chileno del vecino (oculto en respuestas para operadores).'},
            'nombre': {'help_text': 'Nombre completo del vecino o dirigente.'},
            'telefono': {'help_text': 'Teléfono personal (oculto en respuestas para operadores).'},
            'correo': {'help_text': 'Correo personal (oculto en respuestas para operadores).'},
            'direccion': {'help_text': 'Dirección domiciliaria (oculta en respuestas para operadores).'},
        }

    def to_internal_value(self, data):
        data = _preservar_sensibles_en_edicion(self.instance, data, self.CAMPOS_SENSIBLES)
        return super().to_internal_value(data)

    def validate_rut(self, value):
        return validar_formato_rut(value)

    def validate_nombre(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError('El nombre del vecino es obligatorio.')
        return value.strip()

    def to_representation(self, instance):
        data = super().to_representation(instance)
        return _ocultar_campos_salida(data, self.CAMPOS_SENSIBLES)


# ==============================================================================
# TRANSACCION DEL NEGOCIO: GESTIONES Y ACTIVIDADES TERRITORIALES
# ==============================================================================
class ActividadAdminSerializer(serializers.ModelSerializer):
    """
    Perfil Administrador: Auditoria completa, datos de contacto y domicilio sin censura,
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
    Perfil Usuario / Minimos Privilegios: Expone unicamente campos operacionales
    de la gestion municipal. Oculta por completo datos sensibles del solicitante
    (RUT, telefono, correo, direccion de casa, contacto) y campos de auditoria interna.
    """
    CAMPOS_SENSIBLES = ('rut_solicitante', 'telefono', 'correo', 'direccion', 'contacto')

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
        data = _preservar_sensibles_en_edicion(self.instance, data, self.CAMPOS_SENSIBLES)
        return super().to_internal_value(data)

    def validate_rut_solicitante(self, value):
        if value:
            return validar_formato_rut(value)
        return value

    def to_representation(self, instance):
        data = super().to_representation(instance)
        return _ocultar_campos_salida(data, self.CAMPOS_SENSIBLES)
