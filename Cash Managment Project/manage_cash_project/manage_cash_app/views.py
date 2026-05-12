from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from manage_cash_app.models import *
from manage_cash_app.forms import *
from django.contrib import messages
from django.views.decorators.cache import never_cache
from django.db.models import Sum


# Create your views here.

def register_page(request):
    if request.method == "POST":
        form_data = ResisterForm(request.POST)

        if form_data.is_valid():
            form_data.save()
            messages.success(request, "Successfull")
            return redirect('login_page')

    else:
        form_data = ResisterForm()

    context = {
        'form_data': form_data,
        'form_title': 'Register Your Account',
        'form_btn': 'Register'
    }

    return render(request, 'master/base_form.html', context)


def login_page(request):
    if request.method == "POST":
        form_data = LoginForm(request, request.POST)

        if form_data.is_valid():
            user = form_data.get_user()
            login(request, user)
            messages.success(request, 'Successful')
            return redirect('dashboard_page')

    else:
        form_data = LoginForm()

    context = {
        'form_data': form_data,
        'form_title': 'Login Form',
        'form_btn': 'Login',
    }

    return render(request, 'master/base_form.html', context)


@login_required
@never_cache
def logout_page(request):
    logout(request)
    messages.success(request, 'Logout Successfully')
    return redirect('login_page')


@login_required
@never_cache
def dashboard_page(request):
    current_user = request.user

    total_expense = ExpenseModel.objects.filter(
        user=current_user
    ).aggregate(
        total=Sum('amount')
    )['total'] or 0

    total_cash = CashModel.objects.filter(
        user=current_user
    ).aggregate(
        total=Sum('amount')
    )['total'] or 0

    current_balance = total_cash - total_expense

    context = {
        'total_cash': total_cash,
        'total_expense': total_expense,
        'current_balance': current_balance,
    }

    return render(request, 'dashboard.html', context)


@login_required
def cash_list(request):
    cash_data = CashModel.objects.filter(user=request.user)

    context = {
        'cash_data': cash_data,
    }

    return render(request, 'cash_list.html', context)


@login_required
def add_cash(request):
    current_user = request.user

    if request.method == "POST":
        form_data = CashForm(request.POST)

        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.user = current_user
            data.save()

            messages.success(request, 'Successful!!')
            return redirect('cash_list')

    else:
        form_data = CashForm()

    context = {
        'form_data': form_data,
        'form_title': 'Add Cash',
        'form_btn': 'Add',
    }

    return render(request, 'master/base_form.html', context)


@login_required
def updatecash_page(request, id):

    current_user = request.user

    try:
        cash_data = CashModel.objects.get(id=id, user=current_user)

    except CashModel.DoesNotExist:
        cash_data = None

    if request.method == "POST":
        form_data = CashForm(request.POST, instance=cash_data)

        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.user = current_user
            data.save()

            messages.success(request, 'Update Successful!!')
            return redirect('cash_list')

    else:
        form_data = CashForm(instance=cash_data)

    context = {
        'form_data': form_data,
        'form_title': "Update Cash",
        'form_btn': "Update",
    }

    return render(request, 'master/base_form.html', context)


@login_required
def delete_cash(request, id):

    CashModel.objects.get(
        id=id,
        user=request.user
    ).delete()

    messages.success(request, "Cash Delete Successfully!!")

    return redirect("cash_list")


@login_required
def expense_list(request):

    expense_data = ExpenseModel.objects.filter(
        user=request.user
    )

    context = {
        'expense_data': expense_data
    }

    return render(request, 'expense_list.html', context)


@login_required
@never_cache
def addexpense_page(request):

    current_user = request.user

    if request.method == "POST":
        form_data = ExpenseForm(request.POST)

        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.user = current_user
            data.save()

            messages.success(request, 'Add Successfully')

            return redirect('expense_list')

    else:
        form_data = ExpenseForm()

    context = {
        'form_data': form_data,
        'form_title': 'Add Expense Data',
        'form_btn': 'Add Expense',
    }

    return render(request, 'master/base_form.html', context)


@login_required
def updateexpense_page(request, id):

    current_user = request.user

    try:
        expense_data = ExpenseModel.objects.get(
            id=id,
            user=current_user
        )

    except ExpenseModel.DoesNotExist:
        expense_data = None

    if request.method == "POST":

        form_data = ExpenseForm(
            request.POST,
            instance=expense_data
        )

        if form_data.is_valid():
            data = form_data.save(commit=False)
            data.user = current_user
            data.save()

            messages.success(request, 'Update Expense Successfully')

            return redirect('expense_list')

    else:
        form_data = ExpenseForm(instance=expense_data)

    context = {
        'form_data': form_data,
        'form_title': 'Update Expense Data',
        'form_btn': 'Update'
    }

    return render(request, 'master/base_form.html', context)


@login_required
def delete_expense(request, id):

    ExpenseModel.objects.get(
        id=id,
        user=request.user
    ).delete()

    messages.success(request, 'Delete Expense Successfully')

    return redirect('expense_list')