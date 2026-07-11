from django.db import migrations


def set_url(apps, schema_editor):
    MenuItem = apps.get_model('core', 'MenuItem')
    MenuItem.objects.filter(name='Reportes').update(url_name='invoicing:reports_index')


def unset_url(apps, schema_editor):
    MenuItem = apps.get_model('core', 'MenuItem')
    MenuItem.objects.filter(name='Reportes').update(url_name='invoicing:invoice_list')


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0006_menu_invoicing_urls'),
    ]

    operations = [
        migrations.RunPython(set_url, unset_url),
    ]
