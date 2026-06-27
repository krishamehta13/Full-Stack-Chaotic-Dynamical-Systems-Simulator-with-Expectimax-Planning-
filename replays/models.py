from django.db import models

class GameSession(models.Model):
    player_name = models.CharField(max_length=100, default="Guest")
    score = models.IntegerField()
    duration = models.FloatField()  # Session duration in seconds
    health = models.IntegerField()
    ai_used = models.BooleanField(default=False)
    telemetry = models.TextField()  # JSON encoded telemetry frames: [{pos_idx, speed}, ...]
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.player_name} - Score: {self.score} ({self.created_at.strftime('%Y-%m-%d %H:%M')})"
