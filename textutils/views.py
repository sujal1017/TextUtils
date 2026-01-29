#This file is created by me 

from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    dir = {'Name' : 'Sujal', 'Place' : 'Hubli'}
    return render(request,'index.html',dir)
    # return HttpResponse('<h1>Hello</h1> '
    #                     '<h2>Click the below link to go to About page</h2>'
    # )

def about(request):
    return HttpResponse('<h1>This is about page</h1>'
                        '<h2>Click the below link to go to Home page</h2>'
    '<a href = "http://127.0.0.1:8000"> Home Page </a> ')



def analyzer(request):
    djtext = request.POST.get('text', '')

    removepunc = request.POST.get('removepunc')
    capitalize = request.POST.get('capitalize')
    newlineremover = request.POST.get('newlineremover')
    extraspaceremover = request.POST.get('extraspaceremover')

    analyzed = djtext
    purpose = []

    if removepunc == 'on':
        punctuations = '''.,?!:;'"-()[]{}/\|_@#$%^&*+=<>~`…'''
        analyzed = ''.join(char for char in analyzed if char not in punctuations)
        purpose.append("Removed Punctuation")

    if capitalize == 'on':
        analyzed = analyzed.upper()
        purpose.append("Capitalized Text")

    if newlineremover == 'on':
        analyzed = analyzed.replace('\n', '').replace('\r', '')
        purpose.append("Removed New Lines")


    if extraspaceremover == 'on':
        analyzed = ' '.join(analyzed.split())
        purpose.append("Removed Extra Spaces")

    if not purpose:
        return HttpResponse("Error: Please select at least one option")

    return render(request, 'analyze.html', {
        'purpose': ', '.join(purpose),
        'analyzedtext': analyzed
    })
