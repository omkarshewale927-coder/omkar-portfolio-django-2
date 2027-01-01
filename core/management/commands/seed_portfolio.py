from pathlib import Path
from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand
from core.models import (Profile, SkillGroup, Education, Experience, Project,
                         Achievement, Certificate)


class Command(BaseCommand):
    help = "Juna static portfolio cha content database madhe bharto."

    def handle(self, *args, **opts):
        seed = Path(settings.BASE_DIR) / "seed_data"
        resume_file = seed / "resume.pdf"
        github_url = "https://github.com/omkarshewale927-coder"

        if Profile.objects.exists():
            prof = Profile.objects.first()
            changed = False
            if not getattr(prof, "github", None):
                prof.github = github_url
                changed = True
            if resume_file.exists() and not getattr(prof, "resume", None):
                with open(resume_file, "rb") as fh:
                    prof.resume.save("Omkar_Shewale_Resume.pdf", File(fh), save=False)
                changed = True
            if changed:
                prof.save()
                self.stdout.write(self.style.SUCCESS("GitHub ani Resume update kela."))
            else:
                self.stdout.write("Data already ahe, skip kela.")
            return

        prof = Profile(
            name="Omkar Bhausaheb Shewale", role="Python Full Stack Developer",
            tagline="I build modern, reliable web applications using Python, Django, SQL, and Frontend Technologies.",
            about=("I am a Final Year BE Computer Engineering student who enjoys turning ideas into working web "
                   "applications. I am focused on becoming a Python Full Stack Developer and like building both the "
                   "server side with Django and the pages people actually use.\n\n"
                   "My interests are Python Full Stack Development, Web Development and AI technologies. I learn by "
                   "building projects, taking part in hackathons and workshops, and I have published a research paper "
                   "on Software Defined Radio."),
            interests="Python Full Stack, Web Development, AI Technologies",
            terminal_text="~/omkar-shewale · python_fullstack.py",
            email="Omkarshewale927@gmail.com", phone="+91 7350881844",
            linkedin="https://www.linkedin.com/in/omkar-shewale-538331340",
            github="https://github.com/omkarshewale927-coder"
)

        with open(seed / "profile.jpg", "rb") as fh:
            prof.photo.save("profile.jpg", File(fh), save=False)

        if resume_file.exists():
            with open(resume_file, "rb") as fh:
                prof.resume.save("Omkar_Shewale_Resume.pdf", File(fh), save=False)

        prof.save()

        for i, (tag, t, s) in enumerate([("01 / UI", "Frontend", "HTML, CSS, JavaScript"),
                                    ("02 / Server", "Backend", "Python, Django Framework"), ("03 / Data", "Database", "SQL")]):
            SkillGroup.objects.create(tag=tag, title=t, skills=s, order=i)
        for i, (t, inst, r) in enumerate([
            ("BE in Computer Engineering", "Dattakala Group of Institutions", "2023-2027"),
            ("XII (HSC)", "Kota Mentors Madhyamik Uccha Madhyamik Vidyalaya", "2024"),
            ("X (SSC)", "Manikbaba Vidyalay, Shelgaon, Ta-Paranda, Dist-Dharashiv", "2021")]):
            Education.objects.create(title=t, institute=inst, result=r, order=i)
        Experience.objects.create(title="InternPe Internship", period="December 2025 – January 2026",
                                  description="Web Development using HTML, CSS and JavaScript.")
        Project.objects.create(title="Farmer Support Web Application", order=0, tag="Full Stack · Django",
            description=("Developed a full-stack web application using Django, implementing MVC architecture with modules for "
                         "agricultural schemes, mentor guidance, and worker management. Utilized Django templates, URL routing, "
                         "and database integration to deliver dynamic and scalable content."),
            tech="Python, Django, SQL, HTML, CSS, JavaScript",
            github_url="https://github.com/omkarshewale927-coder/farmer-mentor-django",
            live_url="https://github.com/omkarshewale927-coder/farmer-mentor-django")
        Project.objects.create(title="LLM-Powered Smart Web Vulnerability Scanner", order=1, tag="Security · LLM",
            description="Autonomous security analysis and intelligent risk assessment for web applications, powered by a large language model.",
            tech="Python, LLM, Web Security")
        for i, (t, d) in enumerate([
            ("Hackathon", "Participated in a Hackathon."),
            ("AI for Students: Build Your Own Generative AI Model", "Completed the workshop conducted by NxtWave, July 2024."),
            ("Research Paper Published", "Published in the International Journal of Innovative Research in Technology (IJIRT), Volume 12, Issue 6, November 2025.")]):
            Achievement.objects.create(title=t, description=d, order=i)
        for i, (f, t, s) in enumerate([
            ("cert-nxtwave-workshop.png", "AI for Students: Build Your Own Generative AI Model", "NxtWave · Issued July 14, 2024"),
            ("cert-employability-training.png", "Employability Skill Training (6 Modules)", "PM Education and Business Solutions with Dattakala Group of Institutions · 28 April 2026"),
            ("cert-ijirt-publication.png", "Certificate of Publication", "Software Defined Radio: A Reconfigurable Approach to Modern Wireless Communication · IJIRT, November 2025")]):
            c = Certificate(title=t, subtitle=s, order=i)
            with open(seed / f, "rb") as fh:
                c.image.save(f, File(fh), save=True)
        self.stdout.write(self.style.SUCCESS("Portfolio data bharla."))