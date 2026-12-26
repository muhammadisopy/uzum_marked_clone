from dataclasses import dataclass

from django.db import models


class TimeStampedModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class UzumTest(TimeStampedModel):
    email = models.EmailField(null=True, blank=True)
    mahsulot_narh = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    char = models.CharField(null=True, blank=True)
    text = models.TextField(null=True, blank=True)
    url = models.URLField(null=True, blank=True)
    integer = models.IntegerField(null=True, blank=True)
    float = models.FloatField(null=True, blank=True)
    positive = models.PositiveIntegerField(null=True, blank=True)
    date = models.DateField(null=True, blank=True)
    timefiled = models.TimeField(null=True, blank=True)
    datetimefiled = models.DateTimeField(null=True, blank=True)
    duration = models.DurationField(null=True, blank=True)
    boolean = models.BooleanField(default=False)
    filefield = models.FileField(null=True, blank=True)

# class UzumDateTest(TimeStampedModel):
#     time = models.TimeField(null=True, blank=True)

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
    # User = models.OneToOneField(User, on_delete=models.SET_NULL, null=True, blank=True)
    # Book = models.OneToOneField(Book, on_delete=models.CASCADE, null=True, blank=True)
    # User = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    # Book = models.ForeignKey(Book, on_delete=models.CASCADE, null=True, blank=True)
    User = models.ManyToManyField(User)
    Book = models.ManyToManyField(Book)