from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=120)
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.nombre} <{self.email}>"

class Receta(models.Model):
    titulo = models.CharField(max_length=150)
    ingredientes = models.TextField(help_text="Lista de ingredientes")
    preparacion = models.TextField()
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='recetas')
    fecha_publicacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.titulo

class Comentario(models.Model):
    receta = models.ForeignKey(Receta, on_delete=models.CASCADE, related_name='comentarios')
    nombre = models.CharField(max_length=100)
    texto = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comentario de {self.nombre} en {self.receta.titulo}"
