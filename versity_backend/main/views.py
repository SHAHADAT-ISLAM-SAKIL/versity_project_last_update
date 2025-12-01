from django.shortcuts import render, redirect
from .forms import ContactForm
from .models import ContactSubmission
from rest_framework import viewsets, permissions
from .serializers import ContactSerializer

def index(request):
    return render(request, 'index.html')

def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'contact_success.html')
    else:
        form = ContactForm()
    return render(request, 'contact.html', {'form': form})

class ContactViewSet(viewsets.ModelViewSet):
    queryset = ContactSubmission.objects.order_by('-submitted_at')
    serializer_class = ContactSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
