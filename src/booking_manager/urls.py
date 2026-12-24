from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path, include
from .views import (BookingServicesListView, HomePageView, SpecialistsPageView, BookingsListPage, BookingCreateView, BookingDetailPageView, CommentCreateView,
                    StockFormView, BookingServiceFormCreateView, StockListsPageView, ClientProfilePageView, StockStatisticsPageView,
                    AboutPageView, ContactsPageView, RulesPageView, BarberDetailView,
                    DetailBookingUpdateView, CommentDeleteView, CommentListPage, BookingSuccessView, BookingReportView)


urlpatterns = [
    path('services/', BookingServicesListView.as_view(), name = 'services'),
    path('home/', HomePageView.as_view(), name = 'homepage'),
    path('specialists/', SpecialistsPageView.as_view(), name = 'specialists'),
    path('barberdatailview/<int:pk>/', BarberDetailView.as_view(), name = 'barber_detail_view'),
    path('bookings/', BookingsListPage.as_view(), name = 'bookings'),
    path('newbooking/', BookingCreateView.as_view(), name = 'new_booking'),
    path('bookings/<int:booking_id>/', BookingDetailPageView.as_view(), name='booking_detail'),
    path('commentform/', CommentCreateView.as_view(), name='comment_form'),
    path('bookingserviceform/', BookingServiceFormCreateView.as_view(), name='booking_service_form'),
    path('stockform/', StockFormView.as_view(), name='stock_form'),
    path('stockview/', StockListsPageView.as_view(), name='stock_view'),
    path('clientprofile/', ClientProfilePageView.as_view(), name='client_profile'),
    path('statistics/', StockStatisticsPageView.as_view(), name='statistics'),
    path('about/', AboutPageView.as_view(), name='about'),
    path('contacts/', ContactsPageView.as_view(), name='contacts'),
    path('rules/', RulesPageView.as_view(), name='rules'),
    path('bookingupdate/<int:pk>/', DetailBookingUpdateView.as_view(), name='booking_edit'),
    path('comment/<int:pk>/delete/', CommentDeleteView.as_view(), name='comment_delete'),
    path('comments/', CommentListPage.as_view(), name='comments'),
    path('api/', include('booking_manager.api.urls')),
    path('login/', LoginView.as_view(template_name='booking_manager/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('bookings/<int:booking_id>/success/', BookingSuccessView.as_view(), name='booking_success'),
    path('bookingreport/', BookingReportView.as_view(), name='booking_report'),

]

