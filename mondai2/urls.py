from django.urls import path
from.import views

app_name = "mondai2"

urlpatterns = [
    path("",views.Mondai2View.as_view(),name="top"),
    path('contact/',views.Contant2View.as_view(),name='contact'),
]
