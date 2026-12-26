from django.contrib import admin
from market.models import UzumTest,SavachaTest
@admin.register(UzumTest)
class UzumTestAdmin(admin.ModelAdmin):
    list_display = ("email","nomi","uzunligi")
@admin.register(SavachaTest)
class SavachaTestAdmin(admin.ModelAdmin):
    list_display = ("nomi","tafsiya","narxi","qolgan","sotuvda_borligi")