from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')

class Calculation(models.Model):
    input1 = models.DecimalField(max_digits=20, decimal_places=10)
    input2 = models.DecimalField(max_digits=20, decimal_places=10)
    operation = models.CharField(max_length=10, choices=[
        ('add', 'Addition'),
        ('subtract', 'Subtraction'),
        ('multiply', 'Multiplication'),
        ('divide', 'Division'),
    ])
    result = models.DecimalField(max_digits=20, decimal_places=10, blank=True, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='calculations', null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.input1} {self.operation} {self.input2} = {self.result}"

    def save(self, *args, **kwargs):
        try:
            if self.operation == 'add':
                self.result = self.input1 + self.input2
            elif self.operation == 'subtract':
                self.result = self.input1 - self.input2
            elif self.operation == 'multiply':
                self.result = self.input1 * self.input2
            elif self.operation == 'divide':
                if self.input2 == 0:
                    raise ValueError("Division by zero is not allowed.")
                self.result = self.input1 / self.input2
        except ValueError as e:
            self.result = None  # Set result to None or a specific error value
            raise e # Re-raise the exception to be caught in the view.

        super(Calculation, self).save(*args, **kwargs)