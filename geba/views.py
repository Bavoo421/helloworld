from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import render, redirect
from django.urls import reverse

from .forms import ContactForm

COMPANY = {
    'name': 'Geba Fabricators, Innovators & Engineering Ltd',
    'slogan': 'Quality Works Assured, Your Satisfaction is Guaranteed',
    'email': 'gebafablimited@gmail.com',
    'phone': '+254 721 515 455',
    'location': 'MAPA House, Kiambu Town, Nairobi, Kenya',
    'workshops': 'Kariobangi Light Industries, Nairobi & Eldoret Town',
}

SEO_KEYWORDS = (
    'engineering solutions in Kenya, fabrication and machinery services, '
    'industrial equipment suppliers Kenya, gym equipment fabrication, '
    'engineering innovation in Nairobi'
)


def base_context(extra=None):
    ctx = {
        'COMPANY': COMPANY,
        'SEO_KEYWORDS': SEO_KEYWORDS,
    }
    if extra:
        ctx.update(extra)
    return ctx


def home(request):
    context = base_context({
        'page_title': 'Engineering Solutions in Kenya | Geba Fabricators',
    })
    return render(request, 'geba/home.html', context)


def about(request):
    context = base_context({
        'page_title': 'About Us | Geba Fabricators',
    })
    return render(request, 'geba/about.html', context)


def services(request):
    context = base_context({
        'page_title': 'Products & Services | Geba Fabricators',
    })
    return render(request, 'geba/services.html', context)


def projects(request):
    context = base_context({
        'page_title': 'Projects & Clients | Geba Fabricators',
    })
    return render(request, 'geba/projects.html', context)


def csr(request):
    context = base_context({
        'page_title': 'Corporate Social Responsibility | Geba Fabricators',
    })
    return render(request, 'geba/csr.html', context)


def environment_safety(request):
    context = base_context({
        'page_title': 'Environment & Safety | Geba Fabricators',
    })
    return render(request, 'geba/environment_safety.html', context)


def team(request):
    context = base_context({
        'page_title': 'Our Team | Geba Fabricators',
    })
    return render(request, 'geba/team.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            cleaned = form.cleaned_data
            subject = cleaned['subject']
            body = (
                f"Name: {cleaned['name']}\n"
                f"Email: {cleaned['email']}\n"
                f"Phone: {cleaned.get('phone') or '-'}\n\n"
                f"Message:\n{cleaned['message']}\n"
            )
            to_email = COMPANY['email']
            email = EmailMessage(subject=subject, body=body, to=[to_email])
            # Use console backend in dev unless configured
            try:
                email.send(fail_silently=True)
            except Exception:
                pass
            messages.success(request, 'Thank you. Your inquiry has been received. We will contact you shortly.')
            return redirect(reverse('geba:contact'))
    else:
        form = ContactForm()

    context = base_context({
        'page_title': 'Contact Us | Geba Fabricators',
        'form': form,
        'map_embed_src': (
            'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3988.869607747074!2d36.830!3d-1.286!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0:0x0!2sKiambu%20Town!5e0!3m2!1sen!2ske!4v1700000000000'
        ),
    })
    return render(request, 'geba/contact.html', context)
