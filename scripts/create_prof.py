import os
import sys
import hashlib
from pathlib import Path

# Ensure project root is on sys.path
BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'plataforma_cursos.settings')
import django
django.setup()

from usuarios.models import Usuario

email = 'prof@exemplo.local'
nome = 'Prof Teste'
senha_raw = 'senha123'

s = hashlib.sha256(senha_raw.encode()).hexdigest()

# check if user already exists
u = Usuario.objects.filter(email=email).first()
if u:
    print('Usuário já existe: id=', u.id)
else:
    u = Usuario(nome=nome, email=email, senha=s, is_professor=True)
    u.save()
    print('Criado Usuario id=', u.id)
