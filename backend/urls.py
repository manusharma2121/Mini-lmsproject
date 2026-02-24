from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # === FRONTEND PAGES (this fixes the 404) ===
    path('', TemplateView.as_view(template_name='index.html'), name='index'),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='dashboard'),
    path('courses/', TemplateView.as_view(template_name='courses.html'), name='courses'),
    path('assignments/', TemplateView.as_view(template_name='assignments.html'), name='assignments'),
    
    # === API ROUTES ===
    path('api/accounts/', include('accounts.urls')),
    path('api/courses/', include('courses.urls')),
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
]