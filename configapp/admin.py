from django.contrib import admin
from .models import Category, RoomSize,Room,User,Deal,Employee
admin.site.register([Category,RoomSize,Room,User,Deal,Employee])
