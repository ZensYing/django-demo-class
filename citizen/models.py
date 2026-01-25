from django.db import models


# =====================================================
# REFERENCE TABLES (Lookup Tables)
# =====================================================

class Nationality(models.Model):
    """សញ្ជាតិ"""
    nationality_id = models.AutoField(primary_key=True)
    nationality_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_nationality'
        verbose_name_plural = 'Nationalities'

    def __str__(self):
        return self.nationality_name


class PersonType(models.Model):
    """ប្រភេទប្រជាពលរដ្ឋ"""
    person_type_id = models.AutoField(primary_key=True)
    person_type_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_person_type'

    def __str__(self):
        return self.person_type_name


class AddressType(models.Model):
    """ប្រភេទអាសយដ្ឋាន"""
    address_type_id = models.AutoField(primary_key=True)
    address_type_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_address_type'

    def __str__(self):
        return self.address_type_name


# =====================================================
# LOCATION TABLES
# =====================================================

class Province(models.Model):
    """ខេត្ត/រាជធានី"""
    province_id = models.AutoField(primary_key=True)
    province_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_province'

    def __str__(self):
        return self.province_name


class District(models.Model):
    """ស្រុក/ខណ្ឌ"""
    district_id = models.AutoField(primary_key=True)
    province = models.ForeignKey(Province, on_delete=models.CASCADE, related_name='districts')
    district_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_district'

    def __str__(self):
        return self.district_name


class Commune(models.Model):
    """ឃុំ/សង្កាត់"""
    commune_id = models.AutoField(primary_key=True)
    district = models.ForeignKey(District, on_delete=models.CASCADE, related_name='communes')
    commune_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_commune'

    def __str__(self):
        return self.commune_name


class Village(models.Model):
    """ភូមិ"""
    village_id = models.AutoField(primary_key=True)
    commune = models.ForeignKey(Commune, on_delete=models.CASCADE, related_name='villages')
    village_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_village'

    def __str__(self):
        return self.village_name


# =====================================================
# MAIN PERSON TABLE
# =====================================================

