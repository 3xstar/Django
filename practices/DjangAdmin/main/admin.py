from django.contrib import admin
from .models import Event, Enrollment

admin.site.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'date')  # поля для отображения
    list_filter = ('date',)  # фильтр по дате
    search_fields = ('title',)  # поля для поиска

admin.site.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('user', 'event')  # поля для отображения
    list_filter = ('event',)  # фильтр по событию
    search_fields = ('user__username', 'event__title')  # поля для поиска