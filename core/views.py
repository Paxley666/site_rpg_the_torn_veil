# core/views.py

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Esta é a sua nova página "Hub" ou "Página Inicial"
@login_required 
def pagina_inicial(request):
    # Ela vai renderizar o novo template 'home.html'
    return render(request, 'core/home.html')

# Esta é a página do "Sistema" que você já tinha
@login_required 
def pagina_do_sistema(request):
    # Ela renderiza o 'sistema.html'
    return render(request, 'core/sistema.html')

# 👇 ADICIONE ESTA FUNÇÃO NOVA 👇
@login_required 
def pagina_atributos(request):
    # Esta função renderiza o novo template 'atributos.html'
    return render(request, 'core/atributos.html')

# 👇 ADICIONE ESTA FUNÇÃO NOVA 👇
@login_required 
def pagina_seres(request):
    # Esta função renderiza o novo template 'seres.html'
    return render(request, 'core/seres.html')

# No final de core/views.py

# ... (as funções pagina_inicial, pagina_do_sistema, pagina_atributos, e pagina_seres já estão aqui) ...

# 👇 ADICIONE ESTA FUNÇÃO NOVA 👇
@login_required 
def pagina_xp(request):
    # Esta função renderiza o novo template 'xp.html'
    return render(request, 'core/xp.html')# No final de core/views.py

@login_required 
def pagina_xp(request):
    # Esta função renderiza o novo template 'xp.html'
    return render(request, 'core/xp.html')