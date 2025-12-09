from django import forms
from .models import Aulas


class AulaForm(forms.ModelForm):
    class Meta:
        model = Aulas
        fields = ['nome', 'descricao', 'aula', 'video_url', 'material']
        widgets = {
            'descricao': forms.Textarea(attrs={'rows': 4}),
        }
from django import forms
from .models import Aulas


class AulaForm(forms.ModelForm):
    class Meta:
        model = Aulas
        fields = ['nome', 'descricao', 'video_url', 'aula', 'material']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # melhorar labels/placeholder se necessário
        self.fields['nome'].label = 'Título da aula'
        self.fields['descricao'].label = 'Descrição'
        self.fields['video_url'].label = 'URL do vídeo (YouTube/Vimeo...)'
        self.fields['aula'].label = 'Arquivo de vídeo (mp4)'
        self.fields['material'].label = 'Material complementar (pdf/docx/pptx)'
