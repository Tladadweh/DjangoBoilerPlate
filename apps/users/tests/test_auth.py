from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from apps.users.models import User

class RegistrationTest(APITestCase):
    def test_user_can_register(self):
        url = reverse('register')
        data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'TestPassword123!',
        }

        response = self.client.post(url, data, format='json')

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(username=data['username']).exists())


class LoginTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='loginuser',
            email='login@example.com',
            password='LoginTest123!',
            is_active=True,
        )

    def test_user_can_login(self):
        url = reverse('login')
        data = {
            'username': 'loginuser',
            'password': 'LoginTest123!',
        }

        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access',response.data)
        self.assertIn('refresh', response.data)


class MeEndpointTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='meuser',
            email='me@example.com',
            password='MeTest123!',
            is_active=True,
        )

    def test_me_requires_authentication(self):
        url = reverse('me')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_user_can_access_me(self):
       login_url = reverse('login')
       login_data = {
           'username': 'meuser',
           'password': 'MeTest123!',
       }

       login_response = self.client.post(login_url, login_data, format='json')
       access_token = login_response.data['access']

       self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access_token}')

       response = self.client.get(reverse('me'))

       self.assertEqual(response.status_code, status.HTTP_200_OK)
       self.assertEqual(response.data['username'], 'meuser')

class ChangePasswordTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='passworduser',
            email='password@example.com',
            password='OldPassword123!',
            is_active=True,
        )

    def test_user_can_change_password(self):
        login_response = self.client.post(reverse('login'), {
            'username': 'passworduser',
            'password': 'OldPassword123!',
        },
            format='json'
        )

        access_token = login_response.data['access']

        self.client.credentials(
            HTTP_AUTHORIZATION=f'Bearer {access_token}'
        )

        response = self.client.post(
            reverse('change_password'),
            {
                'old_password': 'OldPassword123!',
                'new_password': 'NewPassword123!',
            },
            format='json',
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)

        self.user.refresh_from_db()
        self.assertTrue(
            self.user.check_password('NewPassword123!')
        )

