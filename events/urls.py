from django.urls import path

from .views import (
    EventListCreateView,
    EventDetailView,
    EventCancelView,
)

urlpatterns = [
    path('', EventListCreateView.as_view(), name='event-list-create'),
    path('<int:pk>/', EventDetailView.as_view(), name='event-detail'),
    path(
        '<int:pk>/cancel/',
        EventCancelView.as_view(),
        name='event-cancel',
    ),
]
