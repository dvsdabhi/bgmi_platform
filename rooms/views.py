from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils import timezone
from .models import Match, Video, TermsAndConditions, Squad
from .forms import LoginForm


def home(request):
    matches = Match.objects.order_by("match_date")
    videos = Video.objects.all().order_by("-created_at")
    return render(request, "rooms/home.html", {"matches": matches, "videos": videos})


def terms_and_conditions(request):
    terms = TermsAndConditions.objects.first()
    return render(request, "rooms/terms.html", {"terms": terms})


# def leaderboard(request, match_id):
#     match = get_object_or_404(Match, id=match_id)
#     results = Result.objects.filter(match=match).order_by("rank")
#     return render(
#         request, "rooms/leaderboard.html", {"match": match, "results": results}
#     )

def match_detail(request, pk):
    match = get_object_or_404(Match, pk=pk)
    joined_squads = Squad.objects.filter(match_id=pk).count()
    total_squads = 25
    Remaining_Squads = total_squads - joined_squads
    # squads where current user is leader OR player
    squads = Squad.objects.filter(match=match)
    return render(request, "rooms/match_detail.html", {"match": match, "squads": squads, "joined_squads": joined_squads,"total_squads":total_squads, "Remaining_Squads":Remaining_Squads})


def thank_you(request):
    return render(request, "rooms/thank_you.html")


def staff_check(user):
    return user.is_active and user.is_staff


def login_view(request):
    if request.user.is_authenticated:
        return redirect("dashboard")
    form = LoginForm(request, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.get_user()
        login(request, user)
        return redirect("dashboard")
    return render(request, "rooms/admin_login.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("login")


# @login_required
# @user_passes_test(staff_check)
# def dashboard(request):
#     match_id = request.GET.get("match")
#     status = request.GET.get("status")
#     matches = Match.objects.order_by("-match_date")
#     entries = Entry.objects.select_related("match").order_by("-created_at")
#     if match_id:
#         entries = entries.filter(match_id=match_id)
#     if status in ["PENDING", "VERIFIED", "REJECTED"]:
#         entries = entries.filter(status=status)
#     return render(
#         request,
#         "rooms/dashboard.html",
#         {
#             "matches": matches,
#             "entries": entries,
#             "selected_match": int(match_id) if match_id else None,
#             "selected_status": status or "",
#         },
#     )


# @login_required
# @user_passes_test(staff_check)
# def verify_entry(request, pk):
#     entry = get_object_or_404(Entry, pk=pk)
#     entry.status = "VERIFIED"
#     entry.save()
#     messages.success(request, "Entry verified.")
#     return redirect("dashboard")


# @login_required
# @user_passes_test(staff_check)
# def reject_entry(request, pk):
#     entry = get_object_or_404(Entry, pk=pk)
#     entry.status = "REJECTED"
#     entry.save()
#     messages.warning(request, "Entry rejected.")
#     return redirect("dashboard")


def terms_and_conditions(request):
    terms = TermsAndConditions.objects.all()  # only one
    # videos = Video.objects.all().order_by("-created_at")

    return render(request, "rooms/terms.html", {"terms": terms})
