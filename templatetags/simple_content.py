# pylint: disable=no-member

from django import template
from django.template.loader import render_to_string

from ..models import MediaContent

register = template.Library()

@register.simple_tag
def content_media_url(slug):
    media_obj = MediaContent.objects.filter(slug=slug).first()

    if media_obj is None:
        return ''

    return media_obj.get_absolute_url()

@register.simple_tag
def embed_youtube(youtube_code):
    context = {
        'youtube_code': youtube_code,
        'youtube_title': 'YouTube Player'
    }

    return render_to_string("simple_content_embed_youtube.html", context)

@register.simple_tag
def embed_local_media(slug):
    context = {
        'slug': slug,
    }

    return render_to_string("simple_content_embed_media.html", context)
