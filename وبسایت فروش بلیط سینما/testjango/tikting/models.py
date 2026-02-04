from django.db import models
from django_jalali.db import models as jmodels
#from jalali_date import date2jalali,datetime2jalali

class Movie (models.Model):
    class Meta:
        verbose_name = 'فیلم'
        verbose_name_plural = "فیلم"
    name = models.CharField('عنوان',max_length=100)
    director = models.CharField('نام کارگردان',max_length=100)
    years = models.IntegerField('سال تولید')
    length = models.IntegerField('مدت زمان')
    description = models.TextField('توضیح فیلم')
    poster = models.ImageField('پوستر فیلم',upload_to='movie_posters/')

    def __str__(self):
        return self.name

class Cinema (models.Model):
    class Meta:
        verbose_name = 'سینما'
        verbose_name_plural = 'سینما'
    name = models.CharField('نام',max_length=100)
    city = models.CharField('شهر',max_length=5, default='تهران')
    capacity = models.IntegerField('گنجایش')
    phone = models.CharField('تلفن',max_length=20, null=True)
    address = models.TextField('آدرس')
    image = models.ImageField('تصویر سینما',upload_to='cinema_image/')
    def __str__(self):
        return self.name

class ShowTime (models.Model):
    class Meta:
        verbose_name = 'سانس'
        verbose_name_plural = 'سانس'
    movie = models.ForeignKey(Movie,on_delete=models.PROTECT,verbose_name='فیلم')
    cinema = models.ForeignKey(Cinema,on_delete=models.PROTECT,verbose_name='سینما')

    start_time = models.DateTimeField('زمان شروع نمایش')
    price = models.IntegerField('قیمت')
    salable_seats = models.IntegerField('صندلی های قابل فروش')
    feer_seats = models.IntegerField('صندلی های خالی')

    SALE_NOT_STARTED = 1
    SALE_OPEN = 2
    TICKETS_SOLD = 3
    SALE_CLOSED = 4
    MOVIE_PLAYED = 5
    SHOW_CANCELED = 6
    status_choices = (
        (SALE_NOT_STARTED,'فروش آغاز نشده'),
        (SALE_OPEN,'در حال فروش بلیت'),
        (TICKETS_SOLD,'بلیت تمام شد'),
        (SALE_CLOSED,'فروش بلیظ بسته شده'),
        (MOVIE_PLAYED,'فیلم پخش شد'),
        (SHOW_CANCELED,'سانس لغو شد'),
    )
    status = models.IntegerField(choices=status_choices,verbose_name='وضعیت سانس')
    def __str__(self):
        return '{} - {} - {}'.format(self.movie,self.cinema,self.start_time)
    def get_price_display(self):
        return '{} تومان'.format(self.price)

    def reserve_seats(self, seat_count):
        assert isinstance(seat_count, int) and seat_count > 0, 'Number of seats should be a positive integer'
        assert self.status == ShowTime.SALE_OPEN, 'سانس باز نیست'
        assert self.feer_seats >= seat_count, 'صندلی خالی وجود نداد'
        self.feer_seats -= seat_count
        if self.feer_seats == 0:
            self.status = ShowTime.TICKETS_SOLD
        self.save()

    #def get_jalai_data(self):
        #return datetime2jalali(self.start_time)



class Ticket(models.Model):
    class Meta:
        verbose_name = 'بلیت'
        verbose_name_plural = 'بلیت'

    showtime = models.ForeignKey('ShowTime', on_delete=models.PROTECT, verbose_name='سانس')
    customer = models.ForeignKey('accounts.Profile', on_delete=models.PROTECT,verbose_name='خریدار' )
    seat_count = models.IntegerField('تعداد صندلی')
    order_time = models.DateTimeField('زمان خرید',auto_now_add=True)

    def __str__(self):
        return "{} بلیت به نام {} برای فیلم {}".format(self.seat_count,self.customer,self.showtime)


