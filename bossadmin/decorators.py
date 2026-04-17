from functools import wraps

from django.conf import settings
from django.shortcuts import redirect


def boss_admin_required(view):
    @wraps(view)
    def _wrapped(request, *args, **kwargs):
        if not request.session.get(settings.BOSS_ADMIN_SESSION_KEY):
            return redirect("bossadmin:login")
        return view(request, *args, **kwargs)

    return _wrapped
