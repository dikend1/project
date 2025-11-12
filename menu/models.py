from django.db import models
from django.urls import reverse

class Menu(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    url = models.CharField(max_length=200, blank=True)
    parent = models.ForeignKey('self', blank=True, null=True, related_name='children', on_delete=models.CASCADE)
    menu = models.ForeignKey(Menu, related_name='items', on_delete=models.CASCADE)
    name_url = models.CharField(max_length=200, blank=True)


    class Meta:
        unique_together = ('menu', 'name')

    def __str__(self):
        return self.name

    def get_url(self):
        if self.name_url:
            try:
                return reverse(self.name_url)
            except Exception:
                pass
        return self.url or '#'


