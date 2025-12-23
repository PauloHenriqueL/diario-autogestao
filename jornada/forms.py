from django import forms
from . import models

class EpocaForm(forms.ModelForm):
    class Meta:
        model = models.Epoca
        fields = ['titulo', 'ano_inicio', 'ano_fim', 'descricao']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Ensino Médio'}),
            'ano_inicio': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ano'}),
            'ano_fim': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Ano'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class MemoriaForm(forms.ModelForm):
    class Meta:
        model = models.Memoria
        fields = ['titulo', 'descricao_evento', 'impacto_emocional', 'consequencias_aprendizado', 'resolvido']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título da memória'}),
            'descricao_evento': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'O que aconteceu objetivamente?'}),
            'impacto_emocional': forms.Select(attrs={'class': 'form-select'}),
            'consequencias_aprendizado': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Como isso te afetou?'}),
            'resolvido': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class VisaoFuturoForm(forms.ModelForm):
    class Meta:
        model = models.VisaoFuturo
        fields = ['futuro_ideal', 'futuro_indesejado']
        widgets = {
            'futuro_ideal': forms.Textarea(attrs={
                'class': 'form-control border-success', 
                'rows': 8, 
                'placeholder': 'Descreva quem você quer ser em 3 a 5 anos se tudo der certo...'
            }),
            'futuro_indesejado': forms.Textarea(attrs={
                'class': 'form-control border-danger', 
                'rows': 8, 
                'placeholder': 'Descreva onde você vai parar se mantiver seus piores hábitos...'
            }),
        }

class MetaObjetivoForm(forms.ModelForm):
    class Meta:
        model = models.MetaObjetivo
        fields = ['titulo', 'descricao', 'motivo_pessoal', 'estrategia', 'prioridade', 'data_limite']
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control bg-light border-0 py-2'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'motivo_pessoal': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Por que isso é importante?'}),
            'estrategia': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Passos práticos'}),
            'prioridade': forms.Select(attrs={'class': 'form-select'}),
            'data_limite': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }


class TracoForm(forms.ModelForm):
    class Meta:
        model = models.TracoPersonalidade
        fields = ['nome', 'tipo', 'descricao', 'plano_acao']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control bg-light border-0 py-2', 'placeholder': 'Nome da característica'}),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'descricao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'plano_acao': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Estratégia para lidar com isso...'}),
        }

