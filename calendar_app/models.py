
from django.db import models


class Category(models.Model):
    name = models.CharField(max_length=100)
    color = models.CharField(max_length=20, default="blue")

    def __str__(self):
        return self.name


class Event(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    date = models.DateField()
    time = models.TimeField()
    place = models.CharField(max_length=100, blank=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True
    )

    def __str__(self):
        return self.title


class Reminder(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    remind_date = models.DateTimeField()
    is_sent = models.BooleanField(default=False)

    def __str__(self):
        return self.event.title


# Связь один к одному с событием
class EventDetails(models.Model):
    event = models.OneToOneField(
        Event,
        on_delete=models.CASCADE,
        related_name="details"
    )
    additional_info = models.TextField(blank=True)

    def __str__(self):
        return f"Дополнительная информация: {self.event.title}"


# Участники и связь многие ко многим
class Participant(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    events = models.ManyToManyField(
        Event,
        related_name="participants",
        blank=True
    )

    def __str__(self):
        return self.name
