from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CadastroForm # Vamos criar esse form abaixo

def cadastro(request):
    if request.method == 'POST':
        form = CadastroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user) # Loga o usuário assim que cadastra
            return redirect('dashboard_passado')
    else:
        form = CadastroForm()
    return render(request, 'accounts/cadastro.html', {'form': form})