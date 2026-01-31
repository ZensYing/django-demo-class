from django import forms
from .models import OccupationType, Profit, OccupationNameType, Occupation
from citizen.models import Person


class OccupationTypeForm(forms.ModelForm):
    class Meta:
        model = OccupationType
        fields = ['occupation_type_name']
        widgets = {
            'occupation_type_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះប្រភេទមុខរបរ'
            }),
        }
        labels = {
            'occupation_type_name': 'ឈ្មោះប្រភេទមុខរបរ',
        }


class ProfitForm(forms.ModelForm):
    class Meta:
        model = Profit
        fields = ['profit_name']
        widgets = {
            'profit_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ចន្លោះប្រាក់ចំណូល (ឧ. $100-$500)'
            }),
        }
        labels = {
            'profit_name': 'ចន្លោះប្រាក់ចំណូល',
        }


class OccupationNameTypeForm(forms.ModelForm):
    class Meta:
        model = OccupationNameType
        fields = ['occupation_name_type']
        widgets = {
            'occupation_name_type': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះប្រភេទមុខរបរ'
            }),
        }
        labels = {
            'occupation_name_type': 'ឈ្មោះប្រភេទមុខរបរ',
        }


class OccupationForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Optimize person field to prevent loading all data
        if self.instance and self.instance.pk:
            # If editing, allow the current person
            self.fields['person'].queryset = Person.objects.filter(pk=self.instance.person.pk)
        elif self.data and self.data.get('person'):
            # If submitting form, allow the selected person
            try:
                person_id = int(self.data.get('person'))
                self.fields['person'].queryset = Person.objects.filter(pk=person_id)
            except (ValueError, TypeError):
                self.fields['person'].queryset = Person.objects.none()
        else:
            # Otherwise, start empty (will be populated by Select2)
            self.fields['person'].queryset = Person.objects.none()

    class Meta:
        model = Occupation
        fields = ['person', 'occupation_type', 'occupation_name_type', 'profit', 'doc_attach']
        widgets = {
            'person': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'id': 'id_person_select2', # Add ID for Select2
            }),
            'occupation_type': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'occupation_name_type': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'profit': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'doc_attach': forms.FileInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
        }
        labels = {
            'person': 'ប្រជាពលរដ្ឋ',
            'occupation_type': 'ប្រភេទមុខរបរ',
            'occupation_name_type': 'ឈ្មោះប្រភេទមុខរបរ',
            'profit': 'ចន្លោះប្រាក់ចំណូល',
            'doc_attach': 'ឯកសារភ្ជាប់',
        }
