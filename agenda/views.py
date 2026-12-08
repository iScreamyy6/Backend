from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone

from .models import Compromiso
from organizacion.models import Delegacion, Funcionario


class EmptyValues:
    def __getattr__(self, name):
        return ''
    def __getitem__(self, key):
        return ''
    def get(self, key, default=''):
        return default


@login_required(login_url='login')
def lista_compromisos(request):
    q = request.GET.get('q', '').strip()
    delegacion_activa_id = request.session.get('delegacion_activa_id')
    perfil = getattr(request.user, 'perfil', None) if request.user.is_authenticated else None
    rol_codigo = perfil.rol.codigo if (perfil and perfil.rol) else ''
    es_admin_usuario = bool(
        request.user.is_superuser
        or request.user.groups.filter(name='Administrador').exists()
        or rol_codigo == 'ROL-ADM'
    )
    es_todas = (str(delegacion_activa_id).strip().upper() in ('TODAS', '0')) if es_admin_usuario else False

    compromisos = Compromiso.objects.select_related('id_delegacion', 'id_responsable')
    if es_admin_usuario:
        if not es_todas and delegacion_activa_id:
            try:
                compromisos = compromisos.filter(id_delegacion_id=int(delegacion_activa_id))
            except (ValueError, TypeError):
                pass
    else:
        # Supervisores, Delegados y Funcionarios: restringir estrictamente a su delegación correspondiente
        del_propia_id = None
        if perfil and perfil.delegacion_activa:
            del_propia_id = perfil.delegacion_activa_id
        elif perfil and perfil.delegaciones_autorizadas.exists():
            del_propia_id = perfil.delegaciones_autorizadas.first().pk
        else:
            from organizacion.models import Funcionario as _FuncionarioCheck
            func_obj = _FuncionarioCheck.objects.filter(user=request.user).first()
            if func_obj and func_obj.id_delegacion:
                del_propia_id = func_obj.id_delegacion_id

        if del_propia_id:
            compromisos = compromisos.filter(id_delegacion_id=del_propia_id)
        elif not es_todas and delegacion_activa_id:
            try:
                compromisos = compromisos.filter(id_delegacion_id=int(delegacion_activa_id))
            except (ValueError, TypeError):
                pass
    # ── Filtro por usuario Administrativo: solo sus propios compromisos ───────
    if request.user.is_authenticated:
        es_admin_grp = (
            request.user.is_superuser
            or request.user.groups.filter(name='Administrador').exists()
        )
        es_supervisor_grp = (
            es_admin_grp
            or request.user.groups.filter(name='Supervisor').exists()
        )
        if not es_supervisor_grp:
            from organizacion.models import Funcionario as _Func
            func_propio = _Func.objects.filter(user=request.user).first()
            q_propio = Q(usuario_creador=request.user)
            if func_propio:
                q_propio |= Q(id_responsable=func_propio)
            compromisos = compromisos.filter(q_propio)
    # ──────────────────────────────────────────────────────────────────────────

    if q:
        compromisos = compromisos.filter(
            Q(codigo__icontains=q) |
            Q(actividad__icontains=q) |
            Q(solicitante__icontains=q) |
            Q(responsable__icontains=q) |
            Q(territorio__icontains=q)
        )

    contexto = {
        'compromisos': compromisos,
        'cantidad': compromisos.count(),
        'q': q,
    }
    return render(request, 'agenda/lista_compromisos.html', contexto)


@login_required(login_url='login')
def detalle_compromiso(request, compromiso_id):
    compromiso = get_object_or_404(
        Compromiso.objects.select_related('id_delegacion', 'id_responsable'),
        pk=compromiso_id
    )
    return render(request, 'agenda/detalle_compromiso.html', {'compromiso': compromiso})


