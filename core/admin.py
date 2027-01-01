from django.contrib import admin
from .models import (Profile, SkillGroup, Education, Experience, Project,
                     Achievement, Certificate, ContactMessage)

admin.site.site_header = "Portfolio Admin"
admin.site.site_title = "Portfolio Admin"


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not Profile.objects.exists()   # fakt ek profile


class OrderedAdmin(admin.ModelAdmin):
    list_editable = ("order",)


@admin.register(SkillGroup)
class SkillGroupAdmin(OrderedAdmin):
    list_display = ("title", "skills", "order")

@admin.register(Education)
class EducationAdmin(OrderedAdmin):
    list_display = ("title", "institute", "result", "order")

@admin.register(Experience)
class ExperienceAdmin(OrderedAdmin):
    list_display = ("title", "period", "order")

@admin.register(Project)
class ProjectAdmin(OrderedAdmin):
    list_display = ("title", "github_url", "order")

@admin.register(Achievement)
class AchievementAdmin(OrderedAdmin):
    list_display = ("title", "order")

@admin.register(Certificate)
class CertificateAdmin(OrderedAdmin):
    list_display = ("title", "subtitle", "order")


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "created")
    readonly_fields = ("name", "email", "message", "created")
    def has_add_permission(self, request):
        return False
