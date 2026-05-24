from django import template
from solutions.models import Solution

register = template.Library()

@register.inclusion_tag('core/tags/sidebar.html', takes_context=True)
def render_sidebar(context):
    request = context.get('request')
    # Later: Filter by permissions. For now, show active.
    active_solutions = Solution.objects.filter(is_active=True).order_by('name')
    
    pages = active_solutions.filter(is_page=True)
    tools = active_solutions.exclude(visitor_url_name='')
    manages = active_solutions.exclude(manage_url_name='')

    return {
        'request': request,
        'pages': pages,
        'tools': tools,
        'manages': manages,
    }
