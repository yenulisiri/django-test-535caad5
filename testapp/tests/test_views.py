from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json
from decimal import Decimal

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculation_url = reverse('calculation-list')
        self.user_create_url = reverse('user-create')
        self.profile_url = reverse('user-profile')
        self.client.force_authenticate(user=self.user)  # Authenticate user for profile tests.

    def test_calculation_api_view_post_success(self):
        data = {
            'input1': '5.0',
            'input2': '3.0',
            'operation': 'add'
        }
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Calculation.objects.count(), 1)
        calculation = Calculation.objects.first()
        self.assertEqual(calculation.result, Decimal('8.0000000000'))

    def test_calculation_api_view_post_failure_divide_by_zero(self):
        data = {
            'input1': '5.0',
            'input2': '0.0',
            'operation': 'divide'
        }
        response = self.client.post(self.calculation_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("Cannot divide by zero.", str(response.data))
        self.assertEqual(Calculation.objects.count(), 0)

    def test_calculation_api_view_get_authenticated(self):
        Calculation.objects.create(input1=Decimal('5.0'), input2=Decimal('3.0'), operation='add', user=self.user)
        response = self.client.get(self.calculation_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_calculation_api_view_get_unauthenticated(self):
        self.client.force_authenticate(user=None) # Unauthenticate
        Calculation.objects.create(input1=Decimal('5.0'), input2=Decimal('3.0'), operation='add', user=self.user)
        response = self.client.get(self.calculation_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)  #Or assertEqual(len(response.data), 0), depending on requirement

    def test_calculation_detail_api_view_get_success(self):
        calculation = Calculation.objects.create(input1=Decimal('5.0'), input2=Decimal('3.0'), operation='add', user=self.user)
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['input1'], str(calculation.input1))

    def test_calculation_detail_api_view_get_failure_not_found(self):
        detail_url = reverse('calculation-detail', kwargs={'pk': 999})  # Non-existent pk
        response = self.client.get(detail_url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculation_detail_api_view_put_success(self):
        calculation = Calculation.objects.create(input1=Decimal('5.0'), input2=Decimal('3.0'), operation='add', user=self.user)
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        data = {
            'input1': '10.0',
            'input2': '2.0',
            'operation': 'multiply'
        }
        response = self.client.put(detail_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Decimal(response.data['input1']), Decimal('10.0'))
        updated_calculation = Calculation.objects.get(pk=calculation.pk)
        self.assertEqual(updated_calculation.result, Decimal('20.0000000000'))

    def test_calculation_detail_api_view_delete_success(self):
        calculation = Calculation.objects.create(input1=Decimal('5.0'), input2=Decimal('3.0'), operation='add', user=self.user)
        detail_url = reverse('calculation-detail', kwargs={'pk': calculation.pk})
        response = self.client.delete(detail_url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Calculation.objects.count(), 0)

    def test_user_create_api_view_post_success(self):
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'password': 'testpass123',
            'first_name': 'New',
            'last_name': 'User'
        }
        response = self.client.post(self.user_create_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(User.objects.count(), 2)  # One existing from setUp, one created

    def test_user_create_api_view_post_failure(self):
        data = {
            'username': 'testuser',  # existing username
            'email': 'newuser@example.com',
            'password': 'testpass123',
            'first_name': 'New',
            'last_name': 'User'
        }
        response = self.client.post(self.user_create_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_user_profile_api_view_get(self):
        response = self.client.get(self.profile_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['user'], self.user.id)

    def test_user_profile_api_view_put(self):
        data = {'user': self.user.id}
        response = self.client.put(self.profile_url, data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)