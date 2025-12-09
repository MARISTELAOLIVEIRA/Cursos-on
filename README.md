# Sistema Cursos Online

Projeto Django simples para gestão de cursos, aulas e comentários — interface de aprendizagem minimalista.

**Propósito**: servir como plataforma educativa para listar cursos, acessar aulas, comentar e avaliar conteúdo.

**Resumo das mudanças recentes**
- Corrigi blocos de template com sintaxe inválida (`{% block 'nome' %}` -> `{% block nome %}`).
- Adicionei rota de compatibilidade `path('home/', include('cursos.urls'))` para suportar redirects existentes.
- Substituí redirects hard-coded por redirecionamentos nomeados em alguns lugares e corrigi redirect após avaliação de aula (`/aula/<id>`).
- Melhorei o layout da homepage em `cursos/templates/home.html` usando cards Bootstrap e fallback quando não há cursos.

**Pré-requisitos (desenvolvimento)**
- Python 3.8+ instalado
- Virtualenv (recomendado)

**Como rodar localmente (Windows / PowerShell)**

1. Criar e ativar ambiente virtual (se ainda não existir):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

2. Instalar dependências (se existir `requirements.txt`) ou instalar Django manualmente:

```powershell

pip install django
pip install pillow
```

3. Aplicar migrações e criar superusuário:

```powershell
python manage.py migrate
python manage.py createsuperuser
```

4. Rodar o servidor de desenvolvimento:

```powershell
python manage.py runserver
```

5. Acessar a aplicação em `http://127.0.0.1:8000/`. A rota antiga `http://127.0.0.1:8000/home/` também está ativa para compatibilidade.

**Estrutura principal do projeto**
- `plataforma_cursos/` — configuração do projeto (urls, settings, wsgi/asgi).
- `cursos/` — app principal com models, views, templates e rotas.
- `usuarios/` — app de autenticação simples (cadastro/login).
- `templates/` — templates base e estáticos./media ficam em `media/`.

**Comportamento de autenticação**
- Atualmente o projeto usa sessão simples (`request.session['usuario']`) para controlar login.
- Muitas views checam `if request.session.get('usuario'):` e redirecionam para `/auth/login/?status=2` quando necessário.

Recomendações futuras (próximos passos)
- Migrar para `django.contrib.auth` para usar `@login_required` e usuários nativos do Django.
- Remover rotas duplicadas (escolher entre manter `''` ou `home/`) e padronizar todos os redirects usando `reverse()`/`redirect('nome_da_rota')`.
- Adicionar `requirements.txt` (ex.: `pip freeze > requirements.txt`) para facilitar setup.
- Adicionar testes unitários para views e redirecionamentos.

**Notas de troubleshooting**
- Se a homepage não carregar: verifique se os templates foram atualizados (especialmente `templates/base.html`) — a sintaxe dos blocos precisa estar sem aspas.
- Em desenvolvimento, arquivos estáticos e mídia são servidos por `runserver` (configurados em `settings.py`). Em produção, servir via servidor web apropriado.

Se quiser, eu posso:
- Gerar `requirements.txt` automático.
- Padronizar todos os redirects para `reverse()` e criar um decorator `login_required` simples.
- Registrar um small README traduzido em outra língua.

---
_Arquivo gerado automaticamente pelo assistente de desenvolvimento — atualize conforme necessário._
