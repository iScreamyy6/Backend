"""
Script maestro para dejar la base de datos activa (MySQL en AWS EC2 o SQLite en local)
100% limpia con funcionarios, vecinos, gestiones, compromisos Kanban, evidencias y metas
usando exclusivamente nombres municipales reales para la presentación final.
"""
import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Municipalidad.settings')

import django
django.setup()

from django.db import connection
from django.contrib.auth.models import User
from organizacion.models import Funcionario, Delegacion
from actividades.models import Vecino, Actividad, AtencionCiudadana, GestionSocial
from agenda.models import Compromiso
from resultados.models import IndicadorDelegacion, MetaFuncionario, ItemMeta


def run_step(args):
    print(f"\n>>> Ejecutando: {' '.join(args)}")
    res = subprocess.run([sys.executable] + args, cwd=BASE_DIR)
    if res.returncode != 0:
        sys.exit(res.returncode)


if __name__ == '__main__':
    print("=" * 72)
    print(f"MIGRACIÓN A DATOS REALES DE PRESENTACIÓN")
    print(f"Motor BD detectado: {connection.vendor} -> {connection.settings_dict.get('NAME')}")
    print("=" * 72)

    run_step(['manage.py', 'migrate', '--noinput'])
    run_step(['manage.py', 'poblar_datos'])
    run_step(['actualizar_cuentas_usuarios.py'])
    run_step(['poblar_datos_limpios.py'])

    # Auditoría estricta de cero nombres ficticios o de prueba
    prohibidos = [
        'flash', 'heman', 'he-man', 'acuaman', 'aquaman', 'spider',
        'capitán', 'capitan', 'pantera', 'hulk', 'batman', 'superman',
        'thor', 'marvel', 'edit test', 'test_supervisor'
    ]
    hallazgos = []
    revisiones = [
        ('User.username', User.objects.values_list('username', flat=True)),
        ('User.first_name', User.objects.values_list('first_name', flat=True)),
        ('User.last_name', User.objects.values_list('last_name', flat=True)),
        ('Funcionario.nombre', Funcionario.objects.values_list('nombre', flat=True)),
        ('Delegacion.responsable', Delegacion.objects.values_list('responsable', flat=True)),
        ('Vecino.nombre', Vecino.objects.values_list('nombre', flat=True)),
        ('Actividad.responsable', Actividad.objects.values_list('responsable', flat=True)),
        ('Actividad.solicitante', Actividad.objects.values_list('solicitante', flat=True)),
        ('Compromiso.responsable', Compromiso.objects.values_list('responsable', flat=True)),
        ('Compromiso.solicitante', Compromiso.objects.values_list('solicitante', flat=True)),
        ('IndicadorDelegacion.responsable', IndicadorDelegacion.objects.values_list('responsable', flat=True)),
        ('MetaFuncionario.funcionario', MetaFuncionario.objects.values_list('id_funcionario__nombre', flat=True)),
        ('MetaFuncionario.item', MetaFuncionario.objects.values_list('item', flat=True)),
        ('ItemMeta.nombre', ItemMeta.objects.values_list('nombre', flat=True)),
        ('AtencionCiudadana.solicitante', AtencionCiudadana.objects.values_list('solicitante', flat=True)),
        ('GestionSocial.usuario', GestionSocial.objects.values_list('usuario', flat=True)),
    ]
    for origen, valores in revisiones:
        for v in valores:
            txt = (v or '').lower()
            if any(p in txt for p in prohibidos):
                hallazgos.append((origen, v))

    print("\n" + "=" * 72)
    print(f"AUDITORÍA FINAL EN {connection.vendor.upper()}: {len(hallazgos)} coincidencias ficticias.")
    if hallazgos:
        print("HALLAZGOS DETECTADOS:", hallazgos)
        sys.exit(1)
    print("[OK] Base de datos 100% limpia con nombres reales lista para presentación.")
    print("=" * 72)
