from django.http.response import HttpResponse
from django.shortcuts import render, resolve_url
from django.shortcuts import redirect
from .models import Aulas, Cursos, Comentarios, NotasAulas
from usuarios.models import Usuario
from .forms import AulaForm
import json


def home(request):
    if request.session.get('usuario'):
        cursos = Cursos.objects.all()
        
        request_usuario = request.session.get('usuario')
        return render(request, 'home.html', {'cursos': cursos, 'request_usuario': request_usuario})
    else:
        return redirect('/auth/login/?status=2')

def curso(request, id):
    v_curso = Cursos.objects.get(id = id)
    aulas = Aulas.objects.filter(curso = v_curso)
    request_usuario = request.session.get('usuario')
    is_prof = _is_professor(request)
    return render(request, 'curso.html', {'aulas': aulas, 'curso': v_curso, 'request_usuario': request_usuario, 'is_professor': is_prof})

def aula(request, id):
    if request.session.get('usuario'):
        aula = Aulas.objects.get(id = id)
        usuario_id = request.session['usuario']
        comentarios = Comentarios.objects.filter(aula = aula).order_by('-data')

        request_usuario = request.session.get('usuario')
        is_prof = _is_professor(request)
        usuario_avaliou = NotasAulas.objects.filter(aula_id = id).filter(usuario_id = request_usuario)
        avaliacoes = NotasAulas.objects.filter(aula_id = id)



        return render(request, 'aula.html', {'aula': aula,
                            'usuario_id': usuario_id,
                            'comentarios': comentarios,
                            'request_usuario': request_usuario,
                            'is_professor': is_prof,
                            'usuario_avaliou': usuario_avaliou,
                            'avaliacoes': avaliacoes})
    else:
        return redirect('/auth/login/?status=2')

def comentarios(request):
    usuario_id = int(request.POST.get('usuario_id'))
    comentario = request.POST.get('comentario')
    aula_id = int(request.POST.get('aula_id'))

    comentario_instancia = Comentarios(usuario_id = usuario_id,
                                       comentario = comentario,
                                       aula_id = aula_id)
    comentario_instancia.save()

    comentarios = Comentarios.objects.filter(aula = aula_id).order_by('-data')
    somente_nomes = [i.usuario.nome for i in comentarios]
    somente_comentarios = [i.comentario for i in comentarios]
    comentarios = list(zip(somente_nomes, somente_comentarios))

    return HttpResponse(json.dumps({'status': '1', 'comentarios': comentarios }))


def processa_avaliacao(request):
    if request.session.get('usuario'):

        avaliacao = request.POST.get('avaliacao')
        aula_id = request.POST.get('aula_id')
        
        usuario_id = request.session.get('usuario')

        usuario_avaliou = NotasAulas.objects.filter(aula_id = aula_id).filter(usuario_id = usuario_id)

        if not usuario_avaliou:
            nota_aulas = NotasAulas(aula_id = aula_id,
                                    nota = avaliacao,
                                    usuario_id = usuario_id,
                                    )
            nota_aulas.save()
            return redirect(f'/aula/{aula_id}')
        else:
            return redirect('/auth/login/')

    else:
        return redirect('/auth/login/')
    
    
def sair(request):
    try:
        del request.session['usuario']
    except KeyError:
        pass
    return redirect('/auth/login/')


def _is_professor(request):
    user_id = request.session.get('usuario')
    if not user_id:
        return False
    try:
        usuario = Usuario.objects.get(id=user_id)
        return bool(usuario.is_professor)
    except Usuario.DoesNotExist:
        return False


def aula_create(request, curso_id):
    if not request.session.get('usuario'):
        return redirect('/auth/login/?status=2')

    if not _is_professor(request):
        return redirect('home')

    curso = Cursos.objects.get(id=curso_id)

    if request.method == 'POST':
        form = AulaForm(request.POST, request.FILES)
        if form.is_valid():
            aula = form.save(commit=False)
            aula.curso = curso
            aula.save()
            return redirect('curso', id=curso_id)
    else:
        form = AulaForm()

    return render(request, 'aula_form.html', {'form': form, 'curso': curso, 'is_edit': False})


def aula_edit(request, id):
    if not request.session.get('usuario'):
        return redirect('/auth/login/?status=2')

    if not _is_professor(request):
        return redirect('home')

    aula = Aulas.objects.get(id=id)

    if request.method == 'POST':
        form = AulaForm(request.POST, request.FILES, instance=aula)
        if form.is_valid():
            form.save()
            return redirect('aula', id=aula.id)
    else:
        form = AulaForm(instance=aula)

    return render(request, 'aula_form.html', {'form': form, 'curso': aula.curso, 'is_edit': True, 'aula': aula})