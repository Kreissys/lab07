from django.contrib import admin
from .models import Autor, Receta, Comentario

@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ("id", "nombre", "email")
    search_fields = ("nombre", "email")

@admin.register(Receta)
class RecetaAdmin(admin.ModelAdmin):
    list_display = ("id", "titulo", "autor", "fecha_publicacion")
    list_filter = ("autor",)
    search_fields = ("titulo", "ingredientes", "preparacion")

@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = ("id", "receta", "nombre", "fecha")
    list_filter = ("receta",)
    search_fields = ("nombre", "texto")
