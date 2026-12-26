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

class UzumMarket(TimeStampedModel):
    rasm = models.ImageField(null=True, blank=True)
class User(TimeStampedModel):
    ism = models.CharField(null=True, blank=True)
    def __str__(self):
        return str(self.ism)
class Book(TimeStampedModel):
    title = models.CharField(null=True, blank=True)
    def __str__(self):
        return str(self.title)
class UserBook(TimeStampedModel):
    name = models.CharField(null=True, blank=True)
    # user = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True)
    # book = models.OneToOneField(Book, on_delete=models.CASCADE, null=True, blank=True)
    # user = models.ForeignKey(User, on_delete=models.CASCADE)
    # book = models.ForeignKey(Book, on_delete=models.CASCADE)
    user = models.ManyToManyField(User)
    book = models.ManyToManyField(Book)