from django import forms
from .models import (
    Nationality, PersonType, AddressType, Province, District, Commune, Village,
    Person, Address, DocumentAttachType, DocumentAttach, FamilyType, Family,
    EduType, Education, Language, WorkType, WorkHistory, EquipmentType, Equipment,
    HomePhoto, Health, HealthDocument, PropertyType, Property, PropertyDocument, Election
)


class NationalityForm(forms.ModelForm):
    class Meta:
        model = Nationality
        fields = ['nationality_name']
        widgets = {
            'nationality_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះសញ្ជាតិ'
            }),
        }
        labels = {
            'nationality_name': 'ឈ្មោះសញ្ជាតិ',
        }


class PersonTypeForm(forms.ModelForm):
    class Meta:
        model = PersonType
        fields = ['person_type_name']
        widgets = {
            'person_type_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះប្រភេទប្រជាពលរដ្ឋ'
            }),
        }
        labels = {
            'person_type_name': 'ឈ្មោះប្រភេទប្រជាពលរដ្ឋ',
        }


class AddressTypeForm(forms.ModelForm):
    class Meta:
        model = AddressType
        fields = ['address_type_name']
        widgets = {
            'address_type_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះប្រភេទអាសយដ្ឋាន'
            }),
        }
        labels = {
            'address_type_name': 'ឈ្មោះប្រភេទអាសយដ្ឋាន',
        }


class ProvinceForm(forms.ModelForm):
    class Meta:
        model = Province
        fields = ['province_name']
        widgets = {
            'province_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះខេត្ត/រាជធានី'
            }),
        }
        labels = {
            'province_name': 'ឈ្មោះខេត្ត/រាជធានី',
        }


class DistrictForm(forms.ModelForm):
    class Meta:
        model = District
        fields = ['province', 'district_name']
        widgets = {
            'province': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'district_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះស្រុក/ខណ្ឌ'
            }),
        }
        labels = {
            'province': 'ខេត្ត/រាជធានី',
            'district_name': 'ឈ្មោះស្រុក/ខណ្ឌ',
        }


class CommuneForm(forms.ModelForm):
    class Meta:
        model = Commune
        fields = ['district', 'commune_name']
        widgets = {
            'district': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'commune_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះឃុំ/សង្កាត់'
            }),
        }
        labels = {
            'district': 'ស្រុក/ខណ្ឌ',
            'commune_name': 'ឈ្មោះឃុំ/សង្កាត់',
        }


class VillageForm(forms.ModelForm):
    class Meta:
        model = Village
        fields = ['commune', 'village_name']
        widgets = {
            'commune': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'village_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះភូមិ'
            }),
        }
        labels = {
            'commune': 'ឃុំ/សង្កាត់',
            'village_name': 'ឈ្មោះភូមិ',
        }


class DocumentAttachTypeForm(forms.ModelForm):
    class Meta:
        model = DocumentAttachType
        fields = ['document_attach_type_name']
        widgets = {
            'document_attach_type_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះប្រភេទឯកសារ'
            }),
        }
        labels = {
            'document_attach_type_name': 'ឈ្មោះប្រភេទឯកសារ',
        }


class FamilyTypeForm(forms.ModelForm):
    class Meta:
        model = FamilyType
        fields = ['name']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះប្រភេទសមាជិកគ្រួសារ (ម្តាយ, ពុក, កូន...)'
            }),
        }
        labels = {
            'name': 'ឈ្មោះប្រភេទ',
        }


class EduTypeForm(forms.ModelForm):
    class Meta:
        model = EduType
        fields = ['edu_name']
        widgets = {
            'edu_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះប្រភេទការអប់រំ'
            }),
        }
        labels = {
            'edu_name': 'ឈ្មោះប្រភេទការអប់រំ',
        }


class WorkTypeForm(forms.ModelForm):
    class Meta:
        model = WorkType
        fields = ['work_type_name']
        widgets = {
            'work_type_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះប្រភេទការងារ'
            }),
        }
        labels = {
            'work_type_name': 'ឈ្មោះប្រភេទការងារ',
        }


class EquipmentTypeForm(forms.ModelForm):
    class Meta:
        model = EquipmentType
        fields = ['equipment_type_name']
        widgets = {
            'equipment_type_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះប្រភេទសម្ភារ'
            }),
        }
        labels = {
            'equipment_type_name': 'ឈ្មោះប្រភេទសម្ភារ',
        }


