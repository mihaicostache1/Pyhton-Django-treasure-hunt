from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class Instruction(models.Model):

    DIRECTION_CHOICES = [
        ('EAST', 'East'),
        ('WEST', 'West'),
        ('SOUTH', 'South'),
        ('NORTH', 'North'),
        ('NE', 'North-East'),
        ('NW', 'North-West'),
        ('SE', 'South-East'),
        ('SW', 'South-West'),
    ]
    direction = models.CharField(
        max_length=10,
        choices=DIRECTION_CHOICES,
        verbose_name="Direction"
    )

    distance_nm = models.IntegerField(
        validators=[MinValueValidator(1)],
        verbose_name="Distance (nautical miles)"
    )


    description = models.TextField(
        verbose_name="Description"
    )

    previous_instruction = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='next_instructions',
        verbose_name="Previous Instruction in Route"
    )

    risk_level = models.IntegerField(
        validators=[
            MinValueValidator(0),
            MaxValueValidator(100)
        ],
        verbose_name="Risk Level (0-100)"
    )

    def __str__(self):
        return f"ID {self.id}: {self.direction} for {self.distance_nm} nm"