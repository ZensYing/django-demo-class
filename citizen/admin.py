from django.contrib import admin
from .models import (
    Nationality, PersonType, AddressType, Province, District, Commune, Village,
    Person, Address, DocumentAttachType, DocumentAttach, FamilyType, Family,
    EduType, Education, Language, WorkType, WorkHistory, EquipmentType, Equipment,
    HomePhoto, Health, HealthDocument, PropertyType, Property, PropertyDocument, Election
)


# =====================================================
# REFERENCE TABLES
# =====================================================

@admin.register(Nationality)
class NationalityAdmin(admin.ModelAdmin):
    list_display = ('nationality_id', 'nationality_name', 'created_at')
    search_fields = ('nationality_name',)


@admin.register(PersonType)
class PersonTypeAdmin(admin.ModelAdmin):
    list_display = ('person_type_id', 'person_type_name', 'created_at')
    search_fields = ('person_type_name',)


@admin.register(AddressType)
class AddressTypeAdmin(admin.ModelAdmin):
    list_display = ('address_type_id', 'address_type_name', 'created_at')
    search_fields = ('address_type_name',)


# =====================================================
# LOCATION TABLES
# =====================================================

@admin.register(Province)
class ProvinceAdmin(admin.ModelAdmin):
    list_display = ('province_id', 'province_name', 'created_at')
    search_fields = ('province_name',)


@admin.register(District)
class DistrictAdmin(admin.ModelAdmin):
    list_display = ('district_id', 'district_name', 'province', 'created_at')
    search_fields = ('district_name',)
    list_filter = ('province',)


@admin.register(Commune)
class CommuneAdmin(admin.ModelAdmin):
    list_display = ('commune_id', 'commune_name', 'district', 'created_at')
    search_fields = ('commune_name',)
    list_filter = ('district__province',)


@admin.register(Village)
class VillageAdmin(admin.ModelAdmin):
    list_display = ('village_id', 'village_name', 'commune', 'created_at')
    search_fields = ('village_name',)
    list_filter = ('commune__district__province',)


# =====================================================
# PERSON
# =====================================================

class AddressInline(admin.TabularInline):
    model = Address
    extra = 1


class DocumentAttachInline(admin.TabularInline):
    model = DocumentAttach
    extra = 1


class FamilyInline(admin.TabularInline):
    model = Family
    extra = 1


class EducationInline(admin.TabularInline):
    model = Education
    extra = 1


class LanguageInline(admin.TabularInline):
    model = Language
    extra = 1


class WorkHistoryInline(admin.TabularInline):
    model = WorkHistory
    extra = 1


class EquipmentInline(admin.TabularInline):
    model = Equipment
    extra = 1


class HomePhotoInline(admin.TabularInline):
    model = HomePhoto
    extra = 1


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    list_display = ('person_id', 'name_kh', 'name_en', 'sex', 'dob', 'phone1', 'created_at')
    search_fields = ('name_kh', 'name_en', 'id_card_kh', 'phone1')
    list_filter = ('sex', 'person_type', 'nationality')
    inlines = [AddressInline, DocumentAttachInline, FamilyInline, EducationInline, 
               LanguageInline, WorkHistoryInline, EquipmentInline, HomePhotoInline]


# =====================================================
# DOCUMENT ATTACHMENTS
# =====================================================

@admin.register(DocumentAttachType)
class DocumentAttachTypeAdmin(admin.ModelAdmin):
    list_display = ('document_attach_type_id', 'document_attach_type_name', 'created_at')
    search_fields = ('document_attach_type_name',)


@admin.register(DocumentAttach)
class DocumentAttachAdmin(admin.ModelAdmin):
    list_display = ('document_attach_id', 'person', 'document_attach_type', 'created_at')
    list_filter = ('document_attach_type',)


# =====================================================
# FAMILY
# =====================================================

