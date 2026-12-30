from django.contrib.auth.models import User
from django.core import mail
from django.test import TestCase
from django.urls import reverse
from django.utils.encoding import force_bytes
from django.utils.http import urlsafe_base64_encode

from .tokens import generate_token


class AuthenticationFlowTests(TestCase):
    def test_register_rejects_mismatched_passwords(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'alice123',
                'firstname': 'Alice',
                'lastname': 'Smith',
                'email': 'alice@example.com',
                'pass1': 'StrongPass123!',
                'pass_word_confirm': 'DifferentPass!',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertFalse(User.objects.filter(username='alice123').exists())

    def test_register_activate_signin_signout_flow(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'alice123',
                'firstname': 'Alice',
                'lastname': 'Smith',
                'email': 'alice@example.com',
                'pass1': 'StrongPass123!',
                'pass_word_confirm': 'StrongPass123!',
            },
        )
        self.assertRedirects(response, reverse('signin'))
        user = User.objects.get(username='alice123')
        self.assertFalse(user.is_active)
        self.assertEqual(len(mail.outbox), 1)

        # Inactive user cannot sign in
        signin_res = self.client.post(
            reverse('signin'),
            {'username': 'alice123', 'pass1': 'StrongPass123!'},
        )
        self.assertEqual(signin_res.status_code, 200)
        self.assertNotIn('_auth_user_id', self.client.session)

        # Activate with token
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = generate_token.make_token(user)
        activate_res = self.client.get(reverse('activate', args=[uid, token]))
        self.assertRedirects(activate_res, reverse('signin'))
        user.refresh_from_db()
        self.assertTrue(user.is_active)

        # Sign in succeeds
        signin_res = self.client.post(
            reverse('signin'),
            {'username': 'alice123', 'pass1': 'StrongPass123!'},
            follow=True,
        )
        self.assertContains(signin_res, 'Alice')
        self.assertIn('_auth_user_id', self.client.session)

        # Sign out
        self.client.post(reverse('signout'))
        self.assertNotIn('_auth_user_id', self.client.session)
