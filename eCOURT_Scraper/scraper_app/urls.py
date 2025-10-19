from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('search/', views.search_case, name='search_case'),
    path('causelist/', views.download_causelist, name='causelist'),
    path('api/search/', views.api_search, name='api_search'),
    path('causelist/', views.download_causelist, name='download_causelist'),

]