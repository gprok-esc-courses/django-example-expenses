from django.shortcuts import render, redirect
from django.http import JsonResponse 
import json

from .models import Expense, Category

def expense_list(request):
    all_expenses = Expense.objects.all() 
    return render(request, 'home.html', {'expenses': all_expenses})

def api_expense_list(request):
    all_expenses = Expense.objects.all() 
    data = [
        {'category': e.category.name, 
         'name': e.name,
         'amount': e.amount} 
         for e in all_expenses
    ]
    return JsonResponse(data, content_type='application/json', safe=False)


def add_expense(request):
    if request.method == 'POST':
        category_id = request.POST.get('category_id')
        name = request.POST.get('descr')
        amount = request.POST.get('amount')
        cat = Category.objects.get(id=category_id)
        Expense.objects.create(
            category = cat,
            amount = amount,
            name = name
        )
        return redirect('/')

    all_categories = Category.objects.all()
    return render(request, 'add_expense.html', {'categories': all_categories})

