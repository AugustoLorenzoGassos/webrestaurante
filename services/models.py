from django.db import models

class Services(models.Model):
    title = models.CharField(max_length=100,verbose_name='Título')
    sub_title = models.CharField(max_length=200, verbose_name='Subtítulo')
    content = models.TextField(verbose_name="Descripción")
    image = models.ImageField(verbose_name="Imagen",upload_to='project')
    created = models.DateTimeField(auto_now_add=True,verbose_name="Fecha de creación")
    updated = models.DateTimeField(auto_now=True, verbose_name="Frecha de actualización")

    class Meta:
        verbose_name = 'Servicio'
        verbose_name_plural = 'Servicios'
        ordering = ['-updated']

    def __str__(self):
        return self.title + ' ' + self.sub_title

