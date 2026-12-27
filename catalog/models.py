from django.db import models


# Create your models here.
class Category(models.Model):
    title = models.CharField(max_length=100, verbose_name="Category Title")
    description = models.TextField(default="Описание отсутствует", verbose_name="Category Description")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'
        ordering = ['title']


class Product(models.Model):
    title = models.CharField(max_length=100, verbose_name="Product Title")
    description = models.TextField(default="Описание отсутствует", verbose_name="Product Description")
    picture = models.ImageField(
        upload_to="photos/",
        blank=True, null=True,
        verbose_name="Product Image",
        help_text="Загрузить фото товара",
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="Категория",
    )
    price = models.DecimalField(
        max_digits=10, decimal_places=2, verbose_name="Product Price"
    )
    created_at = models.DateField(
        auto_now_add=True, verbose_name="Product Creation Date"
    )
    updated_at = models.DateField(auto_now=True, verbose_name="Product Update Date")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Продукт'
        verbose_name_plural = 'Продукция'
        ordering = ['title']