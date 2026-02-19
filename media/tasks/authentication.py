from django.http import HttpRequest
from django.shortcuts import redirect


def must_loged_in(url='login'):
    def decorator(func):
        def wrapper(request:HttpRequest,*args,**kwargs):
            if not request.user.is_authenticated:
                return redirect(url)
            return func(request,*args,**kwargs)
        return wrapper
    return decorator