class Person(models.Model):
    """ប្រវត្តិរូបប្រជាពលរដ្ឋ"""
    SEX_CHOICES = [
        ('M', 'ប្រុស'),
        ('F', 'ស្រី'),
    ]
    
    MARITAL_STATUS_CHOICES = [
        ('single', 'នៅលីវ'),
        ('married', 'មានគ្រួសារ'),
        ('divorced', 'លែងលះ'),
        ('widowed', 'មេម៉ាយ/ពោះម៉ាយ'),
    ]

    RESIDENCE_STATUS_CHOICES = [
        ('permanent', 'ស្នាក់នៅអចិន្ត្រៃយ៍ (K4/សៀវភៅគ្រួសារ)'),
        ('temporary', 'ស្នាក់នៅបណ្តោះអាសន្ន (K2/សៀវភៅស្នាក់នៅ)'),
    ]
    
    person_id = models.AutoField(primary_key=True)
    person_type = models.ForeignKey(PersonType, on_delete=models.SET_NULL, null=True, related_name='persons')
    name_kh = models.CharField(max_length=200, verbose_name='ឈ្មោះខ្មែរ')
    name_en = models.CharField(max_length=200, blank=True, verbose_name='ឈ្មោះអង់គ្លេស')
    sex = models.CharField(max_length=1, choices=SEX_CHOICES, verbose_name='ភេទ')
    dob = models.DateField(verbose_name='ថ្ងៃខែឆ្នាំកំណើត')
    nationality = models.ForeignKey(Nationality, on_delete=models.SET_NULL, null=True, related_name='persons')
    phone1 = models.CharField(max_length=20, blank=True, verbose_name='ទូរស័ព្ទ១')
    phone2 = models.CharField(max_length=20, blank=True, verbose_name='ទូរស័ព្ទ២')
    id_card_kh = models.CharField(max_length=50, blank=True, verbose_name='អត្តសញ្ញាណប័ណ្ណ')
    passport = models.CharField(max_length=50, blank=True, verbose_name='លិខិតឆ្លងដែន')
    map_location = models.TextField(blank=True, verbose_name='ទីតាំងផែនទី')
    photo = models.ImageField(upload_to='persons/photos/', blank=True, null=True, verbose_name='រូបថត')
    
    # Demographic Info
    marital_status = models.CharField(max_length=20, choices=MARITAL_STATUS_CHOICES, default='single', verbose_name='ស្ថានភាពគ្រួសារ')

    ethnicity = models.CharField(max_length=50, blank=True, verbose_name='ជនជាតិ')
    occupation = models.CharField(max_length=200, blank=True, verbose_name='មុខរបរ')
    
    # Place of Birth (Structured)
    pob_province = models.ForeignKey('Province', on_delete=models.SET_NULL, null=True, blank=True, related_name='persons_pob', verbose_name='ខេត្តកំណើត')
    pob_district = models.ForeignKey('District', on_delete=models.SET_NULL, null=True, blank=True, related_name='persons_pob', verbose_name='ស្រុកកំណើត')
    pob_commune = models.ForeignKey('Commune', on_delete=models.SET_NULL, null=True, blank=True, related_name='persons_pob', verbose_name='ឃុំកំណើត')
    pob_village = models.ForeignKey('Village', on_delete=models.SET_NULL, null=True, blank=True, related_name='persons_pob', verbose_name='ភូមិកំណើត')

    is_registered_voter = models.BooleanField(default=False, verbose_name='បានចុះឈ្មោះបោះឆ្នោត')
    voting_office = models.CharField(max_length=200, blank=True, verbose_name='ការិយាល័យបោះឆ្នោត')
    
    # Criminal Record
    has_criminal_record = models.BooleanField(default=False, verbose_name='ធ្លាប់មានទោស')
    criminal_record_count = models.IntegerField(default=0, verbose_name='ចំនួនដងជាប់ទោស')
    criminal_record_detail = models.TextField(blank=True, verbose_name='បរិយាយអំពីទោស')

    # Residence Info (Added)
    residence_status = models.CharField(max_length=20, choices=RESIDENCE_STATUS_CHOICES, default='permanent', verbose_name='ស្ថានភាពស្នាក់នៅ')
    family_book_number = models.CharField(max_length=50, blank=True, verbose_name='លេខសៀវភៅគ្រួសារ/ស្នាក់នៅ')
    relationship_to_head = models.CharField(max_length=100, blank=True, verbose_name='ទំនាក់ទំនងជាមួយមេគ្រួសារ')

    # Social Welfare (ID Poor)
    is_id_poor = models.BooleanField(default=False, verbose_name='មានប័ណ្ណក្រីក្រ')
    id_poor_level = models.CharField(max_length=20, blank=True, verbose_name='កម្រិតក្រីក្រ (១/២)')
    id_poor_code = models.CharField(max_length=50, blank=True, verbose_name='លេខប័ណ្ណក្រីក្រ')
    
    # Disability
    has_disability = models.BooleanField(default=False, verbose_name='មានពិការភាព')
    disability_desc = models.CharField(max_length=200, blank=True, verbose_name='បរិយាយពិការភាព')
    
    # Migration
    is_migrant = models.BooleanField(default=False, verbose_name='ចំណាកស្រុក')
    migration_details = models.TextField(blank=True, verbose_name='ព័ត៌មានចំណាកស្រុក')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_person'

    def __str__(self):
        return f"{self.name_kh} ({self.name_en})"


# =====================================================
# ADDRESS
# =====================================================

