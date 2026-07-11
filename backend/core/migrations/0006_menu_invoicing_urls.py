from django.db import migrations


URLS = {
    'Facturas': 'invoicing:invoice_list',
    'Reportes': 'invoicing:invoice_list',
}


def set_urls(apps, schema_editor):
    MenuItem = apps.get_model('core', 'MenuItem')
    for name, url_name in URLS.items():
        MenuItem.objects.filter(name=name).update(url_name=url_name)


def unset_urls(apps, schema_editor):
    MenuItem = apps.get_model('core', 'MenuItem')
    for name in URLS:
        MenuItem.objects.filter(name=name).update(url_name='')


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0005_menu_customers_url'),
    ]

    operations = [
        migrations.RunPython(set_urls, unset_urls),
    ]
