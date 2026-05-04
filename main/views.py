from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def gallery(request):
    return render(request, 'gallery.html')

def message(request):
    return render(request, 'message.html')

def surprise(request):
    return render(request, 'surprise.html')

def promises(request):
    return render(request, 'promise.html')

def love(request):
    return render(request,"love.html")


    