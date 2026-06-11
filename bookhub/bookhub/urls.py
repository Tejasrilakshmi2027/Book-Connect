from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),
     path('', include('books.urls')),
    path('books/', include('books.urls')),
    path('accounts/', include(('accounts.urls', 'accounts'), namespace='accounts')),
    # path('accounts/', include('django.contrib.auth.urls')),
    path('chat/', include('chat.urls')),
    path('accounts/login/',auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/logout/',auth_views.LogoutView.as_view(template_name='registration/logged_out.html'),name='logout'),
    # path('accounts/register/', auth_views.RegisterView.as_view(template_name='registration/register.html'), name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('', include('accounts.urls')),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]



if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)