@login_required(login_url='login')
def formulario_compromiso(request):
    delegacion_activa_id = request.session.get('delegacion_activa_id')
    es_todas = str(delegacion_activa_id).strip().upper() in ('TODAS', '0')
    delegacion_activa = None
    if not es_todas and delegacion_activa_id:
        try:
            delegacion_activa = Delegacion.objects.filter(pk=int(delegacion_activa_id), estado='Activa').first()
        except (ValueError, TypeError):
            pass
    if not delegacion_activa:
        perfil_u = getattr(request.user, 'perfil', None)
        if perfil_u and perfil_u.delegacion_activa:
            delegacion_activa = perfil_u.delegacion_activa
        else:
            delegacion_activa = Delegacion.objects.filter(estado='Activa').first()
    funcionarios = Funcionario.objects.filter(activo=True).order_by('nombre')

    ultimo = Compromiso.objects.order_by('-id_compromiso').first()
    siguiente_id = (ultimo.id_compromiso + 1) if ultimo else 1
    codigo_sugerido = f"TUB-{siguiente_id:05d}"
    hoy = timezone.now().date()

    if request.method == 'POST':
        fecha_solicitud = request.POST.get('fecha_solicitud') or hoy
        tipo = request.POST.get('tipo', 'EXT')
        actividad = request.POST.get('actividad', '').strip()
        solicitante = request.POST.get('solicitante', '').strip()
        territorio = request.POST.get('territorio', '').strip()
        responsable_nombre = request.POST.get('responsable', '').strip()
        fecha_compromiso = request.POST.get('fecha_compromiso') or None
        area_apoyo = request.POST.get('area_apoyo', '').strip()
        estado = request.POST.get('estado', 'INGRESADO')
        observaciones = request.POST.get('observaciones', '').strip()

        if not actividad or not solicitante or not responsable_nombre or not fecha_compromiso:
            messages.error(request, 'Por favor complete todos los campos obligatorios (*).')
            return render(request, 'agenda/formulario_compromiso.html', {
                'funcionarios': funcionarios,
                'delegacion_activa': delegacion_activa,
                'codigo_sugerido': codigo_sugerido,
                'valores': request.POST,
            })

        funcionario_obj = Funcionario.objects.filter(nombre__iexact=responsable_nombre).first()
        if not funcionario_obj:
            funcionario_obj = Funcionario.objects.filter(nombre__icontains=responsable_nombre).first()

        compromiso = Compromiso.objects.create(
            usuario_creador=request.user if request.user.is_authenticated else None,
            id_delegacion=delegacion_activa or (funcionario_obj.id_delegacion if funcionario_obj else Delegacion.objects.first()),
            id_responsable=funcionario_obj,
            fecha_solicitud=fecha_solicitud,
            tipo=tipo,
            actividad=actividad,
            solicitante=solicitante,
            territorio=territorio,
            responsable=responsable_nombre,
            fecha_compromiso=fecha_compromiso,
            area_apoyo=area_apoyo,
            estado=estado,
            observaciones=observaciones,
        )

        messages.success(
            request,
            f'¡Compromiso ingresado exitosamente al Tubo de Trabajo! Código Oficial Asignado: {compromiso.codigo}.'
        )
        return redirect('agenda:lista_compromisos')

    return render(request, 'agenda/formulario_compromiso.html', {
        'funcionarios': funcionarios,
        'delegacion_activa': delegacion_activa,
        'codigo_sugerido': codigo_sugerido,
        'hoy': hoy.strftime('%Y-%m-%d'),
        'valores': EmptyValues(),
    })


