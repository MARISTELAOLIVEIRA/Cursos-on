from django.db import models
from usuarios.models import Usuario
from datetime import datetime


class Cursos(models.Model):
    nome = models.CharField(max_length = 100)
    descricao = models.TextField()
    thumb = models.ImageField(upload_to = "thumb_cursos")

    def __str__(self) -> str:
        return self.nome


class Aulas(models.Model):
    nome = models.CharField(max_length = 100)
    descricao = models.TextField()
    # campo legado para upload de vídeo/arquivo
    aula = models.FileField(upload_to = "aulas", blank=True, null=True)
    # novo campo: URL de vídeo (YouTube, Vimeo, etc.)
    video_url = models.URLField(blank=True, null=True)
    # novo campo: material complementar (doc, pdf, pptx, etc.)
    material = models.FileField(upload_to = "materiais", blank=True, null=True)
    curso = models.ForeignKey(Cursos, on_delete = models.DO_NOTHING)


    def __str__(self) -> str:
        return self.nome

    def has_video(self):
        return bool(self.video_url or self.aula)

    def has_material(self):
        return bool(self.material)


class Comentarios(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete = models.DO_NOTHING)
    comentario = models.TextField()
    data = models.DateTimeField(default = datetime.now)
    aula = models.ForeignKey(Aulas, on_delete = models.DO_NOTHING)
    
    class Meta:
        verbose_name = "Comentário"
    
    def __str__(self) -> str:
        return self.usuario.nome

class NotasAulas(models.Model):
    choices = (
        ('p', 'Péssimo'),
        ('r', 'Ruim'),
        ('re', 'Regular'),
        ('b', 'bom'),
        ('o', 'Ótimo')
    )

    aula = models.ForeignKey(Aulas, on_delete=models.DO_NOTHING)
    nota = models.CharField(max_length=50, choices=choices)
    usuario = models.ForeignKey(Usuario, on_delete=models.DO_NOTHING)

