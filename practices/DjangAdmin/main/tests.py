from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Enrollment, Event


class ProfileViewTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='participant', password='test-password-123')
        self.other_user = User.objects.create_user(username='another', password='test-password-123')
        self.own_event = Event.objects.create(title='Книжный клуб', date='2026-12-10')
        self.other_event = Event.objects.create(title='Городская прогулка', date='2026-12-12')
        Enrollment.objects.create(user=self.user, event=self.own_event)
        Enrollment.objects.create(user=self.other_user, event=self.other_event)

    def test_profile_requires_authentication(self):
        response = self.client.get(reverse('main:profile'))

        self.assertRedirects(response, f"{reverse('main:login')}?next={reverse('main:profile')}")

    def test_profile_only_shows_current_users_events(self):
        self.client.force_login(self.user)

        response = self.client.get(reverse('main:profile'))

        self.assertContains(response, self.own_event.title)
        self.assertNotContains(response, self.other_event.title)

    def test_profile_shows_empty_calendar_message(self):
        user_without_events = User.objects.create_user(username='newcomer', password='test-password-123')
        self.client.force_login(user_without_events)

        response = self.client.get(reverse('main:profile'))

        self.assertContains(response, 'Вы пока не записаны на мероприятия')

    def test_authentication_pages_render(self):
        signup_response = self.client.get(reverse('main:register'))
        login_response = self.client.get(reverse('main:login'))

        self.assertEqual(signup_response.status_code, 200)
        self.assertContains(signup_response, 'Создать аккаунт')
        self.assertEqual(login_response.status_code, 200)
        self.assertContains(login_response, 'Войти в кабинет')