def puede_mover_compromiso(user, compromiso):
    """
    Determina si un usuario puede mover o cambiar de estado un compromiso en el tablero Kanban.
    Regla de negocio:
    - Los Administradores (is_superuser o ROL-ADM / ROL-COORD) pueden mover cualquier actividad.
    - Los usuarios no-admin solo pueden mover sus propias actividades (creadas por ellos o donde son el responsable).
    - NO pueden mover actividades de otros funcionarios ni de otras delegaciones.
    """
    if not user.is_authenticated:
        return False

    # 1. Administrador General o Superusuario: Control total
    if user.is_superuser:
        return True
    perfil = getattr(user, 'perfil', None)
    rol_codigo = perfil.rol.codigo if (perfil and perfil.rol) else ''
    if rol_codigo in ('ROL-ADM', 'ROL-COORD'):
        return True

    # 2. Si el compromiso fue creado directamente por este usuario
    if hasattr(compromiso, 'usuario_creador') and compromiso.usuario_creador_id == user.pk:
        return True

    # 3. Si la actividad vinculada fue creada por este usuario
    if compromiso.id_actividad and hasattr(compromiso.id_actividad, 'usuario_creador') and compromiso.id_actividad.usuario_creador_id == user.pk:
        return True

    # 4. Si el usuario actual es el responsable asignado (por nombre o funcionario)
    user_nombres = {
        user.username.strip().lower(),
        user.get_full_name().strip().lower(),
        user.first_name.strip().lower(),
    }
    user_nombres.discard('')

    resp_text = (compromiso.responsable or '').strip().lower()
    resp_obj_name = (compromiso.id_responsable.nombre or '').strip().lower() if compromiso.id_responsable else ''

    for u_name in user_nombres:
        if u_name and (u_name == resp_text or u_name == resp_obj_name or u_name in resp_text or resp_text in u_name):
            return True

    return False


