from django.http import HttpResponse
#method name can  be anything  
def home(request):
    return HttpResponse("hello python with django ")