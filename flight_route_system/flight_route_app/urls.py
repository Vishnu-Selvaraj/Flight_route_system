from django.urls import path
from . import views


urlpatterns = [
    path('',views.longest_route,name='longestRoute'),
    path('addRoutes',views.add_routes,name='addRoutes'),
    path('shortRoute',views.shortest_route,name='shortRoute'),
    path('searchRoute',views.find_nth_route,name='searchRoute'),

]
