from django.shortcuts import redirect
from usuarios.models import Usuario


def professor_required(view_func):
    def _wrapped(request, *args, **kwargs):
        user_id = request.session.get('usuario')
        if not user_id:
            return redirect('/auth/login/?status=2')
        try:
            user = Usuario.objects.get(id=user_id)
        except Usuario.DoesNotExist:
            return redirect('/auth/login/?status=2')

        if not user.is_professor:
            return redirect('/')

        return view_func(request, *args, **kwargs)

    return _wrapped
