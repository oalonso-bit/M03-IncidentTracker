from django.contrib import admin
from django.urls import path
# Importem la vista que hem creat a l'app core
from core.views import (
    cerca_incidents_vulnerable, 
    actualitzar_correu_vulnerable, 
    detall_incident_vulnerable
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('perfil/', actualitzar_correu_vulnerable, name='perfil'),
    path('cerca/', cerca_incidents_vulnerable, name='cerca_vulnerable'),
    path('incident/<int:id>/', detall_incident_vulnerable, name='detall_incident'),
]
