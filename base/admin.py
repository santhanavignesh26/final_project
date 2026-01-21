from django.contrib import admin
from base.models import Category
from base.models import Articles

# Register your models here.



class categoryAdmin(admin.ModelAdmin):
    list_display=['Category_name']


class ArticlesAdmin(admin.ModelAdmin):
    list_display=['title','author','Category','updated_at','status','is_treanding']

    prepopulated_fields={
        'slug':('title',)
    }

admin.site.register(Category,categoryAdmin)

admin.site.register(Articles,ArticlesAdmin)