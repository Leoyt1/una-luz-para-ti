
from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('calendario/', views.calendario, name='calendario'),

    path(
        'sorpresa/<int:dia>/',
        views.detalle_sorpresa,
        name='detalle_sorpresa'
    ),
]
