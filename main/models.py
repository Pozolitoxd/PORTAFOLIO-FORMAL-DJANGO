from django.db import models
from django.utils import timezone

# Create your models here.

class Proyecto(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='proyectos/', blank=True, null=True)
    url_proyecto = models.URLField(blank=True, null=True)
    url_github = models.URLField(blank=True, null=True)
    tecnologias = models.CharField(max_length=500, blank=True, null=True)
    fecha_creacion = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return self.titulo
    
    class Meta:
        ordering = ['-fecha_creacion']
