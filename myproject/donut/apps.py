from django.apps import AppConfig


class DonutConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'donut'
    verbose_name = 'Магазин пончиков'

class productsAppConfig(AppConfig):
    name = "products_app"
    verbose_name = 'Магазин "Диобет"'
