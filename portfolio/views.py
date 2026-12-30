import logging

logger = logging.getLogger(__name__)
from django.shortcuts import render, get_object_or_404
from .models import Project, JournalVideo


def home(request):

    projects = Project.objects.filter(
        is_published=True
    ).order_by(
        '-is_featured',
        'display_order',
        '-created_at'
    )

    journal_videos = JournalVideo.objects.filter(
        is_published=True
    ).order_by(
        '-is_featured',
        'display_order',
        '-created_at'
    )

    featured_video = journal_videos.filter(
        is_featured=True
    ).first()

    if featured_video is None:
        featured_video = journal_videos.first()

    archive_videos = journal_videos.exclude(
        is_featured=True
    )

    context = {
        'projects': projects,
        'journal_videos': journal_videos,
        'featured_video': featured_video,
        'archive_videos': archive_videos,
    }

    return render(
        request,
        'portfolio/home.html',
        context
    )
    
def project_detail(request, pk):
    try:
        project = get_object_or_404(
            Project,
            pk=pk,
            is_published=True
        )

        context = {
            'project': project,
        }

        return render(
            request,
            'portfolio/project_detail.html',
            context
        )

    except Exception:
        logger.exception("PROJECT DETAIL ERROR: pk=%s", pk)
        raise