from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation, UserProfile
from decimal import Decimal

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculation_model_creation(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='add',
            user=self.user
        )
        self.assertEqual(calculation.input1, Decimal('5.0000000000'))
        self.assertEqual(calculation.input2, Decimal('3.0000000000'))
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.user, self.user)
        self.assertEqual(calculation.result, Decimal('8.0000000000'))

    def test_calculation_model_str(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='add',
            user=self.user
        )
        self.assertEqual(str(calculation), "5.0000000000 add 3.0000000000 = 8.0000000000")

    def test_calculation_model_add(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='add',
            user=self.user
        )
        self.assertEqual(calculation.result, Decimal('8.0000000000'))

    def test_calculation_model_subtract(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='subtract',
            user=self.user
        )
        self.assertEqual(calculation.result, Decimal('2.0000000000'))

    def test_calculation_model_multiply(self):
        calculation = Calculation.objects.create(
            input1=Decimal('5.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='multiply',
            user=self.user
        )
        self.assertEqual(calculation.result, Decimal('15.0000000000'))

    def test_calculation_model_divide(self):
        calculation = Calculation.objects.create(
            input1=Decimal('15.0000000000'),
            input2=Decimal('3.0000000000'),
            operation='divide',
            user=self.user
        )
        self.assertEqual(calculation.result, Decimal('5.0000000000'))

    def test_calculation_model_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            Calculation.objects.create(
                input1=Decimal('15.0000000000'),
                input2=Decimal('0.0000000000'),
                operation='divide',
                user=self.user
            )
        self.assertEqual(str(context.exception), "Division by zero is not allowed.")

    def test_user_profile_creation(self):
        profile = UserProfile.objects.create(user=self.user)
        self.assertEqual(profile.user, self.user)