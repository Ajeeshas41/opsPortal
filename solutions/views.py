
from django.shortcuts import render
from django.http import HttpResponse
from .models import Solution, SolutionAccessPolicy, SolutionRole

def solution_list(request):
    solutions = Solution.objects.all()
    return render(request, 'solutions/solution_list.html', {'solutions': solutions})

def solution_detail(request, pk):
    solution = Solution.objects.get(pk=pk)
    return render(request, 'solutions/solution_detail.html', {'solution': solution})
