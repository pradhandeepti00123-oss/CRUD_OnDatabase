from django.contrib import admin
from app.models import*

# Register your models here.

class CustomViewWebpage(admin.ModelAdmin):
    list_display=['topic_name','name','url']
    list_display_links=['name']
    list_editable=['url']


admin.site.register(Topic)
admin.site.register(Webpage,CustomViewWebpage)
admin.site.register(AccessRecord)