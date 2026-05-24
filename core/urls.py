from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('solution/<slug:slug>/', views.SolutionPageView.as_view(), name='solution_page'),
    path('solution/<slug:slug>/manage/', views.SolutionManageView.as_view(), name='solution_manage'),
    path('solution/<slug:slug>/visitor/', views.SolutionVisitorView.as_view(), name='solution_visitor'),
]
