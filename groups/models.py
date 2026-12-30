from django.conf import settings
from django.db import models
class TravelGroup(models.Model):
    PUBLIC = "public"
    PRIVATE = "private"
    VISIBILITY = [(PUBLIC, "Public"), (PRIVATE, "Private")]
    name = models.CharField(max_length=120)
    destination = models.CharField(max_length=160)
    travel_date = models.DateField(null=True, blank=True)
    category = models.CharField(max_length=60, default="Trekking")
    description = models.TextField()
    visibility = models.CharField(max_length=10, choices=VISIBILITY, default=PUBLIC)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="owned_groups")
    created_at = models.DateTimeField(auto_now_add=True)
    members = models.ManyToManyField(settings.AUTH_USER_MODEL, through="Membership", related_name="travel_groups")
    def __str__(self): return self.name

class Membership(models.Model):
    PENDING, APPROVED, REJECTED, BLOCKED = "pending", "approved", "rejected", "blocked"
    STATUS = [(PENDING,"Pending"),(APPROVED,"Approved"),(REJECTED,"Rejected"),(BLOCKED,"Blocked")]
    group = models.ForeignKey(TravelGroup, on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=STATUS, default=PENDING)
    joined_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["group","user"], name="unique_group_member")]

class ChatMessage(models.Model):
    group = models.ForeignKey(TravelGroup, on_delete=models.CASCADE, related_name="messages")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    message = models.TextField(max_length=2000)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta: ordering = ["created_at"]
