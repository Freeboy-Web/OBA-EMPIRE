
from django.contrib import admin
from django.utils.html import format_html
from .models import Project, JournalVideo


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'thumbnail_preview',
        'video_status',
        'is_featured',
        'is_published',
        'display_order',
        'created_at',
    )

    list_filter = (
        'category',
        'is_featured',
        'is_published',
    )

    search_fields = (
        'title',
        'summary',
        'description',
    )

    list_editable = (
        'is_featured',
        'is_published',
        'display_order',
    )

    ordering = ('display_order', '-created_at')

    readonly_fields = (
        'thumbnail_preview',
        'created_at',
        'updated_at',
    )

    fieldsets = (
        ('Project Information', {
            'fields': (
                'title',
                'category',
                'summary',
                'description',
            )
        }),
        ('Media', {
            'fields': (
                'thumbnail',
                'thumbnail_preview',
                'video',
                'external_url',
            )
        }),
        ('Display Settings', {
            'fields': (
                'is_featured',
                'is_published',
                'display_order',
            )
        }),
        ('Timestamps', {
            'fields': (
                'created_at',
                'updated_at',
            )
        }),
    )

    @admin.display(description='Thumbnail')
    def thumbnail_preview(self, obj):
        if obj and obj.thumbnail:
            return format_html(
                '<img src="{}" width="100" height="65" '
                'style="object-fit:cover; border-radius:5px;" />',
                obj.thumbnail.url
            )
        return 'No thumbnail'

    @admin.display(description='Video')
    def video_status(self, obj):
        if obj and obj.video:
            return format_html(
                '<a href="{}" target="_blank">View video</a>',
                obj.video.url
            )
        return 'No video'


@admin.register(JournalVideo)
class JournalVideoAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'year',
        'thumbnail_preview',
        'video_link',
        'is_featured',
        'is_published',
        'display_order',
    )

    list_filter = (
        'category',
        'year',
        'is_featured',
        'is_published',
    )

    search_fields = (
        'title',
        'description',
        'role',
    )

    list_editable = (
        'is_featured',
        'is_published',
        'display_order',
    )

    ordering = ('display_order', '-created_at')

    readonly_fields = (
        'thumbnail_preview',
        'created_at',
    )

    fieldsets = (
        ('Video Information', {
            'fields': (
                'title',
                'category',
                'description',
                'role',
                'year',
            )
        }),
        ('Media Uploads', {
            'fields': (
                'video',
                'thumbnail',
                'thumbnail_preview',
            )
        }),
        ('Display Settings', {
            'fields': (
                'is_featured',
                'is_published',
                'display_order',
            )
        }),
        ('Date Added', {
            'fields': (
                'created_at',
            )
        }),
    )

    @admin.display(description='Thumbnail')
    def thumbnail_preview(self, obj):
        if obj and obj.thumbnail:
            return format_html(
                '<img src="{}" width="110" height="70" '
                'style="object-fit:cover; border-radius:5px;" />',
                obj.thumbnail.url
            )
        return 'No thumbnail'

    @admin.display(description='Video')
    def video_link(self, obj):
        if obj and obj.video:
            return format_html(
                '<a href="{}" target="_blank">Play video</a>',
                obj.video.url
            )
        return 'No video'
