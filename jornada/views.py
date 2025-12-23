from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from . import models, forms

@login_required
def dashboard_passado(request):
    """Lista as épocas (Timeline)"""
    # Garante que o usuário tem um perfil de Paciente
    paciente, created = models.Paciente.objects.get_or_create(user=request.user)
    
    epocas = paciente.epocas.all().order_by('ano_inicio')
    
    return render(request, 'jornada/passado_list.html', {
        'epocas': epocas,
        'paciente': paciente
    })

@login_required
def criar_epoca(request):
    paciente = get_object_or_404(models.Paciente, user=request.user)
    
    if request.method == 'POST':
        form = forms.EpocaForm(request.POST)
        if form.is_valid():
            epoca = form.save(commit=False)
            epoca.paciente = paciente
            epoca.save()
            messages.success(request, 'Nova época adicionada com sucesso!')
            return redirect('dashboard_passado')
    else:
        form = forms.EpocaForm()
    
    return render(request, 'jornada/form_generico.html', {
        'form': form, 
        'titulo': 'Nova Época',
        'botao': 'Criar Época'
    })

@login_required
def detalhe_epoca(request, epoca_id):
    """Mostra os detalhes da época e lista as memórias dela"""
    paciente = get_object_or_404(models.Paciente, user=request.user)
    epoca = get_object_or_404(models.Epoca, id=epoca_id, paciente=paciente)
    
    # Form para adicionar nova memória nesta página mesmo
    if request.method == 'POST':
        form = forms.MemoriaForm(request.POST)
        if form.is_valid():
            memoria = form.save(commit=False)
            memoria.epoca = epoca
            memoria.save()
            messages.success(request, 'Memória registrada.')
            return redirect('detalhe_epoca', epoca_id=epoca.id)
    else:
        form = forms.MemoriaForm()

    return render(request, 'jornada/epoca_detail.html', {
        'epoca': epoca,
        'memorias': epoca.memorias.all(),
        'form_memoria': form
    })

@login_required
def dashboard_futuro(request):
    paciente = get_object_or_404(models.Paciente, user=request.user)
    
    # Tenta pegar a visão ativa do usuário
    visao = models.VisaoFuturo.objects.filter(paciente=paciente, ativo=True).first()
    
    # Se não existe visão, redireciona para criar
    if not visao:
        return redirect('criar_visao')
    
    # Se já existe, mostra o dashboard com as metas
    metas = visao.metas.all().order_by('-prioridade')
    
    # Processamento do formulário de Nova Meta na mesma página
    if request.method == 'POST':
        form = forms.MetaObjetivoForm(request.POST)
        if form.is_valid():
            nova_meta = form.save(commit=False)
            nova_meta.visao = visao
            nova_meta.save()
            messages.success(request, 'Nova meta definida!')
            return redirect('dashboard_futuro')
    else:
        form = forms.MetaObjetivoForm()

    return render(request, 'jornada/futuro_dashboard.html', {
        'visao': visao,
        'metas': metas,
        'form_meta': form
    })

@login_required
def criar_visao(request):
    paciente = get_object_or_404(models.Paciente, user=request.user)
    
    # Se já tem visão, não deixa criar outra por enquanto (simplicidade)
    if models.VisaoFuturo.objects.filter(paciente=paciente, ativo=True).exists():
        return redirect('dashboard_futuro')

    if request.method == 'POST':
        form = forms.VisaoFuturoForm(request.POST)
        if form.is_valid():
            visao = form.save(commit=False)
            visao.paciente = paciente
            visao.save()
            messages.success(request, 'Visão de futuro definida com sucesso!')
            return redirect('dashboard_futuro')
    else:
        form = forms.VisaoFuturoForm()
    
    return render(request, 'jornada/form_generico.html', {
        'form': form,
        'titulo': 'Definindo seu Norte (Future Authoring)',
        'botao': 'Salvar Visão'
    })




@login_required
def dashboard_presente(request):
    paciente = get_object_or_404(models.Paciente, user=request.user)
    
    # Processa o formulário de adição
    if request.method == 'POST':
        form = forms.TracoForm(request.POST)
        if form.is_valid():
            traco = form.save(commit=False)
            traco.paciente = paciente
            traco.save()
            messages.success(request, f'{traco.nome} adicionado ao seu perfil.')
            return redirect('dashboard_presente')
    else:
        form = forms.TracoForm()

    # Separa os dados para o template
    virtudes = paciente.tracos.filter(tipo='virtude')
    defeitos = paciente.tracos.filter(tipo='defeito')

    return render(request, 'jornada/presente_dashboard.html', {
        'form': form,
        'virtudes': virtudes,
        'defeitos': defeitos
    })



