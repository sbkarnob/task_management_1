from django.contrib import admin
from .models import Employee, Task

class TaskInline(admin.TabularInline):
    model = Task
    extra = 1  
    fields = ('title', 'status', 'due_date')
    readonly_fields = ('days_left',)

    def days_left(self, obj):
        return obj.days_left()
    days_left.short_description = "Days Left"

class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'employee', 'status', 'days_left')
    list_filter = ('status',)
    search_fields = ('title',)

    def days_left(self, obj):
        return obj.days_left()
    days_left.short_description = "Days Left"

class EmployeeAdmin(admin.ModelAdmin):
    inlines = [TaskInline]

admin.site.register(Employee, EmployeeAdmin)
admin.site.register(Task, TaskAdmin)
