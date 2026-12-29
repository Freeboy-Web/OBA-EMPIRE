
from django import template
from portfolio.models import Project, JournalVideo

register = template.Library()


@register.simple_tag
def dashboard_stats():

    # Project statistics
    total_projects = Project.objects.count()
    published_projects = Project.objects.filter(
        is_published=True
    ).count()
    draft_projects = Project.objects.filter(
        is_published=False
    ).count()
    featured_projects = Project.objects.filter(
        is_featured=True,
        is_published=True
    ).count()

    # Journal Video statistics
    total_videos = JournalVideo.objects.count()
    published_videos = JournalVideo.objects.filter(
        is_published=True
    ).count()
    draft_videos = JournalVideo.objects.filter(
        is_published=False
    ).count()
    featured_videos = JournalVideo.objects.filter(
        is_featured=True,
        is_published=True
    ).count()

    return {
        'total_projects': total_projects,
        'published_projects': published_projects,
        'draft_projects': draft_projects,
        'featured_projects': featured_projects,

        'total_videos': total_videos,
        'published_videos': published_videos,
        'draft_videos': draft_videos,
        'featured_videos': featured_videos,
    }
