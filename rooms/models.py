from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError


class Match(models.Model):
    title = models.CharField(max_length=100)
    match_date = models.DateTimeField()
    entry_fee = models.DecimalField(max_digits=10, decimal_places=2)

    # Flexible prize fields (match-specific)
    first_prize = models.IntegerField(default=0)
    second_prize = models.IntegerField(default=0)
    third_prize = models.IntegerField(default=0)

    # Map & Mode
    map_type = models.CharField(
        max_length=50,
        choices=[
            ("erangel", "Erangel"),
            ("miramar", "Miramar"),
            ("sanhok", "Sanhok"),
            ("vikendi", "Vikendi"),
        ],
    )
    mode = models.CharField(
        max_length=50,
        choices=[
            ("solo", "Solo"),
            ("duo", "Duo"),
            ("squad", "Squad"),
        ],
    )

    # Payment details
    upi_id = models.CharField(max_length=100, help_text="Organizer UPI ID for payment")
    payment_qr = models.ImageField(
        upload_to="payment_qr/",
        blank=True,
        null=True,
        help_text="Upload QR Code for payment",
    )

    # Room details
    room_password = models.CharField(
        max_length=100, blank=True, null=True, help_text="BGMI Room Password"
    )

    def __str__(self):
        return self.title
    
    def total_prize_pool(self):
        return self.first_prize + self.second_prize + self.third_prize

class TeamName(models.Model):
    """Predefined Teams like Team A, Team B, etc."""
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Squad(models.Model):
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="squads")
    team = models.ForeignKey(TeamName, on_delete=models.CASCADE, null=True, blank=True)
    squad_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    # new field for leader
    leader = models.ForeignKey(
        "Player",  # assuming you have a Player model
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="leader_squads"
    )

    def total_players(self):
        return self.players.count()

    def is_full(self):
        return self.players.count() >= 4

    def __str__(self):
        return f"{self.squad_name} ({self.team.name}) - {self.match.title}"
    
    def __str__(self):
        leader_name = self.leader.name if self.leader else "No Leader"
        return f"{self.squad_name} ({self.team.name}) - {self.match.title} | Leader: {leader_name}"

class Player(models.Model):
    squad = models.ForeignKey(Squad, on_delete=models.CASCADE, related_name="players")
    name = models.CharField(max_length=100)
    game_id = models.CharField(max_length=50, unique=True)
    is_leader = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.name} ({self.squad.squad_name})"


# class Entry(models.Model):
#     STATUS_CHOICES = [
#         ("PENDING", "Pending"),
#         ("VERIFIED", "Verified"),
#         ("REJECTED", "Rejected"),
#     ]

#     match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="entries")
#     player_name = models.CharField(max_length=100)
#     bgmi_id = models.CharField(max_length=30)
#     phone = models.CharField(max_length=15, blank=True)

#     txn_id = models.CharField(
#         max_length=120, blank=True, help_text="Optional UPI reference ID"
#     )
#     payment_screenshot = models.ImageField(upload_to="payments/")
#     status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="PENDING")

#     # Squad join
#     squad_code = models.CharField(max_length=8, blank=True, null=True)
#     is_leader = models.BooleanField(default=False)

#     created_at = models.DateTimeField(auto_now_add=True)

#     def clean(self):
#         if self.squad_code:
#             existing_members = Entry.objects.filter(
#                 match=self.match, squad_code=self.squad_code
#             ).count()
#             if self.is_leader:
#                 if existing_members >= 1:
#                     raise ValidationError("This squad already has a leader.")
#             else:
#                 if existing_members >= 4:
#                     raise ValidationError("This squad is already full (max 4 players).")

#     def save(self, *args, **kwargs):
#         self.clean()
#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"{self.player_name} ({self.bgmi_id}) - {self.match.title}"


# class Result(models.Model):
#     match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name="results")
#     squad = models.ForeignKey(Squad, on_delete=models.CASCADE, related_name="results")
#     rank = models.IntegerField()
#     prize_won = models.IntegerField(default=0)

#     def save(self, *args, **kwargs):
#         # Get dynamic prize based on match
#         if self.rank == 1:
#             self.prize_won = self.match.first_prize
#         elif self.rank == 2:
#             self.prize_won = self.match.second_prize
#         elif self.rank == 3:
#             self.prize_won = self.match.third_prize
#         else:
#             self.prize_won = 0
#         super().save(*args, **kwargs)

#     def __str__(self):
#         return f"{self.squad.squad_name} - Rank {self.rank} ({self.match.title})"


class Video(models.Model):
    title = models.CharField(max_length=200)
    video_id = models.CharField(
        max_length=50, help_text="Enter only YouTube Video ID (e.g. DdaJqYegzew)"
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class TermsAndConditions(models.Model):
    title = models.CharField(max_length=200, default="Terms and Conditions")
    content = models.TextField()

    def __str__(self):
        return self.title
