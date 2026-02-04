from json import JSONEncoder

from django.contrib import admin

from tikting.models import Cinema, Movie ,ShowTime,Ticket

admin.site.register(Movie)
admin.site.register(Cinema)
admin.site.register(ShowTime)
admin.site.register(Ticket)





