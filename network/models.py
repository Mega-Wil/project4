from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    following = models.ManyToManyField("self", symmetrical=False, related_name="followers")

    def __str__(self):
        return self.username

class Post(models.Model):
    user = models.ForeignKey("User", on_delete=models.CASCADE, related_name="posts")
    content = models.TextField(blank=False, max_length=280)
    timestamp = models.DateTimeField(auto_now_add=True)
    likes = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.user.username}: {self.content[:50]}..."


    def serialize(self): 
        return {
            "id" : self.id,
            "user" : self.user.username,
            "content" : self.content,
            "timestamp" : self.timestamp.strftime("%d/%m/%Y, %H:%M:%S")

        }
    