@login_required(login_url='login')
def resumen_agenda(request):
    delegacion_activa_id = request.session.get('delegacion_activa_id')
    user = request.user

    es_admin = user.is_authenticated and (
        user.is_superuser or (
            getattr(user, 'perfil', None) and getattr(user.perfil, 'rol', None) and user.perfil.rol.codigo in ('ROL-ADM', 'ROL-COORD')
        )
    )

    # Visibilidad contextual: filtrar según la delegación activa o ver todas
    delegacion_activa_id = request.session.get('delegacion_activa_id')
    perfil = getattr(user, 'perfil', None) if user.is_authenticated else None
    rol_codigo = perfil.rol.codigo if (perfil and perfil.rol) else ''
    es_admin_usuario = bool(
        user.is_superuser
        or user.groups.filter(name='Administrador').exists()
        or rol_codigo == 'ROL-ADM'
    )
    es_todas = (str(delegacion_activa_id).strip().upper() in ('TODAS', '0')) if es_admin_usuario else False

    # Sincronización preventiva: asegurar que toda gestión marcada ingreso_tubo=True tenga su Compromiso en Kanban
    from actividades.models import Actividad as _ActividadTubo
    for act_sin_comp in _ActividadTubo.objects.filter(
        ingreso_tubo=True, id_compromiso__isnull=True, compromisos_tubo__isnull=True
    ):
        act_sin_comp._sincronizar_compromiso()

    compromisos = Compromiso.objects.select_related(
        'id_delegacion', 'id_responsable', 'id_actividad', 'usuario_creador'
    )
    es_admin_grp = user.is_authenticated and (
        user.is_superuser or user.groups.filter(name='Administrador').exists()
    )
    es_supervisor_grp = user.is_authenticated and (
        es_admin_grp or user.groups.filter(name='Supervisor').exists()
    )

    if es_admin_usuario:
        if not es_todas and delegacion_activa_id:
            try:
                compromisos = compromisos.filter(id_delegacion_id=int(delegacion_activa_id))
            except (ValueError, TypeError):
                pass
    elif es_supervisor_grp:
        # Supervisores y Delegados: restringir a su delegación correspondiente
        del_propia_id = None
        if perfil and perfil.delegacion_activa:
            del_propia_id = perfil.delegacion_activa_id
        elif perfil and perfil.delegaciones_autorizadas.exists():
            del_propia_id = perfil.delegaciones_autorizadas.first().pk
        else:
            from organizacion.models import Funcionario as _FuncionarioCheck
            func_obj = _FuncionarioCheck.objects.filter(user=user).first()
            if func_obj and func_obj.id_delegacion:
                del_propia_id = func_obj.id_delegacion_id

        if del_propia_id:
            compromisos = compromisos.filter(id_delegacion_id=del_propia_id)
        elif not es_todas and delegacion_activa_id:
            try:
                compromisos = compromisos.filter(id_delegacion_id=int(delegacion_activa_id))
            except (ValueError, TypeError):
                pass
    else:
        # Administrativo / Funcionario: ve siempre sus propios compromisos (creados o asignados a él),
        # independientemente de qué delegación estuviera seleccionada al momento de asignarlos.
        func_propio = Funcionario.objects.filter(user=user).first()
        q_propio = Q(usuario_creador=user) | Q(id_actividad__usuario_creador=user)
        if func_propio:
            q_propio |= Q(id_responsable=func_propio) | Q(id_actividad__id_funcionario=func_propio)
        if user.get_full_name():
            q_propio |= Q(responsable__iexact=user.get_full_name().strip())
        compromisos = compromisos.filter(q_propio)

    # ── Filtros opcionales del Tablero Kanban (Búsqueda, Responsable, Área de Apoyo) ──
    filtro_q = request.GET.get('q', '').strip()
    filtro_resp = request.GET.get('responsable', '').strip()
    filtro_apoyo = request.GET.get('area_apoyo', '').strip()

    if filtro_q:
        compromisos = compromisos.filter(
            Q(codigo__icontains=filtro_q) |
            Q(actividad__icontains=filtro_q) |
            Q(solicitante__icontains=filtro_q) |
            Q(territorio__icontains=filtro_q) |
            Q(responsable__icontains=filtro_q)
        )
    if filtro_resp:
        compromisos = compromisos.filter(responsable__icontains=filtro_resp)
    if filtro_apoyo:
        compromisos = compromisos.filter(area_apoyo__icontains=filtro_apoyo)

    # Convertir queryset a lista y evaluar permisos de movimiento por tarjeta
    # (solo se pueden mover las actividades propias a menos que seas admin)
    lista_compromisos_eval = list(compromisos)
    for c in lista_compromisos_eval:
        c.puede_mover = puede_mover_compromiso(user, c)

    # Listas auxiliares para los filtros select
    responsables_disponibles = sorted(list({c.responsable for c in compromisos.exclude(responsable__isnull=True).exclude(responsable='')}))
    areas_disponibles = sorted(list({c.area_apoyo for c in compromisos.exclude(area_apoyo__isnull=True).exclude(area_apoyo='')}))

    total = len(lista_compromisos_eval)
    hoy = timezone.now().date()

    # Columna Atrasado: compromisos con estado ATRASADO o fecha_compromiso vencida sin Realizar
    ESTADOS_ACTIVOS = {'INGRESADO', 'PENDIENTE', 'EN PROCESO'}
    for c in lista_compromisos_eval:
        c._estado_norm = (c.estado or 'INGRESADO').strip().upper()

    col_atrasados = [
        c for c in lista_compromisos_eval
        if c._estado_norm == 'ATRASADO'
        or (
            c._estado_norm in ESTADOS_ACTIVOS
            and c.fecha_compromiso is not None
            and c.fecha_compromiso < hoy
        )
    ]
    ids_atrasados = {c.pk for c in col_atrasados}

    # Excluir de columnas normales los que ya aparecen en Atrasado
    col_ingresados = [
        c for c in lista_compromisos_eval
        if c._estado_norm not in {'PENDIENTE', 'EN PROCESO', 'ATRASADO', 'REALIZADO'} and c.pk not in ids_atrasados
    ]
    col_pendientes = [c for c in lista_compromisos_eval if c._estado_norm == 'PENDIENTE' and c.pk not in ids_atrasados]
    col_proceso = [c for c in lista_compromisos_eval if c._estado_norm == 'EN PROCESO' and c.pk not in ids_atrasados]
    col_realizados = [c for c in lista_compromisos_eval if c._estado_norm == 'REALIZADO']

    total_realizados = len(col_realizados)
    tasa_resolucion = round((total_realizados / total * 100) if total > 0 else 0, 1)

    contexto = {
        'total': total,
        'col_ingresados': col_ingresados,
        'col_pendientes': col_pendientes,
        'col_proceso': col_proceso,
        'col_realizados': col_realizados,
        'col_atrasados': col_atrasados,
        'total_realizados': total_realizados,
        'total_proceso': len(col_proceso),
        'total_pendientes': len(col_pendientes),
        'total_atrasados': len(col_atrasados),
        'tasa_resolucion': tasa_resolucion,
        'es_admin': es_admin,
        'filtro_q': filtro_q,
        'filtro_resp': filtro_resp,
        'filtro_apoyo': filtro_apoyo,
        'responsables_disponibles': responsables_disponibles,
        'areas_disponibles': areas_disponibles,
    }
    return render(request, 'agenda/resumen_agenda.html', contexto)


