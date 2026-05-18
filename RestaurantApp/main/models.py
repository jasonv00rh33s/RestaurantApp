from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва категорії")
    slug = models.SlugField(max_length=100, unique=True, verbose_name="Слаг (для URL)")

    class Meta:
        verbose_name = "Категорія"
        verbose_name_plural = "Категорії"

    def __str__(self):
        return self.name
    
class Dish(models.Model):
    category = models.ForeignKey(
        Category, 
        on_delete=models.CASCADE, 
        related_name='dishes', 
        verbose_name="Категорія"
    )
    name = models.CharField(max_length=150, verbose_name="Назва страви")
    description = models.TextField(verbose_name="Опис страви")
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Ціна")
    image_path = models.CharField(max_length=255, blank=True, verbose_name="Шлях до фото в static")
    is_available = models.BooleanField(default=True, verbose_name="В наявності")

    class Meta:
        verbose_name = "Страва"
        verbose_name_plural = "Страви"

    def __str__(self):
        return self.name