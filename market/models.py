from django.db import models

class TimeStampedModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    class Meta:
        abstract = True

class UzumTest(TimeStampedModel):
    email = models.EmailField(null=True, blank=True)
    nomi = models.CharField(max_length=15, null=True, blank=True)
    uzunligi = models.CharField(max_length=100, null=True, blank=True)

class SavachaTest(TimeStampedModel):
    nomi = models.CharField(max_length=100, null=True, blank=True)
    tafsiya = models.TextField(null=True, blank=True)
    narxi = models.DecimalField(max_digits=10, decimal_places=5,null=True, blank=True)
    qolgan = models.PositiveIntegerField(null=True, blank=True)
    sotuvda_borligi = models.BooleanField(default=False)

a = 2
