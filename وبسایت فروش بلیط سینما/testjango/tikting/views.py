from django.contrib.auth import authenticate, get_user
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse

from tikting.forms import ShowTimeSearchForm
from tikting.models import Movie, Cinema, ShowTime, Ticket
from jalali_date import datetime2jalali, date2jalali


def home(request):
    list_movie = Movie.objects.filter()[5:10]
    count = len(list_movie)
    context = {
        'movies': list_movie,
        'movie_coumt': count,
    }
    return render(request, 'tikting/home.html',context)

def movies(request):
    list_movie = Movie.objects.all()
    count = len(list_movie)
    context = {
        'movies' : list_movie,
        'movie_coumt' : count,
    }
    return render(request, 'tikting/movies.html', context)
   #return HttpResponse('لیست فیلم ها در حال ساخت است')

def cinemas(request):
    list_cinamas = Cinema.objects.all()
    context = {
        'cinemas': list_cinamas,
    }
    return render(request, 'tikting/cinema.html', context)
def movie_details(request,movie_id):
    movie =get_object_or_404(Movie,id=movie_id)
    context = {
        'movie':movie
    }
    return render(request, 'tikting/movies_details.html', context)

def cinema_details(request,cinema_id):
    cinema = get_object_or_404(Cinema,id=cinema_id)
    context = {
        'cinema': cinema
    }
    return render(request, 'tikting/cinema_details.html', context)


def showtimes(request):
    showtime = ShowTime.objects.all()
    search_form = ShowTimeSearchForm(request.GET)
    if search_form.is_valid():
        #showtime = showtime.filter(movie__name__contains=search_form.cleaned_data['movie_name'])
        if search_form.cleaned_data['movie'] is not None:
            showtime = showtime.filter(movie=search_form.cleaned_data['movie'])
        if search_form.cleaned_data['sale_is_open']:
            showtime = showtime.filter(status=ShowTime.SALE_OPEN)
        if search_form.cleaned_data['cinema'] is not None:
            showtime = showtime.filter(cinema=search_form.cleaned_data['cinema'])
        # showtime.start_time | date: "l"

        min_price, max_price = search_form.get_price_boundries()
        if min_price is not None:
            showtime = showtime.filter(price__gt=min_price)
        if max_price is not None:
            showtime = showtime.filter(price__lte=max_price)
    context = {
        'showtime': showtime,
        'search_form': search_form,
    }
    return render(request, 'tikting/showtimes.html', context)
@login_required
def showtime_details(request, showtime_id):
    showtime = ShowTime.objects.get(pk=showtime_id)
    context = {
        'showtime': showtime
    }
    if request.method == 'POST':
        try:
            seat_count = int(request.POST['seat_count'])
            assert showtime.status == showtime.SALE_OPEN, 'فروش بلیت برای این سانس ممکن نیست.'
            assert showtime.feer_seats >= seat_count, 'این سانس به اندازه کافی صندلی خالی ندارد.'
            price = showtime.price * seat_count
            assert request.user.profile.spend(price), 'اعتبار شما برای خرید بلیت کافی نیست.'
            showtime.reserve_seats(seat_count)
            ticket = Ticket.objects.create(showtime=showtime, customer=request.user.profile, seat_count=seat_count)
        except Exception as e:
            context['error'] = str(e)
        else:
            return HttpResponseRedirect(reverse('tikting:ticket_details', kwargs={'ticket_id': ticket.id}))
    return render(request, 'tikting/showtime_details.html', context)

@login_required
def ticket_list(request):
    tickets = Ticket.objects.filter(customer=request.user.profile).order_by('-order_time')
    context = {
        'tickets': tickets
    }
    return render(request, 'tikting/ticket_list.html', context)


@login_required
def ticket_details(request, ticket_id):
    ticket = Ticket.objects.get(pk=ticket_id)
    context = {
        'ticket': ticket
    }
    return render(request, 'tikting/ticket_details.html', context)


