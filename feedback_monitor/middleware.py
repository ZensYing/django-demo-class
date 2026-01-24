from django.shortcuts import redirect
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
            # Exempt paths
            path = request.path_info
            
            # Paths that don't satisfy authentication
            login_url = settings.LOGIN_URL
            if not login_url.startswith('/'):
                login_url = '/' + login_url
                
            # Allow login page
            if path.startswith(login_url):
                return self.get_response(request)
            
            # Allow static and media
            if path.startswith(settings.STATIC_URL) or path.startswith(settings.MEDIA_URL):
                return self.get_response(request)
            
            # Allow admin login if needed (optional, but good practice)
            if path.startswith('/admin/'):
                # Admin has its own login, let it handle it or redirect?
                # Usually standard login redirects to settings.LOGIN_URL
                # Let's just let the middleware catch it and redirect request to our LOGIN_URL
                pass 

            return redirect(f"{settings.LOGIN_URL}?next={request.path}")

        return self.get_response(request)
