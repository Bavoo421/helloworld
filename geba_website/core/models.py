from django.db import models
from django.utils.text import slugify


class SiteSetting(models.Model):
    site_name = models.CharField(max_length=150, default="Geba Fabricators, Innovators & Engineering Ltd")
    tagline = models.CharField(max_length=200, default="Fabricators • Innovators • Engineers")
    hero_slogan = models.CharField(max_length=200, default="Quality Works Assured, Your Satisfaction is Guaranteed.")
    phone = models.CharField(max_length=50, default="+254 721 515 455")
    email = models.EmailField(default="gebafablimited@gmail.com")
    address = models.CharField(max_length=255, default="MAPA House, Kiambu Town, Nairobi, Kenya")
    logo = models.ImageField(upload_to="logos/", blank=True, null=True)
    favicon = models.ImageField(upload_to="favicons/", blank=True, null=True)
    about_overview = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    capability_statement = models.TextField(blank=True)

    class Meta:
        verbose_name = "Site Setting"
        verbose_name_plural = "Site Settings"

    def __str__(self) -> str:
        return self.site_name


class Client(models.Model):
    name = models.CharField(max_length=150)
    logo = models.ImageField(upload_to="clients/", blank=True, null=True)
    website = models.URLField(blank=True)

    def __str__(self) -> str:
        return self.name


class TeamMember(models.Model):
    name = models.CharField(max_length=150)
    role = models.CharField(max_length=150)
    photo = models.ImageField(upload_to="team/", blank=True, null=True)
    bio = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    linkedin = models.URLField(blank=True)

    def __str__(self) -> str:
        return f"{self.name} - {self.role}"


class ServiceCategory(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Service Categories"

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.title


class Service(models.Model):
    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE, related_name="services")
    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    image = models.ImageField(upload_to="services/", blank=True, null=True)
    short_description = models.TextField()
    brochure = models.FileField(upload_to="brochures/", blank=True, null=True)
    is_featured = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.title


class Project(models.Model):
    STATUS_CHOICES = (
        ("ongoing", "Ongoing"),
        ("completed", "Completed"),
    )

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=210, unique=True, blank=True)
    summary = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="completed")
    tags = models.CharField(max_length=200, blank=True, help_text="Comma-separated tags")
    client = models.ForeignKey(Client, on_delete=models.SET_NULL, blank=True, null=True, related_name="projects")
    date = models.DateField(blank=True, null=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        return self.title


class Testimonial(models.Model):
    name = models.CharField(max_length=150)
    company = models.CharField(max_length=150, blank=True)
    message = models.TextField()
    photo = models.ImageField(upload_to="testimonials/", blank=True, null=True)

    def __str__(self) -> str:
        return f"{self.name} ({self.company})" if self.company else self.name


class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self) -> str:
        return f"Message from {self.name}: {self.subject}"

# Create your models here.
