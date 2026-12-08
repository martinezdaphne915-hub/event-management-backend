from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Event


User = get_user_model()


class EventAPITestCase(APITestCase):

    def setUp(self):
        self.organizer = User.objects.create_user(
            username='testorganizer',
            password='testpassword123'
        )

        self.client.force_authenticate(user=self.organizer)

        self.event = Event.objects.create(
            title='Python Workshop',
            description='Learn Python programming.',
            location='Douala, Cameroon',
            category='Technology',
            start_date='2027-02-10T10:00:00+01:00',
            end_date='2027-02-10T16:00:00+01:00',
            capacity=50,
            status='published',
            organizer=self.organizer
        )

    def test_list_events(self):
        response = self.client.get('/api/events/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_retrieve_event(self):
        response = self.client.get(
            f'/api/events/{self.event.id}/'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Python Workshop')

    def test_create_event(self):
        data = {
            'title': 'Django Training',
            'description': 'Learn Django REST Framework.',
            'location': 'Yaounde, Cameroon',
            'category': 'Education',
            'start_date': '2027-03-10T10:00:00+01:00',
            'end_date': '2027-03-10T16:00:00+01:00',
            'capacity': 30,
            'status': 'published'
        }

        response = self.client.post('/api/events/', data)

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Event.objects.count(), 2)

    def test_filter_events_by_category(self):
        response = self.client.get(
            '/api/events/?category=Technology'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_filter_events_by_location(self):
        response = self.client.get(
            '/api/events/?location=Douala, Cameroon'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_update_event(self):
        data = {
            'title': 'Updated Python Workshop'
        }

        response = self.client.patch(
            f'/api/events/{self.event.id}/',
            data
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.event.refresh_from_db()
        self.assertEqual(self.event.title, 'Updated Python Workshop')

    def test_delete_event(self):
        response = self.client.delete(
            f'/api/events/{self.event.id}/'
        )

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Event.objects.count(), 0)
    def test_cancel_event(self):
        response = self.client.post(
            f'/api/events/{self.event.id}/cancel/'
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.event.refresh_from_db()
        self.assertEqual(self.event.status, Event.Status.CANCELLED)

    def test_cancel_event_twice(self):
        self.client.post(
            f'/api/events/{self.event.id}/cancel/'
        )

        response = self.client.post(
            f'/api/events/{self.event.id}/cancel/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )
