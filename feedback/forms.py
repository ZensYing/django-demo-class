from django import forms
from .models import FeedbackType, Feedback, FeedbackDocAttach


class FeedbackTypeForm(forms.ModelForm):
    """Form for creating and updating Feedback Types"""
    
    class Meta:
        model = FeedbackType
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter feedback type name',
                'autocomplete': 'off'
            })
        }
        labels = {
            'name': 'Feedback Type Name'
        }


class FeedbackForm(forms.ModelForm):
    """Form for creating and updating Feedbacks"""
    
    class Meta:
        model = Feedback
        fields = ['feedback_type', 'description']
        widgets = {
            'feedback_type': forms.Select(attrs={
                'class': 'form-select',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter feedback description...',
                'rows': 5
            })
        }
        labels = {
            'feedback_type': 'Feedback Type',
            'description': 'Description'
        }


class FeedbackDocAttachForm(forms.ModelForm):
    """Form for uploading document attachments"""
    
    class Meta:
        model = FeedbackDocAttach
        fields = ['doc_attach_name', 'doc_attach']
        widgets = {
            'doc_attach_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter document name'
            }),
            'doc_attach': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': '.pdf,.doc,.docx,.xls,.xlsx,.png,.jpg,.jpeg,.gif'
            })
        }
        labels = {
            'doc_attach_name': 'Document Name',
            'doc_attach': 'Upload File'
        }


class MultipleFileInput(forms.ClearableFileInput):
    """Custom widget to allow multiple file uploads"""
    allow_multiple_selected = True


class MultipleFileField(forms.FileField):
    """Custom field for multiple file uploads"""
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("widget", MultipleFileInput())
        super().__init__(*args, **kwargs)

    def clean(self, data, initial=None):
        single_file_clean = super().clean
        if isinstance(data, (list, tuple)):
            result = [single_file_clean(d, initial) for d in data]
        else:
            result = single_file_clean(data, initial)
        return result


class FeedbackWithAttachmentsForm(forms.ModelForm):
    """Form for creating feedback with multiple attachments"""
    attachments = MultipleFileField(required=False, widget=MultipleFileInput(attrs={
        'class': 'form-control',
        'accept': '.pdf,.doc,.docx,.xls,.xlsx,.png,.jpg,.jpeg,.gif'
    }))
    
    class Meta:
        model = Feedback
        fields = ['feedback_type', 'description']
        widgets = {
            'feedback_type': forms.Select(attrs={
                'class': 'form-select',
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter feedback description...',
                'rows': 5
            })
        }
        labels = {
            'feedback_type': 'Feedback Type',
            'description': 'Description'
        }
