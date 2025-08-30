# productos/management/commands/inicializar_roles.py
from django.core.management.base import BaseCommand
from productos.models import Rol

class Command(BaseCommand):
    help = 'Crea roles iniciales: admin y cajero'

    def handle(self, *args, **options):
        roles = [
            {'codigo': 'admin', 'nombre': 'Administrador'},
            {'codigo': 'cajero', 'nombre': 'Cajero'},
        ]

        for rol_data in roles:
            rol, created = Rol.objects.get_or_create(
                codigo=rol_data['codigo'],
                defaults={'nombre': rol_data['nombre']}
            )
            if created:
                self.stdout.write(
                    self.style.SUCCESS(f"✅ Rol '{rol.nombre}' creado")
                )
            else:
                self.stdout.write(
                    self.style.NOTICE(f"ℹ️ Rol '{rol.nombre}' ya existe")
                )