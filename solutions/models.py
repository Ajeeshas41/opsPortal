from django.db import models
from django.contrib.auth.models import Permission
from users.models import User, OrgUnit

class Solution(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True) 
    app_label = models.CharField(max_length=100)
    is_page = models.BooleanField(default=False)
    icon = models.CharField(max_length=50, blank=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    
    manage_url_name = models.CharField(max_length=100, blank=True)
    visitor_url_name = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return self.name

class SolutionRole(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    permissions = models.ManyToManyField(Permission, blank=True)

    def __str__(self):
        return self.name

class SolutionAccessPolicy(models.Model):
    solution = models.ForeignKey(Solution, on_delete=models.CASCADE, related_name='access_policies')
    role = models.ForeignKey(SolutionRole, on_delete=models.CASCADE, related_name='access_policies')
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True, related_name='solution_policies')
    org_unit = models.ForeignKey(OrgUnit, on_delete=models.CASCADE, null=True, blank=True, related_name='solution_policies')

    def __str__(self):
        principal = self.user.email if self.user else (self.org_unit.name if self.org_unit else "Unknown")
        return f"{self.solution.slug} - {self.role.slug} - {principal}"
