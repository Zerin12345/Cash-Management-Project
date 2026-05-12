from django.urls import path
from manage_cash_app.views import*

urlpatterns = [
    path('',register_page,name='register_page'),
    path('login_page/',login_page,name='login_page'),
    path('logout_page/',logout_page,name='logout_page'),
    path('dasboard_page/',dashboard_page,name='dashboard_page'),
    path('cash_list/',cash_list,name='cash_list'),
    path('add_cash/',add_cash,name='add_cash'),
    path('update_cash-page/<int:id>/',updatecash_page, name='update_cash_page'),
    path('delete_cash/<int:id>/',delete_cash, name='delete_cash'),
    path('expense_list/',expense_list, name='expense_list'),
    path('addexpense_page/',addexpense_page, name='add_expense_page'),
    path('update-expnese_page/<int:id>/',updateexpense_page, name='update_expnese_page'),
    path('delete_expense/<int:id>/',delete_expense, name='delete_expense'),
]