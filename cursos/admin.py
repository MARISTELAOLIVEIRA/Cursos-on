from django.contrib import admin
from .models import Cursos, Aulas, Comentarios, NotasAulas


@admin.register(Cursos)
class CursosAdmin(admin.ModelAdmin):

    list_display = ('id', 'nome')


@admin.register(Aulas)
class AulasAdmin(admin.ModelAdmin):

    list_display = ('id', 'nome', 'curso', 'has_video', 'has_material')
    list_filter = ('curso',)
    search_fields = ('nome',)


admin.site.register(Comentarios)
admin.site.register(NotasAulas)