class PropertyTypeForm(forms.ModelForm):
    class Meta:
        model = PropertyType
        fields = ['property_name']
        widgets = {
            'property_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះប្រភេទអចលនទ្រព្យ'
            }),
        }
        labels = {
            'property_name': 'ឈ្មោះប្រភេទអចលនទ្រព្យ',
        }


class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = [
            'person_type', 'name_kh', 'name_en', 'sex', 'dob', 
            'nationality', 'phone1', 'phone2', 'id_card_kh', 
            'passport', 'map_location', 'photo'
        ]
        widgets = {
            'person_type': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'name_kh': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះជាភាសាខ្មែរ'
            }),
            'name_en': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'Name in English'
            }),
            'sex': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'dob': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'type': 'date'
            }),
            'nationality': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'phone1': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ទូរស័ព្ទ១'
            }),
            'phone2': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ទូរស័ព្ទ២'
            }),
            'id_card_kh': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'លេខអត្តសញ្ញាណប័ណ្ណ'
            }),
            'passport': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'លេខលិខិតឆ្លងដែន'
            }),
            'map_location': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'rows': 3,
                'placeholder': 'តំណភ្ជាប់ Google Maps'
            }),
            'photo': forms.FileInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
        }
        labels = {
            'person_type': 'ប្រភេទប្រជាពលរដ្ឋ',
            'name_kh': 'ឈ្មោះខ្មែរ',
            'name_en': 'ឈ្មោះអង់គ្លេស',
            'sex': 'ភេទ',
            'dob': 'ថ្ងៃខែឆ្នាំកំណើត',
            'nationality': 'សញ្ជាតិ',
            'phone1': 'ទូរស័ព្ទ១',
            'phone2': 'ទូរស័ព្ទ២',
            'id_card_kh': 'អត្តសញ្ញាណប័ណ្ណ',
            'passport': 'លិខិតឆ្លងដែន',
            'map_location': 'ទីតាំងផែនទី',
            'photo': 'រូបថត',
        }


class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        fields = [
            'address_type', 'home_number', 'street_number',
            'province', 'district', 'commune', 'village'
        ]
        widgets = {
            'address_type': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'home_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'លេខផ្ទះ'
            }),
            'street_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'លេខផ្លូវ'
            }),
            'province': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'id': 'id_province'
            }),
            'district': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'id': 'id_district'
            }),
            'commune': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'id': 'id_commune'
            }),
            'village': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'id': 'id_village'
            }),
        }
        labels = {
            'address_type': 'ប្រភេទអាសយដ្ឋាន',
            'home_number': 'លេខផ្ទះ',
            'street_number': 'លេខផ្លូវ',
            'province': 'ខេត្ត/រាជធានី',
            'district': 'ស្រុក/ខណ្ឌ',
            'commune': 'ឃុំ/សង្កាត់',
            'village': 'ភូមិ',
        }


class FamilyForm(forms.ModelForm):
    class Meta:
        model = Family
        fields = [
            'family_type', 'name_kh', 'name_en', 'sex', 'dob',
            'id_card_kh', 'pob', 'occupation', 'address'
        ]
        widgets = {
            'family_type': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'name_kh': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះជាភាសាខ្មែរ'
            }),
            'name_en': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'Name in English'
            }),
            'sex': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'dob': forms.DateInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'type': 'date'
            }),
            'id_card_kh': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'លេខអត្តសញ្ញាណប័ណ្ណ'
            }),
            'pob': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ទីកន្លែងកំណើត'
            }),
            'occupation': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'មុខរបរ'
            }),
            'address': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'rows': 2,
                'placeholder': 'អាសយដ្ឋាន'
            }),
        }
        labels = {
            'family_type': 'ប្រភេទសមាជិក',
            'name_kh': 'ឈ្មោះខ្មែរ',
            'name_en': 'ឈ្មោះអង់គ្លេស',
            'sex': 'ភេទ',
            'dob': 'ថ្ងៃខែឆ្នាំកំណើត',
            'id_card_kh': 'អត្តសញ្ញាណប័ណ្ណ',
            'pob': 'ទីកន្លែងកំណើត',
            'occupation': 'មុខរបរ',
            'address': 'អាសយដ្ឋាន',
        }
