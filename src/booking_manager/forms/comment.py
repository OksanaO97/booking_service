from django import forms
from booking_manager.models import Comment
from django.core.exceptions import ValidationError



class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["barber", "rating", "text", "photo"]


        widgets = {
            'rating': forms.NumberInput(attrs={'min': 1, 'max': 5, 'class': 'form-control'}),
            'text': forms.Textarea(attrs={'cols': 50, 'rows': 5, 'class': 'form-control'}),
        }
        labels = {
            'barber': "Barber's Name",
            'rating': "Rating",
            'text': "Comment Text",
            'photo': 'Reference'
        }

    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if photo:
            max_size = 5 * 1024 * 1024
            if photo.size > max_size:
                raise ValidationError("Size of photo cannot be more than 5 MB")

        return photo
