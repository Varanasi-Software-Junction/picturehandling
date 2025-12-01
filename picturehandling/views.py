from django.http import HttpResponse
from django.shortcuts import render


def upload_image(request):
    filename = None
    print(request)
    if request.method == "POST":
        image = request.FILES.get("image")
        print(image)
        save_path =request.POST["filename"] #"pic.jpg"
        with open(save_path, "wb+") as f:
            for chunk in image.chunks():
                f.write(chunk)

        filename = "uploads/" + image.name
    print(filename)
    return render(request, "upload.html")


def index(request):
    return HttpResponse("Hello")
