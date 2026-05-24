from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404
from functools import wraps
from .models import SolutionAccessPolicy

def solution_permission_required(solution_slug, prm_codename):
    """
    Decorator for views that checks whether the user or their OrgUnits 
    have a SolutionRole that contains the required permission.
    """
    def decorator(view_func):
        @wraps(view_func)
        def _wrapped_view(request, *args, **kwargs):
            if not request.user.is_authenticated:
                raise PermissionDenied("Authentication required")
                
            # Superusers always bypass policy
            if request.user.is_superuser:
                return view_func(request, *args, **kwargs)

            # Extract just the codename (e.g., 'delete_leaverequest' from 'leave.delete_leaverequest')
            perm_short = prm_codename.split('.')[-1]

            # 1. Check direct user policies
            has_permission = SolutionAccessPolicy.objects.filter(
                solution__slug=solution_slug,
                user=request.user,
                role__permissions__codename=perm_short
            ).exists()

            if has_permission:
                return view_func(request, *args, **kwargs)

            # 2. Check inherited OrgUnit policies
            org_units = request.user.org_units.all()
            for ou in org_units:
                # An access policy applied to ANY ancestor grants access downward.
                ancestors = ou.get_ancestors()
                applicable_ou_ids = list(ancestors.values_list('id', flat=True)) + [ou.id]
                
                has_team_permission = SolutionAccessPolicy.objects.filter(
                    solution__slug=solution_slug,
                    org_unit_id__in=applicable_ou_ids,
                    role__permissions__codename=perm_short
                ).exists()
                
                if has_team_permission:
                    return view_func(request, *args, **kwargs)
                
            raise PermissionDenied(f"You do not have the required access level for this solution.")
            
        return _wrapped_view
    return decorator
