from django.contrib import admin
from .models import DetalleFactura, Factura, SecuenciaFactura


class DetalleInline(admin.TabularInline):
    model = DetalleFactura
    extra = 0


@admin.register(Factura)
class FacturaAdmin(admin.ModelAdmin):
    list_display = ['numero', 'fecha_emision', 'cliente', 'total', 'metodo_pago', 'is_active']
    list_filter = ['is_active', 'metodo_pago']
    search_fields = ['numero', 'cliente__nombre']
    inlines = [DetalleInline]


@admin.register(SecuenciaFactura)
class SecuenciaFacturaAdmin(admin.ModelAdmin):
    list_display = ['year', 'correlativo']
