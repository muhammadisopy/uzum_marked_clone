from django.contrib import admin
from market.models import UzumTest,  UzumMarket, User, Book, UserBook



@admin.register(UzumTest)
class UzumTestAdmin(admin.ModelAdmin):
    list_display = (
        'email',
        'mahsulot_narh',
        'char',
        'text',
        'url',
        'integer',
        'float',
        'positive',
        'date',
        'timefiled',
        'datetimefiled',
        'duration',
        'boolean',
        'filefield',
        'created',
        'updated',
    )
# @admin.register(UzumMarked)
# class UzumDateTest(admin.ModelAdmin):
#     list_display = (
#         'time',
#     )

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
