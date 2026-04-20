from django.db import models
from django.conf import settings
from .enums import ResultChoices, LanguageChoices


User = settings.AUTH_USER_MODEL

# Create your models here.
class Problem(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    time_limit = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class TestCase(models.Model):
    problem = models.ForeignKey(
        Problem,
        on_delete=models.CASCADE,
        related_name='testcases'
    )
    input_data = models.TextField()
    output_data = models.TextField()

    def __str__(self):
        return f"TestCase for {self.problem.title}"


class Submission(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE)

    code = models.TextField()

    language = models.CharField(
        max_length=20,
        choices=LanguageChoices.choices,
        default=LanguageChoices.PYTHON
    )

    result = models.CharField(
        max_length=10,
        choices=ResultChoices.choices,
        default=ResultChoices.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)
    execution_time = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f"{self.user} - {self.problem} - {self.result}"