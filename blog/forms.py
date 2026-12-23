from django import forms
from django.utils import timezone
from .models import Article


class ArticleForm(forms.ModelForm):
    published_at = forms.DateTimeField(
        required=False,
        input_formats=["%Y-%m-%dT%H:%M", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"],
        widget=forms.DateTimeInput(
            attrs={"type": "datetime-local"},
            format="%Y-%m-%dT%H:%M",
        ),
    )

    class Meta:
        model = Article
        fields = ["title", "body", "category", "status", "published_at"]
        widgets = {
            "body": forms.Textarea(attrs={"rows": 10}),
        }

    def clean(self):
        cleaned_data = super().clean()
        status = cleaned_data.get("status")
        published_at = cleaned_data.get("published_at")
        if status == "published" and not published_at:
            cleaned_data["published_at"] = timezone.now()
        return cleaned_data