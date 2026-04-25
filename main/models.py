from django.db import models
from django.core.validators import ValidationError, FileExtensionValidator


class Category(models.Model):
    name = models.CharField(max_length=150, unique=True)

    def __str__(self):
        return f"{self.name}"

    def __repr__(self):
        return f"Pk: {self.pk}. {self.name}"


class Book(models.Model):
    name = models.CharField(max_length=255)
    text = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    views = models.IntegerField(default=0)
    image = models.ImageField(upload_to="images/", null=True, blank=True)
    video = models.FileField(upload_to="videos/", null=True, blank=True, validators=[FileExtensionValidator('mp4', 'avi')])
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='books')
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    published = models.BooleanField(default=True)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"Pk: {self.pk}. {self.name}"

    def clean(self):
        if self.price <= 0:
            raise ValidationError('Narx 0 dan katta bolishi kerak!!!')
        if len(self.name) > 255:
            raise ValidationError('sdfs')
        