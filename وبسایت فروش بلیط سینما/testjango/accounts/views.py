from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse, Http404, HttpResponseRedirect
from django.shortcuts import render, redirect

# Create your views here.
from django.urls import reverse

from accounts.forms import PaymentForm, MyUserForm, ProfileForm
from accounts.models import Payment
from tikting.models import Ticket


def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if request.GET.get('next'):
                return HttpResponseRedirect(request.GET.get('next'))
            return HttpResponseRedirect(reverse('tikting:showtimes'))
            #raise Http404('{} & {}'.format(username, password))
        else:
            context = {
                'username' : username,
                'error' : 'کاربری با این مشخصات یافت نشد',
            }
    else:
        context = {}
    return render(request, 'accounts/login.html', context)
        #if request.user.is_authenticated:
        #    return HttpResponse('شما قبلا وارد شده اید')
        #else:
        #    return render(request, 'accounts/login.html',{})

def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse('accounts:login'))

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        pws = request.POST.get('password1')

        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('accounts:login'))
        elif len(pws) < 8:
            form = UserCreationForm()
            context = {
                'form': form,
                'error2': 'رمز آسان هست باید بالای 8 رقم  عدد و حروف لاتین باشد'
            }
        else:
            form = UserCreationForm()
            context = {
                'form': form,
                'error': 'این نام کاربری تکراری است',
            }
    else:
        context = {}
    return render(request, 'accounts/signup.html',context)



@login_required
def profiles(request):
    profile = request.user.profile
    context = {
        'profile': profile
    }
    return render(request, 'accounts/profiles.html', context)

@login_required
def payment_list(request):
    payments = Payment.objects.filter(profile=request.user.profile).order_by('-transaction_time')
    context = {
        'payments': payments
    }
    return render(request, 'accounts/payment_list.html', context)

@login_required
def payment_create(request):
    if request.method == 'POST':
        payment_form = PaymentForm(request.POST)
        if payment_form.is_valid():
            payment = payment_form.save(commit=False)
            payment.profile = request.user.profile
            payment.save()
            request.user.profile.deposit(payment.amount)
            return HttpResponseRedirect(reverse('accounts:payment_list'))
    else:
        payment_form = PaymentForm()
    context = {
        'payment_form': payment_form
    }
    return render(request, 'accounts/payment_create.html', context)

@login_required
def profile_edit(request):
    if request.method == 'POST':
        user_form = MyUserForm(request.POST, instance=request.user)
        profile_form = ProfileForm(request.POST, files=request.FILES, instance=request.user.profile)
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return HttpResponseRedirect(reverse('accounts:profile'))
    else:
        user_form = MyUserForm(instance=request.user)
        profile_form = ProfileForm(instance=request.user.profile)
    context = {
        'user_form': user_form,
        'profile_form': profile_form
    }
    return render(request, 'accounts/profile_edit.html', context)
