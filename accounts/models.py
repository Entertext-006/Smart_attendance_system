from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):

    USER_TYPES = (
        (1, 'Admin'),
        (2, 'Teacher'),
        (3, 'Student'),
    )

    user_type = models.PositiveSmallIntegerField(
        choices=USER_TYPES,
        default=3
    )