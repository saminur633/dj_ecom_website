from django.db import models

# ✅ Use PascalCase for class names by convention
class Category(models.Model):
    title = models.CharField(max_length=150, unique=True)
    slug = models.SlugField(unique=True , max_length=150)
    featured = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['title']  # ✅ spelling is correct here

    def __str__(self):
        return self.title


class Product(models.Model):
    category = models.ForeignKey(Category, related_name='products', on_delete=models.CASCADE)
    title = models.CharField(max_length=250, unique=True)
    slug = models.SlugField(unique=True , max_length=250)
    featured = models.BooleanField(default=False)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    thumbnail = models.URLField()
    description = models.TextField(null=True, blank=True, default='N/A')
    in_stock = models.BooleanField(default=True)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)  # ✅ auto_now=True for updated date

    class Meta:
        ordering = ['id']  # ✅ spelling corrected from "odering" to "ordering"

    def __str__(self):
        return self.title
    @property
    def related(self):
        return self.category.products.all().exclude(pk=self.pk)


class Slider(models.Model):  # ✅ Class name capitalized
    title = models.CharField(max_length=50)  # ✅ Removed extra "models.models"
    banner = models.ImageField(upload_to='banner/')
    show = models.BooleanField(default=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
