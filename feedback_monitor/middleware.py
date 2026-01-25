from django.shortcuts import redirect, resolve_url
from django.conf import settings
from django.urls import reverse

class LoginRequiredMiddleware:
    """
    Middleware that requires a user to be authenticated to view any page.
    Exempts the login page, static files, and media files.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not request.user.is_authenticated:
            # Resolve the actual login URL (handles both paths and view names)
            login_path = resolve_url(settings.LOGIN_URL)
            path = request.path_info

            # Allow login page
            if path.startswith(login_path):
                return self.get_response(request)
            
            # Allow static and media
            if path.startswith(settings.STATIC_URL) or path.startswith(settings.MEDIA_URL):
                return self.get_response(request)
            
            # Allow admin
            if path.startswith('/admin/'):
                 return self.get_response(request)

            return redirect(f"{login_path}?next={request.path}")

        return self.get_response(request)
