from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Usuario

# Se quisermos personalizar os campos que aparecem na lista de usuários
class CustomUserAdmin(UserAdmin):
    model = Usuario
    list_display = ['username', 'email', 'is_staff']
    
admin.site.register(Usuario, CustomUserAdmin)