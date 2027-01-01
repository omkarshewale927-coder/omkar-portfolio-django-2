from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from .models import (Profile, SkillGroup, Education, Experience, Project,
                     Achievement, Certificate, ContactMessage)


def index(request):
    return render(request, "core/index.html", {
        "profile": Profile.objects.first(),
        "skill_groups": SkillGroup.objects.all(),
        "education": Education.objects.all(),
        "experience": Experience.objects.all(),
        "projects": Project.objects.all(),
        "achievements": Achievement.objects.all(),
        "certificates": Certificate.objects.all(),
    })


@require_POST
def contact(request):
    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip()
    text = request.POST.get("message", "").strip()
    if name and email and text:
        ContactMessage.objects.create(name=name, email=email, message=text[:3000])
        messages.success(request, "Thanks! Your message was sent.")
    else:
        messages.error(request, "Please fill all fields.")
    return redirect("/")
