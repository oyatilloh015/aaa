from django.contrib import admin
from market.models import UzumTest,SavachaTest, UzumMarket, User, Book, UserBook
@admin.register(UzumTest)
class UzumTestAdmin(admin.ModelAdmin):
    list_display = ("email","nomi","uzunligi")
@admin.register(SavachaTest)
class SavachaTestAdmin(admin.ModelAdmin):
    list_display = ("nomi","tafsiya","narxi","qolgan","sotuvda_borligi")
@admin.register(UzumMarket)
class UzumMarketAdmin(admin.ModelAdmin):
    list_display = ("rasm",)
@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ("ism",)
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ("title",)
@admin.register(UserBook)
class UserBookAdmin(admin.ModelAdmin):
    list_display = ("name",)