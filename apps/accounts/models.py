from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Project user account.

    Game progression, resources, heroes, and campaign state belong to
    Campaign and its related models, not to the user account.
    """
    pass