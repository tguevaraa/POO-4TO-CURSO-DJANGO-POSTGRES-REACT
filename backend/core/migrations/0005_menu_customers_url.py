from django.db import migrations


def set_url(apps, schema_editor):
    MenuItem = apps.get_model('core', 'MenuItem')
    MenuItem.objects.filter(name='Listado de Clientes').update(url_name='customers:cliente_list')


def unset_url(apps, schema_editor):
    MenuItem = apps.get_model('core', 'MenuItem')
    MenuItem.objects.filter(name='Listado de Clientes').update(url_name='')


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0004_menu_catalog_urls'),
    ]

    operations = [
        migrations.RunPython(set_url, unset_url),
    ]
