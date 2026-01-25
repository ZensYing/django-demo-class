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
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['pob_district'].queryset = District.objects.none()
        self.fields['pob_commune'].queryset = Commune.objects.none()
        self.fields['pob_village'].queryset = Village.objects.none()

        if 'pob_province' in self.data:
            try:
                province_id = int(self.data.get('pob_province'))
                self.fields['pob_district'].queryset = District.objects.filter(province_id=province_id).order_by('district_name')
            except (ValueError, TypeError):
                pass
        elif self.instance.pk and self.instance.pob_province:
            self.fields['pob_district'].queryset = self.instance.pob_province.districts.order_by('district_name')

        if 'pob_district' in self.data:
            try:
                district_id = int(self.data.get('pob_district'))
                self.fields['pob_commune'].queryset = Commune.objects.filter(district_id=district_id).order_by('commune_name')
            except (ValueError, TypeError):
                pass
        elif self.instance.pk and self.instance.pob_district:
            self.fields['pob_commune'].queryset = self.instance.pob_district.communes.order_by('commune_name')

        if 'pob_commune' in self.data:
            try:
                commune_id = int(self.data.get('pob_commune'))
                self.fields['pob_village'].queryset = Village.objects.filter(commune_id=commune_id).order_by('village_name')
            except (ValueError, TypeError):
                pass
        elif self.instance.pk and self.instance.pob_commune:
            self.fields['pob_village'].queryset = self.instance.pob_commune.villages.order_by('village_name')

    class Meta:
        model = Person
        fields = [
            'person_type', 'name_kh', 'name_en', 'sex', 'dob', 
            'nationality', 'marital_status', 'ethnicity', 'occupation',
            'pob_province', 'pob_district', 'pob_commune', 'pob_village',
            
            # Residence & Social
            'residence_status', 'family_book_number', 'relationship_to_head',
            'is_id_poor', 'id_poor_level', 'id_poor_code',
            'has_disability', 'disability_desc',
            'is_migrant', 'migration_details',

            'phone1', 'phone2', 'id_card_kh', 
            'is_registered_voter', 'voting_office',
            'has_criminal_record', 'criminal_record_count', 'criminal_record_detail',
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
            'marital_status': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'ethnicity': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ជនជាតិ'
            }),
            'occupation': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'មុខរបរ'
            }),
            'pob_province': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'id': 'id_pob_province'
            }),
            'pob_district': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'id': 'id_pob_district'
            }),
            'pob_commune': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'id': 'id_pob_commune'
            }),
            'pob_village': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'id': 'id_pob_village'
            }),

            
            # Residence
            'residence_status': forms.Select(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
            }),
            'family_book_number': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'លេខសៀវភៅ K4/K2'
            }),
            'relationship_to_head': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ទំនាក់ទំនងជាមួយមេគ្រួសារ'
            }),

            # Social
            'is_id_poor': forms.CheckboxInput(attrs={
                'class': 'w-4 h-4 text-purple-600 border-gray-300 rounded focus:ring-purple-500',
            }),
            'id_poor_level': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'កម្រិត (1 ឬ 2)'
            }),
            'id_poor_code': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'លេខប័ណ្ណក្រីក្រ'
            }),

            # Disability
            'has_disability': forms.CheckboxInput(attrs={
                'class': 'w-4 h-4 text-yellow-600 border-gray-300 rounded focus:ring-yellow-500',
            }),
            'disability_desc': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'បរិយាយពិការភាព'
            }),

            # Migration
            'is_migrant': forms.CheckboxInput(attrs={
                'class': 'w-4 h-4 text-orange-600 border-gray-300 rounded focus:ring-orange-500',
            }),
            'migration_details': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'rows': 2,
                'placeholder': 'ព័ត៌មានចំណាកស្រុក (ទៅណា? ធ្វើអ្វី?)'
            }),

            'is_registered_voter': forms.CheckboxInput(attrs={
                'class': 'w-4 h-4 text-blue-600 border-gray-300 rounded focus:ring-blue-500',
            }),
            'voting_office': forms.TextInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'placeholder': 'ឈ្មោះការិយាល័យបោះឆ្នោត'
            }),
            'has_criminal_record': forms.CheckboxInput(attrs={
                'class': 'w-4 h-4 text-red-600 border-gray-300 rounded focus:ring-red-500',
            }),
            'criminal_record_count': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'min': '0'
            }),
            'criminal_record_detail': forms.Textarea(attrs={
                'class': 'w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent',
                'rows': 3,
                'placeholder': 'បរិយាយអំពីទោសទណ្ឌ (បើមាន)'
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
            'label': 'រូបថត',
            'marital_status': 'ស្ថានភាពគ្រួសារ',
            'ethnicity': 'ជនជាតិ',
            'occupation': 'មុខរបរ',
            'pob_province': 'ខេត្តកំណើត',
            'pob_district': 'ស្រុកកំណើត',
            'pob_commune': 'ឃុំកំណើត',
            'pob_village': 'ភូមិកំណើត',
            
            'residence_status': 'ស្ថានភាពស្នាក់នៅ',
            'family_book_number': 'លេខសៀវភៅ',
            'relationship_to_head': 'ទំនាក់ទំនង',

            'is_id_poor': 'មានប័ណ្ណក្រីក្រ',
            'id_poor_level': 'កម្រិតភាពក្រីក្រ',
            'id_poor_code': 'លេខកូដប័ណ្ណ',

            'has_disability': 'មានពិការភាព',
            'disability_desc': 'ពិការភាព',

            'is_migrant': 'ចំណាកស្រុក',
            'migration_details': 'ព័ត៌មានចំណាកស្រុក',

            'is_registered_voter': 'បានចុះឈ្មោះបោះឆ្នោត',
            'voting_office': 'ការិយាល័យបោះឆ្នោត',
            'has_criminal_record': 'ធ្លាប់មានទោស',
            'criminal_record_count': 'ចំនួនដងជាប់ទោស',
            'criminal_record_detail': 'បរិយាយអំពីទោស',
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