@login_required(login_url='login')
def cambiar_estado_compromiso(request, compromiso_id, nuevo_estado):
    compromiso = get_object_or_404(
        Compromiso.objects.select_related('id_responsable', 'id_actividad', 'usuario_creador'),
        pk=compromiso_id
    )

    # Validar permisos: no se pueden mover actividades de otros a menos que seas admin
    if not puede_mover_compromiso(request.user, compromiso):
        messages.error(
            request,
            f'Acceso restringido: No puedes mover la actividad {compromiso.codigo} porque está asignada a otro funcionario. Solo el responsable o un Administrador pueden moverla.'
        )
        return redirect('agenda:resumen_agenda')

    estados_validos = {
        'INGRESADO': 'Ingresado',
        'PENDIENTE': 'Pendiente',
        'EN PROCESO': 'En Proceso',
        'ATRASADO': 'Atrasado',
        'REALIZADO': 'Realizado',
    }

    estado_upper = nuevo_estado.upper()
    if estado_upper in estados_validos:
        compromiso.estado = estado_upper
        campos_guardar = ['estado']

        # Si se reactiva una gestión atrasada o se proporciona nueva_fecha
        hoy = timezone.now().date()
        nueva_fecha_param = request.GET.get('nueva_fecha') or request.POST.get('nueva_fecha')

        if nueva_fecha_param:
            try:
                from datetime import datetime
                compromiso.fecha_compromiso = datetime.strptime(nueva_fecha_param, '%Y-%m-%d').date()
                campos_guardar.append('fecha_compromiso')
            except ValueError:
                pass
        elif estado_upper == 'EN PROCESO' and compromiso.fecha_compromiso and compromiso.fecha_compromiso < hoy:
            # Si estaba atrasada y se reactiva a EN PROCESO, se renueva automáticamente la fecha a hoy + 7 días
            from datetime import timedelta
            compromiso.fecha_compromiso = hoy + timedelta(days=7)
            campos_guardar.append('fecha_compromiso')

        compromiso.save(update_fields=campos_guardar)

        # Sincronización bidireccional y robusta con la gestión asociada en Actividades
        from actividades.models import Actividad
        actividades_a_actualizar = []
        if compromiso.id_actividad:
            actividades_a_actualizar.append(compromiso.id_actividad)
        for act in Actividad.objects.filter(id_compromiso=compromiso):
            if act not in actividades_a_actualizar:
                actividades_a_actualizar.append(act)

        mapa_estados_actividad = {
            'INGRESADO': 'Ingresado',
            'PENDIENTE': 'Pendiente',
            'EN PROCESO': 'En Proceso',
            'ATRASADO': 'Atrasado',
            'REALIZADO': 'Realizado',
        }
        nuevo_est_act = mapa_estados_actividad.get(estado_upper, 'Ingresado')
        for act in actividades_a_actualizar:
            if act.estado != nuevo_est_act:
                act.estado = nuevo_est_act
                act.save(update_fields=['estado'])
            if not compromiso.id_actividad_id:
                compromiso.id_actividad = act
                compromiso.save(update_fields=['id_actividad'])

        if 'fecha_compromiso' in campos_guardar:
            messages.success(
                request,
                f'Compromiso {compromiso.codigo} reactivado a: En Proceso. Nueva fecha de compromiso asignada: {compromiso.fecha_compromiso.strftime("%d/%m/%Y")}.'
            )
        else:
            messages.success(request, f'Compromiso {compromiso.codigo} actualizado a: {estados_validos[estado_upper]}.')
    else:
        messages.error(request, 'Estado no válido.')

    return redirect('agenda:resumen_agenda')