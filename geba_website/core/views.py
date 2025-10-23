from django.shortcuts import render, redirect
from django.views.generic import TemplateView, ListView, DetailView
from django.urls import reverse
from .models import SiteSetting, ServiceCategory, Service, Project, Client, TeamMember, Testimonial
from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(max_length=150, widget=forms.TextInput(attrs={"class": "form-control"}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={"class": "form-control"}))
    subject = forms.CharField(max_length=200, widget=forms.TextInput(attrs={"class": "form-control"}))
    message = forms.CharField(widget=forms.Textarea(attrs={"class": "form-control", "rows": 5}))


class HomeView(TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['settings'] = SiteSetting.objects.first()
        context['featured_services'] = Service.objects.select_related('category').filter(is_featured=True)[:6]
        context['clients'] = Client.objects.all()[:12]
        context['testimonials'] = Testimonial.objects.all()[:6]
        return context


class AboutView(TemplateView):
    template_name = 'core/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['settings'] = SiteSetting.objects.first()
        context['clients'] = Client.objects.all()
        context['team'] = TeamMember.objects.all()
        return context


class ServiceListView(ListView):
    template_name = 'core/services.html'
    context_object_name = 'categories'
    model = ServiceCategory

    def get_queryset(self):
        return ServiceCategory.objects.prefetch_related('services').all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['settings'] = SiteSetting.objects.first()
        return context


class ProjectListView(ListView):
    template_name = 'core/projects.html'
    context_object_name = 'projects'
    model = Project
    queryset = Project.objects.select_related('client').all()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['settings'] = SiteSetting.objects.first()
        return context


def contact_view(request):
    settings = SiteSetting.objects.first()
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            from .models import ContactMessage
            ContactMessage.objects.create(**form.cleaned_data)
            return redirect(reverse('contact') + '?success=1')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {"form": form, "settings": settings})

# Create your views here.
