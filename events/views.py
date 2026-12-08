from rest_framework import generics, permissions, status
from rest_framework.response import Response

from .models import Event
from .serializers import EventSerializer
from .permissions import IsOrganizerOrReadOnly


class EventListCreateView(generics.ListCreateAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer

    filterset_fields = [
        'status',
        'location',
        'category',
        'organizer',
        'start_date',
    ]

    search_fields = [
        'title',
        'description',
        'location',
    ]

    ordering_fields = [
        'title',
        'start_date',
        'capacity',
        'created_at',
    ]

    ordering = ['-created_at']

    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.IsAuthenticated()]

        return [permissions.AllowAny()]

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)


class EventDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsOrganizerOrReadOnly]

class EventCancelView(generics.GenericAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer
    permission_classes = [IsOrganizerOrReadOnly]

    def post(self, request, *args, **kwargs):
        event = self.get_object()

        if event.status == Event.Status.CANCELLED:
            return Response(
                {'detail': 'This event is already cancelled.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        event.status = Event.Status.CANCELLED
        event.save(update_fields=['status', 'updated_at'])

        return Response(
            self.get_serializer(event).data,
            status=status.HTTP_200_OK
        )
