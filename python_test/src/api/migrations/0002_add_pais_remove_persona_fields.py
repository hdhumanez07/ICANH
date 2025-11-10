# Generated migration for adding pais field to MarcaVehiculo and removing fields from Persona

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('api', '0001_initial'),
    ]

    operations = [
        # Add pais field to MarcaVehiculo
        migrations.AddField(
            model_name='marcavehiculo',
            name='pais',
            field=models.CharField(default='', max_length=100),
            preserve_default=False,
        ),
        # Remove apellido from Persona
        migrations.RemoveField(
            model_name='persona',
            name='apellido',
        ),
        # Remove telefono from Persona
        migrations.RemoveField(
            model_name='persona',
            name='telefono',
        ),
    ]
