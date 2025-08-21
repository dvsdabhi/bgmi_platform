from django.contrib import admin
from .models import Match, Squad, Video, TermsAndConditions, Player, TeamName


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ("title", "match_date", "entry_fee", "map_type", "mode")
    search_fields = ("title", "map_type", "mode")
    list_filter = ("map_type", "mode", "match_date")


class PlayerInline(admin.TabularInline):
    model = Player
    extra = 4   # show 4 empty slots
    max_num = 4  # restrict to 4 players only


@admin.register(Squad)
class SquadAdmin(admin.ModelAdmin):
    list_display = ("squad_name", "team", "match", "get_leader", "total_players")
    inlines = [PlayerInline]

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)

        squad = form.instance
        # Get the player marked as leader
        leader = squad.players.filter(is_leader=True).first()

        if leader:
            squad.leader = leader
            squad.save()

    def get_leader(self, obj):
        leader = obj.players.filter(is_leader=True).first()
        return leader.name if leader else "No Leader"
    get_leader.short_description = "Leader"


@admin.register(TeamName)
class TeamNameAdmin(admin.ModelAdmin):
    list_display = ("name",)


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ("name", "squad")  # show squad with player


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ("title", "video_id", "created_at")


@admin.register(TermsAndConditions)
class TermsAndConditionsAdmin(admin.ModelAdmin):
    list_display = ("title",)
