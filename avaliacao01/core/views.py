from os import name
from django.shortcuts import render

def inicial(request):
    return render (request, 'inicial.html')

def correcao(request):
   nome = request.POST ['nome']
   perg1 = request.POST ['x']
   perg2 = request.POST ['x1']
   perg3 = request.POST ['x2']
   context= {
       'nome': nome,
       'perg1': perg1,
       'perg2': perg2,
       'perg3': perg3,



   }

   return render (request, 'correcao.html',context)