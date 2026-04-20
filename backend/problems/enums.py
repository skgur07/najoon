from django.db import models

class ResultChoices(models.TextChoices):
    PENDING = 'PENDING', 'Pending'
    AC = 'AC', 'Accepted'
    WA = 'WA', 'Wrong Answer'
    TLE = 'TLE', 'Time Limit Exceeded'
    RE = 'RE', 'Runtime Error'


class LanguageChoices(models.TextChoices):
    PYTHON = 'PYTHON', 'Python'
    JAVA = 'JAVA', 'Java'