@admin.register(FamilyType)
class FamilyTypeAdmin(admin.ModelAdmin):
    list_display = ('type_id', 'name', 'created_at')
    search_fields = ('name',)


@admin.register(Family)
class FamilyAdmin(admin.ModelAdmin):
    list_display = ('family_id', 'person', 'family_type', 'name_kh', 'sex', 'created_at')
    search_fields = ('name_kh', 'name_en')
    list_filter = ('family_type', 'sex')


# =====================================================
# EDUCATION
# =====================================================

@admin.register(EduType)
class EduTypeAdmin(admin.ModelAdmin):
    list_display = ('edu_type_id', 'edu_name', 'created_at')
    search_fields = ('edu_name',)


@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ('edu_id', 'person', 'edu_type', 'school_id', 'start_date', 'end_date')
    search_fields = ('person__name_kh', 'school_id')
    list_filter = ('edu_type',)


# =====================================================
# LANGUAGE
# =====================================================

@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ('lang_id', 'person', 'name', 'read', 'conversation', 'writing')
    search_fields = ('person__name_kh', 'name')


# =====================================================
# WORK HISTORY
# =====================================================

@admin.register(WorkType)
class WorkTypeAdmin(admin.ModelAdmin):
    list_display = ('work_type_id', 'work_type_name', 'created_at')
    search_fields = ('work_type_name',)


@admin.register(WorkHistory)
class WorkHistoryAdmin(admin.ModelAdmin):
    list_display = ('work_id', 'person', 'work_type', 'unit_name', 'start_date', 'end_date')
    search_fields = ('person__name_kh', 'unit_name')
    list_filter = ('work_type',)


# =====================================================
# EQUIPMENT
# =====================================================

@admin.register(EquipmentType)
class EquipmentTypeAdmin(admin.ModelAdmin):
    list_display = ('equipment_type_id', 'equipment_type_name', 'created_at')
    search_fields = ('equipment_type_name',)


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ('equipment_id', 'person', 'equipment_type', 'plate_number', 'quantity')
    search_fields = ('person__name_kh', 'plate_number')
    list_filter = ('equipment_type',)


# =====================================================
# HOME PHOTOS
# =====================================================

@admin.register(HomePhoto)
class HomePhotoAdmin(admin.ModelAdmin):
    list_display = ('home_photo_id', 'person', 'created_at')


# =====================================================
# HEALTH
# =====================================================

class HealthDocumentInline(admin.TabularInline):
    model = HealthDocument
    extra = 1


@admin.register(Health)
class HealthAdmin(admin.ModelAdmin):
    list_display = ('disease_id', 'person', 'disease_name', 'hospital_name', 'price')
    search_fields = ('person__name_kh', 'disease_name', 'hospital_name')
    inlines = [HealthDocumentInline]


@admin.register(HealthDocument)
class HealthDocumentAdmin(admin.ModelAdmin):
    list_display = ('health_document_id', 'health', 'created_at')


# =====================================================
# PROPERTY
# =====================================================

class PropertyDocumentInline(admin.TabularInline):
    model = PropertyDocument
    extra = 1


@admin.register(PropertyType)
class PropertyTypeAdmin(admin.ModelAdmin):
    list_display = ('property_type_id', 'property_name', 'created_at')
    search_fields = ('property_name',)


@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('property_id', 'person', 'property_type', 'width', 'height', 'total_m2')
    search_fields = ('person__name_kh',)
    list_filter = ('property_type',)
    inlines = [PropertyDocumentInline]


@admin.register(PropertyDocument)
class PropertyDocumentAdmin(admin.ModelAdmin):
    list_display = ('property_document_id', 'property', 'created_at')


# =====================================================
# ELECTION
# =====================================================

@admin.register(Election)
class ElectionAdmin(admin.ModelAdmin):
    list_display = ('election_id', 'person', 'election', 'created_at')
    search_fields = ('person__name_kh', 'election')
