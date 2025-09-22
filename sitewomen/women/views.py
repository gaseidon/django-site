
from django.http import HttpResponse, HttpResponseNotFound, Http404, HttpResponseRedirect
from django.shortcuts import render, redirect
from django.urls import reverse
from django.template.loader import render_to_string
# Create your views here.
menu = [1,2,3,4]
def index(request):
    data = {
        'title':'12321321321',
        "menu": menu
        }
    return render(request, 'women/index.html', data)
def about(request):
    return render(request, 'women/about.html', {'title':'О сайте'})
def jobs(request, job_id):
    return HttpResponse(f"<p>Your id jobs it's {job_id}<p>")
def message(request, message_id):
    return HttpResponse(f"<p>You open dialogue with employer №{message_id}")
def page_not_found(reqeust, exception):
    return HttpResponseNotFound("<h1>Page not found</h1>")