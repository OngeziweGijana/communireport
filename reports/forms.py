from django import forms

from .models import Report


class ReportForm(forms.ModelForm):
    class Meta:
        model = Report
        fields = ('category', 'location', 'description')
        widgets = {
            'category': forms.RadioSelect,
            'location': forms.TextInput(
                attrs={
                    'placeholder': 'e.g. Corner of Main Road and Loch Street, Kimberley',
                    'autocomplete': 'street-address',
                    'class': 'field-input',
                }
            ),
            'description': forms.Textarea(
                attrs={
                    'rows': 5,
                    'placeholder': 'Describe the problem clearly — what you see, how long it has been like this, and anything unsafe.',
                    'class': 'field-input',
                }
            ),
        }

    def clean_location(self):
        location = self.cleaned_data['location'].strip()
        if len(location) < 5:
            raise forms.ValidationError('Please enter a clearer location (at least 5 characters).')
        return location

    def clean_description(self):
        description = self.cleaned_data['description'].strip()
        if len(description) < 15:
            raise forms.ValidationError('Please describe the issue in at least 15 characters.')
        return description
