from django.db import models


def split_csv(text):
    return [t.strip() for t in text.split(",") if t.strip()]


class Profile(models.Model):
    """Fakt ek row. Home, About ani Contact section yavarun yete."""
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    tagline = models.CharField(max_length=250)
    terminal_text = models.CharField(max_length=100, blank=True)
    about = models.TextField()
    interests = models.CharField(max_length=250, blank=True)
    photo = models.ImageField(upload_to="profile/", blank=True)
    resume = models.FileField(upload_to="resume/", blank=True)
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
    tag = models.CharField(max_length=40, blank=True)
    title = models.CharField(max_length=60)
    skills = models.CharField(max_length=300)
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
    result = models.CharField(max_length=60)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]
        verbose_name_plural = "Education"

    def __str__(self):
        return self.title


class Experience(models.Model):
    title = models.CharField(max_length=120)
    description = models.TextField()
    period = models.CharField(max_length=80)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return self.title


class Project(models.Model):
    tag = models.CharField(max_length=60, blank=True)
    title = models.CharField(max_length=150)
    description = models.TextField()
    tech = models.CharField(max_length=250)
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
    subtitle = models.CharField(max_length=300)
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
