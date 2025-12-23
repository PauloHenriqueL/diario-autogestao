from django.contrib import admin
from . import models
# ==========================================
# INLINES (Formulários dentro de outros)
# ==========================================

class MemoriaInline(admin.StackedInline):
    """Permite adicionar Memórias dentro da tela de Época"""
    model = models.Memoria
    extra = 0 # Não mostra linhas vazias extras
    fields = ('titulo', 'descricao_evento', 'impacto_emocional', 'consequencias_aprendizado', 'resolvido')

class MetaObjetivoInline(admin.StackedInline):
    """Permite adicionar Metas dentro da Visão de Futuro"""
    model = models.MetaObjetivo
    extra = 0
    fields = ('titulo', 'prioridade', 'estrategia', 'data_limite', 'concluida')

class EpocaInline(admin.TabularInline):
    """Permite ver as épocas resumidas dentro do Paciente (opcional)"""
    model = models.Epoca
    extra = 0
    fields = ('titulo', 'ano_inicio', 'ano_fim')
    show_change_link = True # Botão para editar a época com detalhes

# ==========================================
# MODEL ADMINS (Telas principais)
# ==========================================

@admin.register(models.Paciente)
class PacienteAdmin(admin.ModelAdmin):
    list_display = ('user', 'data_inicio_jornada', 'progresso_resumo')
    search_fields = ('user__username', 'user__email')
    inlines = [EpocaInline] # Mostra as épocas desse paciente

    def progresso_resumo(self, obj):
        # Exemplo simples de como mostrar dados calculados
        epocas = obj.epocas.count()
        return f"{epocas} Épocas cadastradas"
    progresso_resumo.short_description = "Resumo"


@admin.register(models.Epoca)
class EpocaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'paciente', 'periodo', 'total_memorias')
    list_filter = ('paciente',)
    inlines = [MemoriaInline] # AQUI ESTÁ O TRUQUE: Memórias dentro da Época

    def periodo(self, obj):
        return f"{obj.ano_inicio or '?'} - {obj.ano_fim or '?'}"
    
    def total_memorias(self, obj):
        return obj.memorias.count()


@admin.register(models.VisaoFuturo)
class VisaoFuturoAdmin(admin.ModelAdmin):
    list_display = ('paciente', 'criado_em', 'ativo', 'total_metas')
    list_filter = ('paciente', 'ativo')
    inlines = [MetaObjetivoInline] # Metas dentro da Visão

    def total_metas(self, obj):
        return obj.metas.count()


# Registramos Memoria e MetaObjetivo caso precise editar isoladamente,
# mas geralmente faremos via Inlines acima.
@admin.register(models.Memoria)
class MemoriaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'epoca', 'impacto_emocional', 'resolvido')
    list_filter = ('impacto_emocional', 'resolvido')
    search_fields = ('titulo', 'descricao_evento')

@admin.register(models.MetaObjetivo)
class MetaObjetivoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'visao', 'prioridade', 'concluida')
    list_filter = ('prioridade', 'concluida')