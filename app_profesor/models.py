from django.db import models

# Create your models here.
class Profesor(models.Model):
    nombre = models.CharField(max_length=50)
    correo = models.CharField(max_length=50)
    

    def __str__(self):
        return f'Profesor: {self.nombre} {self.correo}'