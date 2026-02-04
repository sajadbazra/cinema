from django.urls import path
from tikting import views
app_name = 'tikting'
urlpatterns = [
    path('', views.home,name='home'),
    path('movies/', views.movies,name = 'movies'),
    path('movies/details/<int:movie_id>/',views.movie_details,name='movies_details'),
    path('cinemas/', views.cinemas,name = 'cinemas'),
    path('cinemas/details/<int:cinema_id>/',views.cinema_details,name='cinemas_details'),
    path('showtimes/',views.showtimes , name='showtimes'),
    path('showtime/details/<int:showtime_id>/', views.showtime_details, name='showtime_details'),
    path('ticket/list/', views.ticket_list, name='ticket_list'),
    path('ticket/details/<int:ticket_id>/', views.ticket_details, name='ticket_details'),
]