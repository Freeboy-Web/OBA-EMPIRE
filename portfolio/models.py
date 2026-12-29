
from django.db import models


class Project(models.Model):

    CATEGORY_CHOICES = [
        ('LIVE PRODUCTION', 'Live Production'),
        ('CREATIVE DIRECTION', 'Creative Direction'),
        ('MEDIA PRODUCTION', 'Media Production'),
        ('TECHNOLOGY', 'Technology'),
        ('SOFTWARE DEVELOPMENT', 'Software Development'),
        ('OTHER', 'Other'),
    ]

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=100,
        choices=CATEGORY_CHOICES,
        default='OTHER'
    )

    summary = models.CharField(max_length=300)

    description = models.TextField()

    thumbnail = models.ImageField(
        upload_to='projects/images/',
        blank=True,
        null=True
    )

    video = models.FileField(
        upload_to='projects/videos/',
        blank=True,
        null=True
    )

    external_url = models.URLField(
        blank=True,
        null=True
    )

    is_featured = models.BooleanField(default=False)

    is_published = models.BooleanField(default=True)

    display_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['display_order', '-created_at']
        verbose_name = 'Project'
        verbose_name_plural = 'Projects'

    def __str__(self):
        return self.title


class JournalVideo(models.Model):

    CATEGORY_CHOICES = [
        ('live', 'Live Production'),
        ('behind', 'Behind the Scenes'),
        ('creative', 'Creative Works'),
        ('events', 'Event Highlights'),
    ]

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        default='live'
    )

    description = models.TextField(blank=True)

    role = models.CharField(
        max_length=200,
        blank=True,
        help_text="Your role or contribution to this production."
    )

    year = models.PositiveIntegerField(
        blank=True,
        null=True
    )

    video = models.FileField(
        upload_to='journal/videos/'
    )

    thumbnail = models.ImageField(
        upload_to='journal/thumbnails/',
        blank=True,
        null=True
    )

    is_featured = models.BooleanField(default=False)

    is_published = models.BooleanField(default=True)

    display_order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['display_order', '-created_at']
        verbose_name = 'Journal Video'
        verbose_name_plural = 'Journal Videos'

    def __str__(self):
        return self.title
