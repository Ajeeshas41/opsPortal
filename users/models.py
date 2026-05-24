from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models
from treebeard.mp_tree import MP_Node
from .managers import CustomUserManager

class User(AbstractBaseUser, PermissionsMixin):
    email = models.EmailField('email address', unique=True)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    designation = models.CharField(max_length=150, blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)
    config = models.JSONField(default=dict, blank=True)
    
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.email

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}".strip()

class OrgUnit(MP_Node):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50) # e.g., 'Organization', 'Intermediary', 'Department', 'Team'
    manager = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='managed_teams')
    members = models.ManyToManyField(User, related_name='org_units', blank=True)

    node_order_by = ['name']

    def is_user_in_hierarchy(self, user):
        """Check if a user is in this node or any child node."""
        return self.get_descendants().filter(members=user).exists() or self.members.filter(id=user.id).exists()

    def __str__(self):
        return self.name
