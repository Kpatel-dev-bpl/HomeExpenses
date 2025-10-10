from django.http import HttpResponse

def home_view(request):
    return HttpResponse("Welcome to the Home Page")

def app_view(request):
    return HttpResponse("Welcome to the GhrShmbhal App Page")

