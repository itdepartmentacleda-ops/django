from django.contrib import admin
from freshshop.models import * 

# Register your models here.

admin.site.register(ImageType)
admin.site.register(Image)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(ProductDetail)