from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import SecurityIncident
from django.contrib.auth.models import User

# APARTAT 6: Cerca Sanejada (Ja protegida)
def cerca_incidents_vulnerable(request):
    query = request.GET.get('q', '')
    incidents = []
    if query:
        # L'ORM parametritza l'entrada i evita SQLi
        incidents = SecurityIncident.objects.filter(title__icontains=query)
    return render(request, 'core/cerca.html', {'incidents': incidents, 'query': query})

# APARTAT 6: Perfil Sanejat (Ja protegit)
@login_required
def actualitzar_correu_vulnerable(request):
    if request.method == 'POST':
        request.user.email = request.POST.get('email', '')
        request.user.save()
    return render(request, 'core/perfil.html')

# APARTAT 8: Detall PROTEGIT contra IDOR
@login_required
def detall_incident_vulnerable(request, id):
    # SOLUCIÓ: Filtrem per ID i per l'USUARI actual.
    # Si la ID existeix però no pertany a l'usuari, get_object_or_404 donarà un error 404.
    incident = get_object_or_404(SecurityIncident, id=id, user=request.user)
    
    return render(request, 'core/detall.html', {'incident': incident})
