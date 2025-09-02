from rest_framework import serializers
from .models import Calculation, UserProfile
from django.contrib.auth.models import User

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'input1', 'input2', 'operation', 'result', 'user', 'timestamp']
        read_only_fields = ['id', 'result', 'timestamp']

    def validate(self, data):
        """
        Check that input1 and input2 are valid numbers.
        """
        try:
            float(data['input1'])
            float(data['input2'])
        except ValueError:
            raise serializers.ValidationError("input1 and input2 must be valid numbers.")

        if data['operation'] == 'divide' and data['input2'] == 0:
            raise serializers.ValidationError("Cannot divide by zero.")

        return data

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'username', 'email', 'first_name', 'last_name')

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'