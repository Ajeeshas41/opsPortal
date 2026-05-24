from django.contrib import admin
from .models import Solution, SolutionRole, SolutionAccessPolicy
# Register your models here.
admin.site.register(Solution)
admin.site.register(SolutionRole)
admin.site.register(SolutionAccessPolicy)
