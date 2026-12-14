"""
Script para sincronizar y conectar nombres de usuario y correos institucionales
reales con cada funcionario municipal (@laserena.cl), reemplazando cuentas
legacy o ficticias por nombres reales sin duplicados.
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Municipalidad.settings')
django.setup()

from django.db import connection
from django.contrib.auth.models import User, Group
from organizacion.models import Funcionario, PerfilUsuario, Rol, Delegacion
from actividades.models import Actividad, AtencionCiudadana, Evidencia
from agenda.models import Compromiso
from resultados.models import IndicadorDelegacion, MetaFuncionario

print(f"[DB ACTIVA] Motor: {connection.vendor} | Base: {connection.settings_dict.get('NAME')}")
User.objects.filter(username__in=['test_supervisor_eva3', 'nuevo_supervisor_test', 'test_user_suite', 'test_api_suite_user']).delete()

grp_admin = Group.objects.get(name='Administrador')
grp_super = Group.objects.get(name='Supervisor')
grp_adminis = Group.objects.get(name='Administrativo')

rol_adm = Rol.objects.filter(codigo='ROL-ADM').first()
rol_coord = Rol.objects.filter(codigo='ROL-COORD').first()
rol_del = Rol.objects.filter(codigo='ROL-DEL').first()
rol_ter = Rol.objects.filter(codigo='ROL-TER').first()
rol_ges = Rol.objects.filter(codigo='ROL-GES').first() or Rol.objects.filter(codigo='ROL-OPE').first()
rol_ope = Rol.objects.filter(codigo='ROL-OPE').first()
rol_dis = Rol.objects.filter(codigo='ROL-DIS').first()

# 1. Renombrar Delegaciones a responsables reales
delegaciones_resp = {
    1: 'Rodrigo Morales Araya',
    2: 'Andrés Fuentes Bravo',
    3: 'Carolina Araya Cortés',
    4: 'Mauricio Olivares Zepeda',
}
for did, resp_real in delegaciones_resp.items():
    Delegacion.objects.filter(pk=did).update(responsable=resp_real)

IndicadorDelegacion.objects.filter(responsable='He-Man').update(responsable='Rodrigo Morales Araya')
IndicadorDelegacion.objects.filter(responsable='Thor').update(responsable='Andrés Fuentes Bravo')
IndicadorDelegacion.objects.filter(responsable='Batman').update(responsable='Carolina Araya Cortés')
IndicadorDelegacion.objects.filter(responsable='Superman').update(responsable='Mauricio Olivares Zepeda')

# 2. Mapeo completo de los 8 funcionarios reales (incluyendo alias antiguos y nombres previos)
cuentas_oficiales = [
    {
        'aliases': ['heman', 'delegado_d01', 'rmorales'],
        'new_username': 'rmorales',
        'email': 'rmorales@laserena.cl',
        'first_name': 'Rodrigo',
        'last_name': 'Morales',
        'rol': rol_del,
        'grupo': grp_super,
        'func_id': 1,
        'func_nombre': 'Rodrigo Morales Araya',
        'old_func_names': ['He-Man'],
    },
    {
        'aliases': ['acuaman', 'operador_d02', 'fcontreras'],
        'new_username': 'fcontreras',
        'email': 'fcontreras@laserena.cl',
        'first_name': 'Felipe',
        'last_name': 'Contreras',
        'rol': rol_ter,
        'grupo': grp_adminis,
        'func_id': 2,
        'func_nombre': 'Felipe Contreras Silva',
        'old_func_names': ['Acuaman'],
    },
    {
        'aliases': ['flash', 'operador_d01', 'mrojas'],
        'new_username': 'mrojas',
        'email': 'mrojas@laserena.cl',
        'first_name': 'Matías',
        'last_name': 'Rojas',
        'rol': rol_ges,
        'grupo': grp_adminis,
        'func_id': 3,
        'func_nombre': 'Matías Rojas Tapia',
        'old_func_names': ['Flash'],
    },
    {
        'aliases': ['panteranegra', 'palfaro'],
        'new_username': 'palfaro',
        'email': 'palfaro@laserena.cl',
        'first_name': 'Patricio',
        'last_name': 'Alfaro',
        'rol': rol_ope,
        'grupo': grp_adminis,
        'func_id': 4,
        'func_nombre': 'Patricio Alfaro Vega',
        'old_func_names': ['Pantera Negra'],
    },
    {
        'aliases': ['capitanamarvel', 'diserco', 'cdiaz'],
        'new_username': 'cdiaz',
        'email': 'cdiaz@laserena.cl',
        'first_name': 'Camila',
        'last_name': 'Díaz',
        'rol': rol_dis,
        'grupo': grp_adminis,
        'func_id': 5,
        'func_nombre': 'Camila Díaz Muñoz',
        'old_func_names': ['Capitana Marvel'],
    },
    {
        'aliases': ['hulk', 'jcastillo'],
        'new_username': 'jcastillo',
        'email': 'jcastillo@laserena.cl',
        'first_name': 'Javier',
        'last_name': 'Castillo',
        'rol': rol_ges,
        'grupo': grp_adminis,
        'func_id': 6,
        'func_nombre': 'Javier Castillo Muñoz',
        'old_func_names': ['Hulk'],
    },
    {
        'aliases': ['capitanamerica', 'dmunoz'],
        'new_username': 'dmunoz',
        'email': 'dmunoz@laserena.cl',
        'first_name': 'Daniela',
        'last_name': 'Muñoz',
        'rol': rol_ges,
        'grupo': grp_adminis,
        'func_id': 7,
        'func_nombre': 'Daniela Muñoz Cortés',
        'old_func_names': ['Capitán América'],
    },
    {
        'aliases': ['spiderman', 'ssepulveda'],
        'new_username': 'ssepulveda',
        'email': 'ssepulveda@laserena.cl',
        'first_name': 'Sebastián',
        'last_name': 'Sepúlveda',
        'rol': rol_ter,
        'grupo': grp_adminis,
        'func_id': 8,
        'func_nombre': 'Sebastián Sepúlveda Toro',
        'old_func_names': ['Spider-Man'],
    },
]

for info in cuentas_oficiales:
    target_username = info['new_username']
    u = User.objects.filter(username=target_username).first()
    if not u:
        for alias in info['aliases']:
            u = User.objects.filter(username=alias).first()
            if u:
                break
    if not u:
        u = User.objects.create(username=target_username)
    else:
        # Eliminar otros aliases residuales reasignando referencias FK primero
        for alias in info['aliases']:
            if alias != target_username:
                dup = User.objects.filter(username=alias).exclude(pk=u.pk).first()
                if dup:
                    AtencionCiudadana.objects.filter(id_usuario_responsable=dup).update(id_usuario_responsable=u)
                    Actividad.objects.filter(usuario_creador=dup).update(usuario_creador=u)
                    Compromiso.objects.filter(usuario_creador=dup).update(usuario_creador=u)
                    MetaFuncionario.objects.filter(usuario_registro=dup).update(usuario_registro=u)
                    Evidencia.objects.filter(usuario_validador=dup).update(usuario_validador=u)
                    Funcionario.objects.filter(user=dup).update(user=u)
                    dup.delete()

    u.username = target_username
    u.email = info['email']
    u.first_name = info['first_name']
    u.last_name = info['last_name']
    u.set_password('admin')
    u.is_active = True
    u.save()

    u.groups.clear()
    u.groups.add(info['grupo'])

    f = Funcionario.objects.filter(pk=info['func_id']).first()
    if not f:
        for old_n in info['old_func_names'] + [info['func_nombre']]:
            f = Funcionario.objects.filter(nombre__icontains=old_n).first()
            if f:
                break
    if f:
        f.nombre = info['func_nombre']
        f.user = u
        f.save()
        Actividad.objects.filter(id_funcionario=f).update(responsable=info['func_nombre'], usuario_creador=u)
        Compromiso.objects.filter(id_responsable=f).update(responsable=info['func_nombre'], usuario_creador=u)

    for old_n in info['old_func_names']:
        Actividad.objects.filter(responsable__iexact=old_n).update(responsable=info['func_nombre'])
        Compromiso.objects.filter(responsable__iexact=old_n).update(responsable=info['func_nombre'])

    p, _ = PerfilUsuario.objects.get_or_create(user=u)
    p.rol = info['rol']
    if f and f.id_delegacion:
        p.delegacion_activa = f.id_delegacion
        p.delegaciones_autorizadas.add(f.id_delegacion)
    p.estado = 'Activo'
    p.save()
    print(f'[OK] Cuenta sincronizada: {u.username} | {u.email} -> Funcionario: {f.nombre if f else "None"}')

# 3. Actualizar admin y coordinador con nombres normales institucionales
u_admin = User.objects.filter(username='admin').first()
if u_admin:
    u_admin.email = 'admin@laserena.cl'
    u_admin.first_name = 'Ricardo'
    u_admin.last_name = 'Valdivia'
    u_admin.set_password('admin')
    u_admin.save()
    print(f'[OK] Usuario admin actualizado: {u_admin.username} ({u_admin.get_full_name()}) | {u_admin.email}')

u_coord = User.objects.filter(username='coordinador').first()
if u_coord:
    u_coord.email = 'coordinador@laserena.cl'
    u_coord.first_name = 'Claudio'
    u_coord.last_name = 'Alvarado'
    u_coord.set_password('admin')
    u_coord.save()
    print(f'[OK] Usuario coordinador actualizado: {u_coord.username} ({u_coord.get_full_name()}) | {u_coord.email}')

# 4. Eliminar cualquier cuenta o funcionario residual con nombres de superheroes
patrones_superheroes = [
    'heman', 'he-man', 'flash', 'acuaman', 'aquaman', 'spider',
    'capitan', 'capitán', 'pantera', 'marvel', 'hulk', 'batman', 'superman', 'thor'
]
fallback_user = u_admin or User.objects.order_by('id').first()
for u_extra in list(User.objects.all()):
    texto_u = f"{u_extra.username} {u_extra.first_name} {u_extra.last_name} {u_extra.email}".lower()
    if any(p in texto_u for p in patrones_superheroes):
        AtencionCiudadana.objects.filter(id_usuario_responsable=u_extra).update(id_usuario_responsable=fallback_user)
        Actividad.objects.filter(usuario_creador=u_extra).update(usuario_creador=fallback_user)
        Compromiso.objects.filter(usuario_creador=u_extra).update(usuario_creador=fallback_user)
        MetaFuncionario.objects.filter(usuario_registro=u_extra).update(usuario_registro=fallback_user)
        Evidencia.objects.filter(usuario_validador=u_extra).update(usuario_validador=fallback_user)
        Funcionario.objects.filter(user=u_extra).update(user=None)
        u_extra.delete()

for f_extra in list(Funcionario.objects.all()):
    if any(p in (f_extra.nombre or '').lower() for p in patrones_superheroes):
        MetaFuncionario.objects.filter(id_funcionario=f_extra).delete()
        Actividad.objects.filter(id_funcionario=f_extra).delete()
        Compromiso.objects.filter(id_responsable=f_extra).delete()
        f_extra.delete()

print('\n=== RESUMEN FINAL DE CUENTAS ===')
for u in User.objects.all().order_by('id'):
    f = getattr(u, 'funcionario', None) or Funcionario.objects.filter(user=u).first()
    p = getattr(u, 'perfil', None)
    grp = list(u.groups.values_list('name', flat=True))
    rol_cod = p.rol.codigo if p and p.rol else 'N/A'
    del_nom = p.delegacion_activa.nombre if p and p.delegacion_activa else 'N/A'
    print(f'User: {u.username:<15} | Email: {u.email:<26} | Grupo: {grp} | Rol: {rol_cod} | Del: {del_nom} | Func: {f.nombre if f else "None"}')
