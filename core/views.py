from django.views.generic import TemplateView
from django.shortcuts import get_object_or_404
from solutions.models import Solution

class DashboardView(TemplateView):
    template_name = 'core/dashboard.html'

class SolutionBaseView(TemplateView):
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['solution'] = get_object_or_404(Solution, slug=self.kwargs['slug'])
        return context

class SolutionPageView(SolutionBaseView):
    template_name = 'core/solution_page.html'

class SolutionManageView(SolutionBaseView):
    template_name = 'core/solution_manage.html'

class SolutionVisitorView(SolutionBaseView):
    template_name = 'core/solution_visitor.html'
