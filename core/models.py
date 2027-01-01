from django.db import models


def split_csv(text):
    return [t.strip() for t in text.split(",") if t.strip()]


class Profile(models.Model):
    """Fakt ek row. Home, About ani Contact section yavarun yete."""
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, help_text="e.g. Python Full Stack Developer")
    tagline = models.CharField(max_length=250, help_text="Home page var dakhavleli line")
    terminal_text = models.CharField(max_length=100, blank=True, help_text="Hero badge, e.g. ~/omkar-shewale · python_fullstack.py")
    about = models.TextField(help_text="Navin paragraph sathi ek blank line sod")
    interests = models.CharField(max_length=250, blank=True, help_text="Comma lavun lihaa")
    photo = models.ImageField(upload_to="profile/", blank=True)
    resume = models.FileField(upload_to="resume/", blank=True, help_text="PDF upload kara")
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)

    def __str__(self):
        return self.name

    @property
    def initials(self):
        return "".join(w[0] for w in self.name.split()[:2]).upper()

    @property
    def interest_list(self):
        return split_csv(self.interests)


class SkillGroup(models.Model):
    tag = models.CharField(max_length=40, blank=True, help_text="Lahan label, e.g. 01 / UI")
    title = models.CharField(max_length=60, help_text="e.g. Frontend")
    skills = models.CharField(max_length=300, help_text="Comma lavun: HTML, CSS, JavaScript")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title

    @property
    def skill_list(self):
        return split_csv(self.skills)


class Education(models.Model):
    title = models.CharField(max_length=120)
    institute = models.CharField(max_length=200)
    result = models.CharField(max_length=60, help_text="e.g. 74.67% or Pursuing")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name_plural = "Education"

    def __str__(self):
        return self.title


class Experience(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    period = models.CharField(max_length=80, help_text="e.g. December 2025 – January 2026")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class Project(models.Model):
    tag = models.CharField(max_length=60, blank=True, help_text="Lahan label, e.g. Full Stack · Django")
    title = models.CharField(max_length=150)
    description = models.TextField()
    tech = models.CharField(max_length=250, help_text="Comma lavun: Python, Django")
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return split_csv(self.tech)


class Achievement(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class Certificate(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300, help_text="Issuer ani date")
    image = models.ImageField(upload_to="certificates/")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    """Contact form madhun alele messages. Admin madhe distat."""
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.name} ({self.created:%d %b %Y})"