class Address(models.Model):
    """អាសយដ្ឋាន"""
    address_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='addresses')
    address_type = models.ForeignKey(AddressType, on_delete=models.SET_NULL, null=True)
    home_number = models.CharField(max_length=50, blank=True, verbose_name='លេខផ្ទះ')
    street_number = models.CharField(max_length=50, blank=True, verbose_name='លេខផ្លូវ')
    village = models.ForeignKey(Village, on_delete=models.SET_NULL, null=True, blank=True)
    commune = models.ForeignKey(Commune, on_delete=models.SET_NULL, null=True, blank=True)
    district = models.ForeignKey(District, on_delete=models.SET_NULL, null=True, blank=True)
    province = models.ForeignKey(Province, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_address'
        verbose_name_plural = 'Addresses'

    def __str__(self):
        return f"Address of {self.person.name_kh}"


# =====================================================
# DOCUMENT ATTACHMENTS
# =====================================================

class DocumentAttachType(models.Model):
    """ប្រភេទឯកសារភ្ជាប់"""
    document_attach_type_id = models.AutoField(primary_key=True)
    document_attach_type_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_document_attach_type'

    def __str__(self):
        return self.document_attach_type_name


class DocumentAttach(models.Model):
    """ឯកសារភ្ជាប់"""
    document_attach_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='documents')
    document_attach_type = models.ForeignKey(DocumentAttachType, on_delete=models.SET_NULL, null=True)
    document_attach = models.FileField(upload_to='persons/documents/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_document_attach'

    def __str__(self):
        return f"Document of {self.person.name_kh}"


# =====================================================
# FAMILY
# =====================================================

class FamilyType(models.Model):
    """ប្រភេទក្រុមគ្រួសារ (ម្តាយ ពុក កូន ចៅ ក្មួយ...)"""
    type_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_type'

    def __str__(self):
        return self.name


class Family(models.Model):
    """សមាជិកក្រុមគ្រួសារ"""
    SEX_CHOICES = [
        ('M', 'ប្រុស'),
        ('F', 'ស្រី'),
    ]
    
    family_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='family_members')
    family_type = models.ForeignKey(FamilyType, on_delete=models.SET_NULL, null=True)
    name_kh = models.CharField(max_length=200, verbose_name='ឈ្មោះខ្មែរ')
    name_en = models.CharField(max_length=200, blank=True, verbose_name='ឈ្មោះអង់គ្លេស')
    sex = models.CharField(max_length=1, choices=SEX_CHOICES, verbose_name='ភេទ')
    dob = models.DateField(null=True, blank=True, verbose_name='ថ្ងៃខែឆ្នាំកំណើត')
    id_card_kh = models.CharField(max_length=50, blank=True, verbose_name='អត្តសញ្ញាណប័ណ្ណ')
    pob = models.CharField(max_length=200, blank=True, verbose_name='ទីកន្លែងកំណើត')
    occupation = models.CharField(max_length=200, blank=True, verbose_name='មុខរបរ')
    address = models.TextField(blank=True, verbose_name='អាសយដ្ឋាន')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_family'
        verbose_name_plural = 'Families'

    def __str__(self):
        return f"{self.name_kh} ({self.family_type.name if self.family_type else ''})"


# =====================================================
# EDUCATION
# =====================================================

class EduType(models.Model):
    """ប្រភេទការអប់រំ"""
    edu_type_id = models.AutoField(primary_key=True)
    edu_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_edu_type'

    def __str__(self):
        return self.edu_name


class Education(models.Model):
    """ប្រវត្តិការអប់រំ"""
    edu_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='educations')
    edu_type = models.ForeignKey(EduType, on_delete=models.SET_NULL, null=True)
    degree_id = models.CharField(max_length=100, blank=True, verbose_name='កម្រិតសញ្ញាប័ត្រ')
    school_id = models.CharField(max_length=200, blank=True, verbose_name='សាលារៀន')
    province = models.ForeignKey(Province, on_delete=models.SET_NULL, null=True, blank=True)
    certificate_id = models.CharField(max_length=100, blank=True, verbose_name='វិញ្ញាបនបត្រ')
    major_id = models.CharField(max_length=200, blank=True, verbose_name='មុខជំនាញ')
    start_date = models.DateField(null=True, blank=True, verbose_name='ថ្ងៃចាប់ផ្តើម')
    end_date = models.DateField(null=True, blank=True, verbose_name='ថ្ងៃបញ្ចប់')
    doc_attach = models.FileField(upload_to='persons/education/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_education'

    def __str__(self):
        return f"{self.person.name_kh} - {self.edu_type.edu_name if self.edu_type else ''}"


# =====================================================
# LANGUAGE
# =====================================================

class Language(models.Model):
    """ភាសា"""
    LEVEL_CHOICES = [
        ('good', 'ល្អ'),
        ('medium', 'មធ្យម'),
        ('weak', 'ខ្សោយ'),
    ]
    
    lang_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='languages')
    name = models.CharField(max_length=100, verbose_name='ឈ្មោះភាសា')
    read = models.CharField(max_length=20, choices=LEVEL_CHOICES, blank=True, verbose_name='អាន')
    conversation = models.CharField(max_length=20, choices=LEVEL_CHOICES, blank=True, verbose_name='សន្ទនា')
    writing = models.CharField(max_length=20, choices=LEVEL_CHOICES, blank=True, verbose_name='សរសេរ')
    doc_attach = models.FileField(upload_to='persons/languages/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_language'

    def __str__(self):
        return f"{self.person.name_kh} - {self.name}"


# =====================================================
# WORK HISTORY
# =====================================================

class WorkType(models.Model):
    """ប្រភេទការងារ"""
    work_type_id = models.AutoField(primary_key=True)
    work_type_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_work_type'

    def __str__(self):
        return self.work_type_name


class WorkHistory(models.Model):
    """ប្រវត្តិការងារ"""
    work_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='work_histories')
    work_type = models.ForeignKey(WorkType, on_delete=models.SET_NULL, null=True)
    start_date = models.DateField(null=True, blank=True, verbose_name='ថ្ងៃចាប់ផ្តើម')
    end_date = models.DateField(null=True, blank=True, verbose_name='ថ្ងៃបញ្ចប់')
    unit_name = models.CharField(max_length=200, blank=True, verbose_name='ឈ្មោះអង្គភាព')
    position_id = models.CharField(max_length=200, blank=True, verbose_name='តួនាទី')
    skill_name = models.CharField(max_length=200, blank=True, verbose_name='ជំនាញ')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_work_history'
        verbose_name_plural = 'Work Histories'

    def __str__(self):
        return f"{self.person.name_kh} - {self.unit_name}"







