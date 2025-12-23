from django.db import models
from django.conf import settings

class Paciente(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='paciente')
    data_inicio_jornada = models.DateTimeField(auto_now_add=True)
    biografia_resumida = models.TextField(blank=True, help_text="Uma breve bio atual antes de começar.")
    
    # Controle de progresso macro (Opcional, para gamificação)
    passado_concluido = models.BooleanField(default=False)
    presente_concluido = models.BooleanField(default=False)
    futuro_concluido = models.BooleanField(default=False)

    def __str__(self):
        return f"Paciente: {self.user.username}"


class Epoca(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='epocas')
    titulo = models.CharField("Nome da Época", max_length=200, help_text="Ex: Infância, Faculdade, Primeiro Emprego")
    ordem_cronologica = models.PositiveIntegerField(default=0)
    descricao = models.TextField("Descrição Geral", blank=True)
    ano_inicio = models.IntegerField(null=True, blank=True)
    ano_fim = models.IntegerField(null=True, blank=True)

    class Meta:
        ordering = ['ordem_cronologica', 'ano_inicio']
        verbose_name = "Época do Passado"

    def __str__(self):
        return f"{self.titulo} ({self.ano_inicio}-{self.ano_fim})"


class Memoria(models.Model):
    IMPACTO_CHOICES = [
        ('negativo', 'Negativo / Trauma'),
        ('neutro', 'Neutro'),
        ('positivo', 'Positivo / Conquista'),
    ]

    epoca = models.ForeignKey(Epoca, on_delete=models.CASCADE, related_name='memorias')
    titulo = models.CharField(max_length=200)
    descricao_evento = models.TextField("O que aconteceu?")
    impacto_emocional = models.CharField(max_length=20, choices=IMPACTO_CHOICES)
    consequencias_aprendizado = models.TextField("O que aprendi/Como isso me afetou?", blank=True)
    
    resolvido = models.BooleanField(default=False, help_text="Você sente que superou esse evento?")

    def __str__(self):
        return self.titulo

class VisaoFuturo(models.Model):
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='visoes_futuro')
    criado_em = models.DateTimeField(auto_now_add=True)
    futuro_ideal = models.TextField("Futuro Ideal", help_text="Se tudo desse certo, quem você seria em 3-5 anos?")
    futuro_indesejado = models.TextField("Futuro a Evitar", help_text="Se você continuasse com seus maus hábitos atuais, onde estaria?")
    ativo = models.BooleanField(default=True)

    class Meta:
        verbose_name = "Visão de Futuro"

    def __str__(self):
        return f"Visão de {self.paciente.user.username}"


class MetaObjetivo(models.Model):
    PRIORIDADE_CHOICES = [
        (1, 'Baixa'),
        (2, 'Média'),
        (3, 'Alta'),
    ]

    visao = models.ForeignKey(VisaoFuturo, on_delete=models.CASCADE, related_name='metas')
    titulo = models.CharField(max_length=200)
    descricao = models.TextField("Descrição Detalhada")
    
    # O Porquê (Motivação)
    motivo_pessoal = models.TextField("Por que isso é importante para você?")
    
    # O Como (Estratégia)
    estrategia = models.TextField("Estratégia/Passos Práticos")
    obstaculos_previstos = models.TextField("Possíveis obstáculos e como superá-los", blank=True)
    
    prioridade = models.IntegerField(choices=PRIORIDADE_CHOICES, default=2)
    data_limite = models.DateField(null=True, blank=True)
    concluida = models.BooleanField(default=False)

    class Meta:
        ordering = ['-prioridade']
        verbose_name = "Meta"

    def __str__(self):
        return self.titulo
    


class TracoPersonalidade(models.Model):
    TIPO_CHOICES = [
        ('virtude', 'Virtude / Ponto Forte'),
        ('defeito', 'Defeito / Ponto a Melhorar'),
    ]

    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE, related_name='tracos')
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    nome = models.CharField(max_length=100, help_text="Ex: Procrastinação ou Empatia")
    descricao = models.TextField(help_text="Como isso se manifesta na sua vida hoje?")
    
    # Plano de ação (Opcional, mais focado nos defeitos)
    plano_acao = models.TextField("O que fazer a respeito?", blank=True, help_text="Se for defeito: como corrigir? Se for virtude: como usar mais?")

    def __str__(self):
        return f"{self.nome} ({self.get_tipo_display()})"

