"""
Suite de Pruebas Automatizadas de la API RESTful (Evaluacion Sumativa #4)
SGR - Municipalidad de La Serena
Cubre:
1. Emision y refresco de tokens JWT (/api/token/, /api/token/refresh/).
2. Control de acceso 401 Unauthorized sin Bearer token.
3. CRUD Completo de Mantenedor 1 (Delegaciones) con restricciones de perfil.
4. CRUD Completo de Mantenedor 2 (Vecinos) y validacion de Serializadores Diferenciados.
5. CRUD de Transaccion Central (Gestiones / Actividades).
6. Verificacion de documentacion OpenAPI 3 y Swagger UI (/api/schema/, /api/docs/).
"""

import os
import sys
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Municipalidad.settings')
django.setup()

from django.test import TestCase, Client
from django.contrib.auth.models import User, Group
from rest_framework import status
from organizacion.models import Delegacion, Funcionario
from actividades.models import Vecino, Actividad, TipoAtencion


class SgrApiRestTestCase(TestCase):
    def setUp(self):
        self.client = Client()

        # Grupos de seguridad
        self.grupo_admin, _ = Group.objects.get_or_create(name='Administrador')
        self.grupo_operador, _ = Group.objects.get_or_create(name='Supervisor')

        # Usuario Administrador
        self.admin_user = User.objects.create_user(
            username='admin_api',
            password='Password123!',
            email='admin@laserena.cl',
            is_staff=True,
            is_superuser=True
        )
        self.admin_user.groups.add(self.grupo_admin)

        # Usuario Operador Estandar
        self.operador_user = User.objects.create_user(
            username='operador_api',
            password='Password123!',
            email='operador@laserena.cl'
        )
        self.operador_user.groups.add(self.grupo_operador)

        # Datos base para pruebas
        self.delegacion = Delegacion.objects.create(
            nombre='Delegacion Las Companias Test',
            direccion='Esmeralda 1234',
            comuna='La Serena',
            ambito='Urbano',
            responsable='Juan Perez',
            foco_estrategico='Atencion Social',
            estado='Activa'
        )

        self.vecino = Vecino.objects.create(
            rut='15.987.654-3',
            nombre='Carlos Vecino Real',
            telefono='+56912345678',
            correo='carlos.vecino@gmail.com',
            direccion='Calle Los Aromos 456',
            territorio='Las Companias'
        )

        self.funcionario = Funcionario.objects.create(
            nombre='Funcionario Test',
            cargo='Gestor Territorial',
            id_delegacion=self.delegacion,
            user=self.operador_user
        )

        self.tipo_atencion = TipoAtencion.objects.create(
            nombre='Alumbrado Publico',
            descripcion='Atenciones de luminarias',
            estado='Activo'
        )

        self.actividad = Actividad.objects.create(
            codigo='GES-TEST-001',
            id_delegacion=self.delegacion,
            id_funcionario=self.funcionario,
            id_vecino=self.vecino,
            solicitante=self.vecino.nombre,
            rut_solicitante=self.vecino.rut,
            telefono=self.vecino.telefono,
            correo=self.vecino.correo,
            direccion=self.vecino.direccion,
            territorio=self.vecino.territorio,
            contacto='Contacto Directo Privado',
            id_tipo=self.tipo_atencion,
            fecha='2026-11-25',
            solicitud='Reparacion de luminaria en pasaje',
            accion='Se deriva a cuadrilla municipal',
            responsable='Funcionario Test',
            item_evaluacion='Operatividad Barrial',
            ingreso_tubo=True,
            estado='Pendiente',
            observacion_revision='Nota confidencial de revision interna',
            usuario_creador=self.admin_user
        )

    def _obtener_token(self, username, password):
        resp = self.client.post('/api/token/', {
            'username': username,
            'password': password
        }, content_type='application/json')
        self.assertEqual(resp.status_code, status.HTTP_200_OK)
        return resp.json()['access'], resp.json()['refresh']

    # 1. Pruebas de Autenticacion JWT
    def test_01_autenticacion_jwt_emision_y_refresco(self):
        access_token, refresh_token = self._obtener_token('admin_api', 'Password123!')
        self.assertTrue(len(access_token) > 20)
        self.assertTrue(len(refresh_token) > 20)

        # Refresco de token
        resp_refresh = self.client.post('/api/token/refresh/', {
            'refresh': refresh_token
        }, content_type='application/json')
        self.assertEqual(resp_refresh.status_code, status.HTTP_200_OK)
        nuevo_access = resp_refresh.json()['access']
        self.assertTrue(len(nuevo_access) > 20)

    def test_02_seguridad_bloqueo_sin_token(self):
        # Acceso no autorizado debe retornar 401
        resp = self.client.get('/api/v1/delegaciones/')
        self.assertEqual(resp.status_code, status.HTTP_401_UNAUTHORIZED)

    # 2. Mantenedor 1: Delegaciones (CRUD y RBAC)
    def test_03_crud_delegaciones_admin_y_operador(self):
        admin_token, _ = self._obtener_token('admin_api', 'Password123!')
        oper_token, _ = self._obtener_token('operador_api', 'Password123!')

        auth_admin = {'HTTP_AUTHORIZATION': f'Bearer {admin_token}'}
        auth_oper = {'HTTP_AUTHORIZATION': f'Bearer {oper_token}'}

        # GET: ambos pueden listar, pero Operador no ve campos sensibles/internos (direccion, responsable)
        resp_list = self.client.get('/api/v1/delegaciones/', **auth_oper)
        self.assertEqual(resp_list.status_code, status.HTTP_200_OK)
        self.assertGreaterEqual(len(resp_list.json()), 1)
        item_oper = resp_list.json()[0]
        self.assertNotIn('direccion', item_oper)
        self.assertNotIn('responsable', item_oper)

        resp_list_admin = self.client.get('/api/v1/delegaciones/', **auth_admin)
        self.assertEqual(resp_list_admin.status_code, status.HTTP_200_OK)
        self.assertIn('direccion', resp_list_admin.json()[0])
        self.assertIn('responsable', resp_list_admin.json()[0])

        # POST: Operador no puede crear (403 Forbidden)
        payload_nueva = {
            'nombre': 'Delegacion Rural Norte Nueva',
            'direccion': 'Ruta 5 Norte Km 15',
            'comuna': 'La Serena',
            'ambito': 'Rural',
            'responsable': 'Maria Gonzalez',
            'estado': 'Activa'
        }
        resp_post_oper = self.client.post('/api/v1/delegaciones/', payload_nueva, content_type='application/json', **auth_oper)
        self.assertEqual(resp_post_oper.status_code, status.HTTP_403_FORBIDDEN)

        # POST: Admin si puede crear (201 Created)
        resp_post_admin = self.client.post('/api/v1/delegaciones/', payload_nueva, content_type='application/json', **auth_admin)
        self.assertEqual(resp_post_admin.status_code, status.HTTP_201_CREATED)
        creada_id = resp_post_admin.json()['id_delegacion']

        # PATCH: Admin actualiza
        resp_patch = self.client.patch(
            f'/api/v1/delegaciones/{creada_id}/',
            {'responsable': 'Maria Gonzalez Actualizada'},
            content_type='application/json',
            **auth_admin
        )
        self.assertEqual(resp_patch.status_code, status.HTTP_200_OK)
        self.assertEqual(resp_patch.json()['responsable'], 'Maria Gonzalez Actualizada')

        # DELETE: Admin elimina
        resp_del = self.client.delete(f'/api/v1/delegaciones/{creada_id}/', **auth_admin)
        self.assertEqual(resp_del.status_code, status.HTTP_204_NO_CONTENT)

    # 3. Mantenedor 2: Vecinos y Proteccion de Datos Sensibles (Differentiated Serializers)
    def test_04_serializadores_diferenciados_vecinos(self):
        admin_token, _ = self._obtener_token('admin_api', 'Password123!')
        oper_token, _ = self._obtener_token('operador_api', 'Password123!')

        auth_admin = {'HTTP_AUTHORIZATION': f'Bearer {admin_token}'}
        auth_oper = {'HTTP_AUTHORIZATION': f'Bearer {oper_token}'}

        # Consulta como ADMIN: datos reales y completos
        resp_admin = self.client.get(f'/api/v1/vecinos/{self.vecino.id_vecino}/', **auth_admin)
        self.assertEqual(resp_admin.status_code, status.HTTP_200_OK)
        data_admin = resp_admin.json()
        self.assertEqual(data_admin['rut'], '15.987.654-3')
        self.assertEqual(data_admin['telefono'], '+56912345678')
        self.assertEqual(data_admin['correo'], 'carlos.vecino@gmail.com')
        self.assertEqual(data_admin['direccion'], 'Calle Los Aromos 456')

        # Consulta como OPERADOR: datos sensibles ocultos por completo (Ley 19.628)
        resp_oper = self.client.get(f'/api/v1/vecinos/{self.vecino.id_vecino}/', **auth_oper)
        self.assertEqual(resp_oper.status_code, status.HTTP_200_OK)
        data_oper = resp_oper.json()
        self.assertNotIn('rut', data_oper)
        self.assertNotIn('telefono', data_oper)
        self.assertNotIn('correo', data_oper)
        self.assertNotIn('direccion', data_oper)
        self.assertEqual(data_oper['nombre'], 'Carlos Vecino Real')

        # Operador puede crear un vecino con datos reales y la respuesta oculta los sensibles
        payload_vecino_op = {
            'rut': '18.765.432-1',
            'nombre': 'Vecino Creado Por Operador',
            'telefono': '+56999887766',
            'correo': 'vecino.op@gmail.com',
            'direccion': 'Av. Balmaceda 500',
            'territorio': 'Centro',
        }
        resp_op_post = self.client.post(
            '/api/v1/vecinos/', payload_vecino_op, content_type='application/json', **auth_oper
        )
        self.assertEqual(resp_op_post.status_code, status.HTTP_201_CREATED)
        nuevo_id = resp_op_post.json()['id_vecino']
        self.assertNotIn('rut', resp_op_post.json())
        self.assertNotIn('direccion', resp_op_post.json())
        vecino_bd = Vecino.objects.get(pk=nuevo_id)
        self.assertEqual(vecino_bd.rut, '18.765.432-1')
        self.assertEqual(vecino_bd.correo, 'vecino.op@gmail.com')

        # PUT enviado por operador sin los campos ocultos no borra los datos reales en BD
        resp_op_put = self.client.put(
            f'/api/v1/vecinos/{nuevo_id}/',
            {
                'nombre': 'Vecino Operador Actualizado',
                'territorio': 'Centro',
            },
            content_type='application/json',
            **auth_oper,
        )
        self.assertEqual(resp_op_put.status_code, status.HTTP_200_OK)
        vecino_bd.refresh_from_db()
        self.assertEqual(vecino_bd.nombre, 'Vecino Operador Actualizado')
        self.assertEqual(vecino_bd.rut, '18.765.432-1')
        self.assertEqual(vecino_bd.correo, 'vecino.op@gmail.com')
        self.assertEqual(vecino_bd.direccion, 'Av. Balmaceda 500')

        # Validacion de RUT invalido retorna 400 Bad Request JSON
        resp_rut_inv = self.client.post(
            '/api/v1/vecinos/',
            {'rut': 'rut-malo', 'nombre': 'Test Invalido'},
            content_type='application/json',
            **auth_admin,
        )
        self.assertEqual(resp_rut_inv.status_code, status.HTTP_400_BAD_REQUEST)

    # 4. Transaccion Central: Gestiones Municipales, BOLA/IDOR y Serializadores Diferenciados
    def test_05_transaccion_gestiones_crud_y_seguridad(self):
        admin_token, _ = self._obtener_token('admin_api', 'Password123!')
        oper_token, _ = self._obtener_token('operador_api', 'Password123!')

        auth_admin = {'HTTP_AUTHORIZATION': f'Bearer {admin_token}'}
        auth_oper = {'HTTP_AUTHORIZATION': f'Bearer {oper_token}'}

        # Admin visualiza auditoria interna y observaciones
        resp_ges_admin = self.client.get(f'/api/v1/gestiones/{self.actividad.id_actividad}/', **auth_admin)
        self.assertEqual(resp_ges_admin.status_code, status.HTTP_200_OK)
        data_admin = resp_ges_admin.json()
        self.assertEqual(data_admin['observacion_revision'], 'Nota confidencial de revision interna')
        self.assertEqual(data_admin['rut_solicitante'], '15.987.654-3')

        # Operador NO ve datos sensibles (rut, telefono, correo, direccion, contacto) ni observacion_revision
        resp_ges_oper = self.client.get(f'/api/v1/gestiones/{self.actividad.id_actividad}/', **auth_oper)
        self.assertEqual(resp_ges_oper.status_code, status.HTTP_200_OK)
        data_oper = resp_ges_oper.json()
        self.assertNotIn('observacion_revision', data_oper)
        self.assertNotIn('rut_solicitante', data_oper)
        self.assertNotIn('telefono', data_oper)
        self.assertNotIn('correo', data_oper)
        self.assertNotIn('direccion', data_oper)
        self.assertNotIn('contacto', data_oper)

        # Operador puede crear gestion en su delegacion con datos de solicitante reales
        payload_ges = {
            'fecha': '2026-11-26',
            'id_delegacion': self.delegacion.id_delegacion,
            'id_funcionario': self.funcionario.id_funcionario,
            'solicitante': 'Ana Ciudadana',
            'rut_solicitante': '17.654.321-8',
            'telefono': '+56911223344',
            'correo': 'ana.ciudadana@gmail.com',
            'direccion': 'Pasaje Privado 123',
            'solicitud': 'Poda preventiva de arbol en avenida',
            'accion': 'Se coordina con Parques y Jardines',
            'responsable': 'Funcionario Test',
            'item_evaluacion': 'Areas Verdes',
            'estado': 'Pendiente',
        }
        resp_post = self.client.post('/api/v1/gestiones/', payload_ges, content_type='application/json', **auth_oper)
        self.assertEqual(resp_post.status_code, status.HTTP_201_CREATED)
        self.assertEqual(resp_post.json()['solicitante'], 'Ana Ciudadana')
        self.assertNotIn('rut_solicitante', resp_post.json())
        self.assertNotIn('direccion', resp_post.json())
        ges_creada = Actividad.objects.get(pk=resp_post.json()['id_actividad'])
        self.assertEqual(ges_creada.rut_solicitante, '17.654.321-8')
        self.assertEqual(ges_creada.direccion, 'Pasaje Privado 123')

        # Mitigacion BOLA / IDOR: Operador no puede ver ni crear gestiones en otra delegacion
        delegacion_ext = Delegacion.objects.create(
            nombre='Delegacion Externa Test',
            direccion='Calle Externa 99',
            comuna='La Serena',
            ambito='Rural',
            responsable='Otro Encargado',
            estado='Activa',
        )
        func_ext = Funcionario.objects.create(
            nombre='Otro Funcionario',
            cargo='Gestor',
            id_delegacion=delegacion_ext,
        )
        act_ext = Actividad.objects.create(
            codigo='GES-EXT-999',
            id_delegacion=delegacion_ext,
            id_funcionario=func_ext,
            fecha='2026-11-26',
            solicitud='Gestion privada de otra delegacion',
            accion='En curso',
            responsable='Otro Funcionario',
            item_evaluacion='Seguridad',
            estado='Pendiente',
            usuario_creador=self.admin_user,
        )
        resp_bola_get = self.client.get(f'/api/v1/gestiones/{act_ext.id_actividad}/', **auth_oper)
        self.assertEqual(resp_bola_get.status_code, status.HTTP_404_NOT_FOUND)

        resp_bola_post = self.client.post(
            '/api/v1/gestiones/',
            {
                'fecha': '2026-11-27',
                'id_delegacion': delegacion_ext.id_delegacion,
                'id_funcionario': func_ext.id_funcionario,
                'solicitante': 'Intento Externo',
                'solicitud': 'Intento de creacion en delegacion ajena',
                'accion': 'Bloqueado',
                'responsable': 'Otro',
                'item_evaluacion': 'Seguridad',
                'estado': 'Pendiente',
            },
            content_type='application/json',
            **auth_oper,
        )
        self.assertEqual(resp_bola_post.status_code, status.HTTP_403_FORBIDDEN)

        # Manejo JSON de excepciones: eliminar delegacion con dependencias retorna 409 Conflict JSON
        resp_del_prot = self.client.delete(
            f'/api/v1/delegaciones/{self.delegacion.id_delegacion}/', **auth_admin
        )
        self.assertEqual(resp_del_prot.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(resp_del_prot.json()['code'], 'protected_error')

    # 5. Documentacion Swagger y OpenAPI 3
    def test_06_endpoints_documentacion_swagger(self):
        resp_schema = self.client.get('/api/schema/')
        self.assertEqual(resp_schema.status_code, status.HTTP_200_OK)

        resp_docs = self.client.get('/api/docs/')
        self.assertEqual(resp_docs.status_code, status.HTTP_200_OK)
        self.assertIn(b'swagger-ui', resp_docs.content.lower())

        resp_swagger = self.client.get('/api/swagger/')
        self.assertEqual(resp_swagger.status_code, status.HTTP_200_OK)
        self.assertIn(b'swagger-ui', resp_swagger.content.lower())


if __name__ == '__main__':
    from django.test.runner import DiscoverRunner
    runner = DiscoverRunner(verbosity=2)
    failures = runner.run_tests(['test_api'])
    sys.exit(bool(failures))
