from django.http import HttpResponse
from .models import Record

def add(request):
    text = request.GET.get('text')

    if not text:
        return HttpResponse("Use: /add?text=YourMessage")

    Record.objects.create(text=text)
    return HttpResponse(f"Added: {text}")

def show(request):
    records = Record.objects.all()
    return HttpResponse("<br>".join(r.text for r in records))