class EquipmentType(models.Model):
    """ប្រភេទសម្ភារ"""
    equipment_type_id = models.AutoField(primary_key=True)
    equipment_type_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_equipment_type'

    def __str__(self):
        return self.equipment_type_name


class Equipment(models.Model):
    """សម្ភារ"""
    equipment_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='equipments')
    equipment_type = models.ForeignKey(EquipmentType, on_delete=models.SET_NULL, null=True)
    plate_number = models.CharField(max_length=50, blank=True, verbose_name='លេខស្លាក')
    equipment_price = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True, verbose_name='តម្លៃ')
    quantity = models.IntegerField(default=1, verbose_name='ចំនួន')
    equipment_photo = models.ImageField(upload_to='persons/equipment/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_equipment'

    def __str__(self):
        return f"{self.person.name_kh} - {self.equipment_type.equipment_type_name if self.equipment_type else ''}"


# =====================================================
# HOME PHOTOS
# =====================================================

class HomePhoto(models.Model):
    """រូបភាពផ្ទះ"""
    home_photo_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='home_photos')
    home_photo = models.ImageField(upload_to='persons/home_photos/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_home_photo'

    def __str__(self):
        return f"Home photo of {self.person.name_kh}"


# =====================================================
# HEALTH
# =====================================================

class Health(models.Model):
    """សុខភាព"""
    disease_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='health_records')
    disease_name = models.CharField(max_length=200, verbose_name='ឈ្មោះជំងឺ')
    hospital_name = models.CharField(max_length=200, blank=True, verbose_name='ឈ្មោះមន្ទីរពេទ្យ')
    address = models.TextField(blank=True, verbose_name='អាសយដ្ឋាន')
    price = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True, verbose_name='តម្លៃ')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_health'

    def __str__(self):
        return f"{self.person.name_kh} - {self.disease_name}"


class HealthDocument(models.Model):
    """ឯកសារសុខភាព"""
    health_document_id = models.AutoField(primary_key=True)
    health = models.ForeignKey(Health, on_delete=models.CASCADE, related_name='documents')
    document_attach = models.FileField(upload_to='persons/health/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_health_document'

    def __str__(self):
        return f"Health document of {self.health.person.name_kh}"


# =====================================================
# PROPERTY
# =====================================================

class PropertyType(models.Model):
    """ប្រភេទអចលនទ្រព្យ"""
    property_type_id = models.AutoField(primary_key=True)
    property_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_property_type'

    def __str__(self):
        return self.property_name


class Property(models.Model):
    """អចលនទ្រព្យ"""
    property_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='properties')
    property_type = models.ForeignKey(PropertyType, on_delete=models.SET_NULL, null=True)
    width = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='ទទឹង')
    height = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name='បណ្តោយ')
    total_m2 = models.DecimalField(max_digits=15, decimal_places=2, null=True, blank=True, verbose_name='ផ្ទៃសរុប(m²)')
    address = models.TextField(blank=True, verbose_name='អាសយដ្ឋាន')
    map_location = models.TextField(blank=True, verbose_name='ទីតាំងផែនទី')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_property'
        verbose_name_plural = 'Properties'

    def __str__(self):
        return f"{self.person.name_kh} - {self.property_type.property_name if self.property_type else ''}"


class PropertyDocument(models.Model):
    """ឯកសារអចលនទ្រព្យ"""
    property_document_id = models.AutoField(primary_key=True)
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='documents')
    document_attach = models.FileField(upload_to='persons/property/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_property_document'

    def __str__(self):
        return f"Property document of {self.property.person.name_kh}"


# =====================================================
# ELECTION
# =====================================================

class Election(models.Model):
    """ការបោះឆ្នោត"""
    election_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='elections')
    election = models.CharField(max_length=200, verbose_name='ការបោះឆ្នោត')
    reason = models.TextField(blank=True, verbose_name='មូលហេតុ')
    photo_attach = models.ImageField(upload_to='persons/elections/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_election'

    def __str__(self):
        return f"{self.person.name_kh} - {self.election}"
