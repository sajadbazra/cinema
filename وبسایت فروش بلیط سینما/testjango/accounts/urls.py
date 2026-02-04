from django.urls import path

from accounts import views

app_name = 'accounts'
urlpatterns =[
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('signup/',views.signup_view,name='signup'),
    path('profile/', views.profiles ,name='profile'),
    path('profile/edit/', views.profile_edit, name='profile_edit'),
    path('payment/', views.payment_list, name='payment_list'),
    path('payment/create/', views.payment_create, name='payment_create'),
]
