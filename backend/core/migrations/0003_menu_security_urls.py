from django.db import migrations


URLS = {
    'Usuarios': 'security:user_list',
    'Roles': 'security:group_list',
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
        ('core', '0002_seed_menu'),
    ]

    operations = [
        migrations.RunPython(set_urls, unset_urls),
    ]
