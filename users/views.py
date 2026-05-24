from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from .forms import UserProfileForm

class UserProfileView(LoginRequiredMixin, View):
    template_name = 'users/profile.html'

    def get(self, request, *args, **kwargs):
        form = UserProfileForm(instance=request.user)
        # Fetch the user's OrgUnits and prefetch manager
        org_units = request.user.org_units.all().prefetch_related('manager')
        context = {
            'form': form,
            'org_units': org_units,
        }
        return render(request, self.template_name, context)

    def post(self, request, *args, **kwargs):
        form = UserProfileForm(request.POST, request.FILES, instance=request.user)
        org_units = request.user.org_units.all().prefetch_related('manager')
        
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated successfully!")
            return redirect('users:profile')
            
        context = {
            'form': form,
            'org_units': org_units,
        }
        return render(request, self.template_name, context)

