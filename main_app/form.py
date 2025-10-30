from django import forms
from main_app.models import TodolistItem


class TodolistItemForm(forms.ModelForm):
    class Meta:
        model = TodolistItem
        fields = ['task_name', 'number']