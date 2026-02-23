from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import SecurityIncident
from django.contrib.auth.models import User

# APARTAT 6: Cerca Sanejada amb l'ORM
def cerca_incidents_vulnerable(request):
    query = request.GET.get('q', '')
    incidents = []
    sql_executat = "ORM: SecurityIncident.objects.filter(title__icontains=query)"

    if query:
        # L'ORM parametritza la query automàticament.
        # Ja no és possible injectar codi SQL.
        incidents = SecurityIncident.objects.filter(title__icontains=query)

    return render(request, 'core/cerca.html', {
        'incidents': incidents, 
        'query': query, 
        'sql_executat': sql_executat,
        'orm_mode': True # Per saber que estem usant l'ORM
    })

# APARTAT 6: Actualització de Perfil Sanejada amb l'ORM
@login_required
def actualitzar_correu_vulnerable(request):
    missatge = None
    if request.method == 'POST':
        nou_email = request.POST.get('email', '')
        
        # L'ORM separa les dades de la sentència SQL (Parameterized Query)
        user = request.user
        user.email = nou_email
        user.save()
        
        missatge = "Perfil actualitzat de forma segura amb l'ORM."
            
    return render(request, 'core/perfil.html', {
        'missatge': missatge,
        'sql_executat': "ORM: user.save()"
    })
