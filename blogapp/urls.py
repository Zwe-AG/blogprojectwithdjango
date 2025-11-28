from django.urls import path
from.import views

app_name = "blogapp"
urlpatterns = [
    path('', views.IndexView.as_view(), name='index'),
    path('blog-detail/<int:pk>/',views.BlogDetail.as_view(),name='blog-detail'),
    path('science-list/',views.ScienceView.as_view(),name="science-list"),
    path('music-list/',views.MusicView.as_view(),name="music-list"),
    path('dailylife-list/',views.DailyLifeView.as_view(),name="dailylife-list"),
    path('contact/',views.ContantView.as_view(),name='contact'),
]

# Create Function Design 

# path('', views.IndexView, name='index'),
# path('blog-detail/<int:pk>/',views.BlogDetail,name='blog-detail'),