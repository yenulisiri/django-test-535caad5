from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation, UserProfile
from testapp.serializers import CalculationSerializer, UserSerializer, UserProfileSerializer
from decimal import Decimal

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_serializer_valid_data(self):
        data = {
            'input1': '5.0',
            'input2': '3.0',
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_calculation_serializer_invalid_data_non_numeric_input(self):
        data = {
            'input1': 'abc',
            'input2': '3.0',
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

    def test_calculation_serializer_invalid_data_divide_by_zero(self):
        data = {
            'input1': '5.0',
            'input2': '0.0',
            'operation': 'divide'
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('non_field_errors', serializer.errors)

    def test_calculation_serializer_create(self):
        data = {
            'input1': '5.0',
            'input2': '3.0',
            'operation': 'add'
        }
        serializer = CalculationSerializer(data=data)
        serializer.is_valid(raise_exception=True)  # Ensure valid before saving
        calculation = serializer.save(user=self.user)
        self.assertEqual(calculation.input1, Decimal('5.0'))
        self.assertEqual(calculation.input2, Decimal('3.0'))
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.result, Decimal('8.0'))
        self.assertEqual(calculation.user, self.user)

    def test_user_serializer_valid_data(self):
        data = {
            'username': 'newuser',
            'email': 'newuser@example.com',
            'first_name': 'New',
            'last_name': 'User'
        }
        serializer = UserSerializer(data=data)
        self.assertTrue(serializer.is_valid())

    def test_user_profile_serializer_valid_data(self):
        user_profile = UserProfile.objects.create(user=self.user)
        serializer = UserProfileSerializer(instance=user_profile)  # Pass instance for update
        self.assertIn('user', serializer.data)  # Or any other field you expect to be present