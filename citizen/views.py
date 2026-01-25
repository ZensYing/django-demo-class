from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q, Count
from django.core.paginator import Paginator

from .models import (
    Nationality, PersonType, AddressType, Province, District, Commune, Village,
    Person, Address, DocumentAttachType, DocumentAttach, FamilyType, Family,
    EduType, Education, Language, WorkType, WorkHistory, EquipmentType, Equipment,
    HomePhoto, Health, HealthDocument, PropertyType, Property, PropertyDocument, Election
)
from .forms import (
    NationalityForm, PersonTypeForm, AddressTypeForm, ProvinceForm, DistrictForm,
    CommuneForm, VillageForm, PersonForm, DocumentAttachTypeForm, FamilyTypeForm,
    EduTypeForm, WorkTypeForm, EquipmentTypeForm, PropertyTypeForm
)


def dashboard(request):
    """Citizen management dashboard"""
    context = {
        'total_persons': Person.objects.count(),
        'total_provinces': Province.objects.count(),
        'total_districts': District.objects.count(),
        'total_communes': Commune.objects.count(),
        'total_villages': Village.objects.count(),
        'male_count': Person.objects.filter(sex='M').count(),
        'female_count': Person.objects.filter(sex='F').count(),
        'recent_persons': Person.objects.order_by('-created_at')[:5],
    }
    return render(request, 'citizen/dashboard.html', context)


# =====================================================
# PERSON VIEWS
# =====================================================

def person_list(request):
    """List all persons with advanced search and filter"""
    from datetime import date, timedelta
    
    queryset = Person.objects.select_related(
        'person_type', 'nationality', 'pob_province', 'pob_district', 'pob_commune', 'pob_village'
    ).order_by('-created_at')
    
    # Basic Search
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(
            Q(name_kh__icontains=search) |
            Q(name_en__icontains=search) |
            Q(id_card_kh__icontains=search) |
            Q(phone1__icontains=search) |
            Q(phone2__icontains=search) |
            Q(passport__icontains=search)
        )
    
    # Filter by sex
    sex = request.GET.get('sex', '')
    if sex:
        queryset = queryset.filter(sex=sex)
    
    # Filter by age range
    min_age = request.GET.get('min_age', '')
    max_age = request.GET.get('max_age', '')
    today = date.today()
    if min_age:
        max_dob = today - timedelta(days=int(min_age) * 365)
        queryset = queryset.filter(dob__lte=max_dob)
    if max_age:
        min_dob = today - timedelta(days=int(max_age) * 365)
        queryset = queryset.filter(dob__gte=min_dob)
    
    # Filter by province
    province_id = request.GET.get('province', '')
    if province_id:
        queryset = queryset.filter(pob_province_id=province_id)
    
    # Filter by district
    district_id = request.GET.get('district', '')
    if district_id:
        queryset = queryset.filter(pob_district_id=district_id)
    
    # Filter by marital status
    marital_status = request.GET.get('marital_status', '')
    if marital_status:
        queryset = queryset.filter(marital_status=marital_status)
    
    # Filter by ID Poor
    is_id_poor = request.GET.get('is_id_poor', '')
    if is_id_poor == 'yes':
        queryset = queryset.filter(is_id_poor=True)
    elif is_id_poor == 'no':
        queryset = queryset.filter(is_id_poor=False)
    
    # Filter by disability
    has_disability = request.GET.get('has_disability', '')
    if has_disability == 'yes':
        queryset = queryset.filter(has_disability=True)
    elif has_disability == 'no':
        queryset = queryset.filter(has_disability=False)
    
    # Filter by voter registration
    is_voter = request.GET.get('is_voter', '')
    if is_voter == 'yes':
        queryset = queryset.filter(is_registered_voter=True)
    elif is_voter == 'no':
        queryset = queryset.filter(is_registered_voter=False)
    
    # Filter by person type
    person_type_id = request.GET.get('person_type', '')
    if person_type_id:
        queryset = queryset.filter(person_type_id=person_type_id)
    
    # Filter by residence status
    residence_status = request.GET.get('residence_status', '')
    if residence_status:
        queryset = queryset.filter(residence_status=residence_status)
    
    # Pagination
    paginator = Paginator(queryset, 20)
    page = request.GET.get('page', 1)
    persons = paginator.get_page(page)
    
    # Get filter options
    provinces = Province.objects.all().order_by('province_name')
    districts = District.objects.all().order_by('district_name')
    if province_id:
        districts = districts.filter(province_id=province_id)
    person_types = PersonType.objects.all()
    
    context = {
        'persons': persons,
        'search': search,
        'sex': sex,
        'min_age': min_age,
        'max_age': max_age,
        'province': province_id,
        'district': district_id,
        'marital_status': marital_status,
        'is_id_poor': is_id_poor,
        'has_disability': has_disability,
        'is_voter': is_voter,
        'person_type': person_type_id,
        'residence_status': residence_status,
        'provinces': provinces,
        'districts': districts,
        'person_types': person_types,
        'total_count': queryset.count(),
    }
    return render(request, 'citizen/person_list.html', context)


def person_create(request):
    """Create a new person"""
    if request.method == 'POST':
        form = PersonForm(request.POST, request.FILES)
        if form.is_valid():
            person = form.save()
            messages.success(request, f'បានបង្កើតប្រវត្តិរូប {person.name_kh} ដោយជោគជ័យ!')
            return redirect('citizen:person_detail', pk=person.pk)
    else:
        form = PersonForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតប្រវត្តិរូបថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/person_form.html', context)


def person_detail(request, pk):
    """View person details"""
    person = get_object_or_404(Person, pk=pk)
    context = {
        'person': person,
        'addresses': person.addresses.select_related('address_type', 'province', 'district', 'commune', 'village').all(),
        'documents': person.documents.select_related('document_attach_type').all(),
        'family_members': person.family_members.select_related('family_type').all(),
        'educations': person.educations.select_related('edu_type', 'province').all(),
        'languages': person.languages.all(),
        'work_histories': person.work_histories.select_related('work_type').all(),
        'equipments': person.equipments.select_related('equipment_type').all(),
        'home_photos': person.home_photos.all(),
        'health_records': person.health_records.prefetch_related('documents').all(),
        'properties': person.properties.select_related('property_type').prefetch_related('documents').all(),
        'elections': person.elections.all(),
    }
    return render(request, 'citizen/person_detail.html', context)


def person_edit(request, pk):
    """Edit a person"""
    person = get_object_or_404(Person, pk=pk)
    if request.method == 'POST':
        form = PersonForm(request.POST, request.FILES, instance=person)
        if form.is_valid():
            form.save()
            messages.success(request, f'បានកែប្រែប្រវត្តិរូប {person.name_kh} ដោយជោគជ័យ!')
            return redirect('citizen:person_detail', pk=pk)
    else:
        form = PersonForm(instance=person)
    
    context = {
        'form': form,
        'person': person,
        'title': f'កែប្រែប្រវត្តិរូប: {person.name_kh}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/person_form.html', context)


def person_delete(request, pk):
    """Delete a person"""
    person = get_object_or_404(Person, pk=pk)
    if request.method == 'POST':
        name = person.name_kh
        person.delete()
        messages.success(request, f'បានលុបប្រវត្តិរូប {name} ដោយជោគជ័យ!')
        return redirect('citizen:person_list')
    
    context = {
        'person': person,
    }
    return render(request, 'citizen/person_confirm_delete.html', context)


# =====================================================
# PERSON TYPE VIEWS
# =====================================================

def person_type_list(request):
    """List all person types"""
    queryset = PersonType.objects.order_by('person_type_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(person_type_name__icontains=search)
    
    context = {
        'person_types': queryset,
        'search': search,
    }
    return render(request, 'citizen/person_type_list.html', context)


def person_type_create(request):
    """Create a new person type"""
    if request.method == 'POST':
        form = PersonTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតប្រភេទប្រជាពលរដ្ឋថ្មីដោយជោគជ័យ!')
            return redirect('citizen:person_type_list')
    else:
        form = PersonTypeForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតប្រភេទប្រជាពលរដ្ឋថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def person_type_edit(request, pk):
    """Edit a person type"""
    person_type = get_object_or_404(PersonType, pk=pk)
    if request.method == 'POST':
        form = PersonTypeForm(request.POST, instance=person_type)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែប្រភេទប្រជាពលរដ្ឋដោយជោគជ័យ!')
            return redirect('citizen:person_type_list')
    else:
        form = PersonTypeForm(instance=person_type)
    
    context = {
        'form': form,
        'title': f'កែប្រែប្រភេទ: {person_type.person_type_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def person_type_delete(request, pk):
    """Delete a person type"""
    person_type = get_object_or_404(PersonType, pk=pk)
    if request.method == 'POST':
        person_type.delete()
        messages.success(request, 'បានលុបប្រភេទប្រជាពលរដ្ឋដោយជោគជ័យ!')
        return redirect('citizen:person_type_list')
    
    context = {
        'object': person_type,
        'object_name': person_type.person_type_name,
        'cancel_url': 'citizen:person_type_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# NATIONALITY VIEWS
# =====================================================

def nationality_list(request):
    """List all nationalities"""
    queryset = Nationality.objects.order_by('nationality_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(nationality_name__icontains=search)
    
    context = {
        'nationalities': queryset,
        'search': search,
    }
    return render(request, 'citizen/nationality_list.html', context)


def nationality_create(request):
    """Create a new nationality"""
    if request.method == 'POST':
        form = NationalityForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតសញ្ជាតិថ្មីដោយជោគជ័យ!')
            return redirect('citizen:nationality_list')
    else:
        form = NationalityForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតសញ្ជាតិថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def nationality_edit(request, pk):
    """Edit a nationality"""
    nationality = get_object_or_404(Nationality, pk=pk)
    if request.method == 'POST':
        form = NationalityForm(request.POST, instance=nationality)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែសញ្ជាតិដោយជោគជ័យ!')
            return redirect('citizen:nationality_list')
    else:
        form = NationalityForm(instance=nationality)
    
    context = {
        'form': form,
        'title': f'កែប្រែសញ្ជាតិ: {nationality.nationality_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def nationality_delete(request, pk):
    """Delete a nationality"""
    nationality = get_object_or_404(Nationality, pk=pk)
    if request.method == 'POST':
        nationality.delete()
        messages.success(request, 'បានលុបសញ្ជាតិដោយជោគជ័យ!')
        return redirect('citizen:nationality_list')
    
    context = {
        'object': nationality,
        'object_name': nationality.nationality_name,
        'cancel_url': 'citizen:nationality_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# PROVINCE VIEWS
# =====================================================

def province_list(request):
    """List all provinces"""
    queryset = Province.objects.annotate(district_count=Count('districts')).order_by('province_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(province_name__icontains=search)
    
    context = {
        'provinces': queryset,
        'search': search,
    }
    return render(request, 'citizen/province_list.html', context)


def province_create(request):
    """Create a new province"""
    if request.method == 'POST':
        form = ProvinceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតខេត្ត/រាជធានីថ្មីដោយជោគជ័យ!')
            return redirect('citizen:province_list')
    else:
        form = ProvinceForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតខេត្ត/រាជធានីថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def province_edit(request, pk):
    """Edit a province"""
    province = get_object_or_404(Province, pk=pk)
    if request.method == 'POST':
        form = ProvinceForm(request.POST, instance=province)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែខេត្ត/រាជធានីដោយជោគជ័យ!')
            return redirect('citizen:province_list')
    else:
        form = ProvinceForm(instance=province)
    
    context = {
        'form': form,
        'title': f'កែប្រែខេត្ត/រាជធានី: {province.province_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def province_delete(request, pk):
    """Delete a province"""
    province = get_object_or_404(Province, pk=pk)
    if request.method == 'POST':
        province.delete()
        messages.success(request, 'បានលុបខេត្ត/រាជធានីដោយជោគជ័យ!')
        return redirect('citizen:province_list')
    
    context = {
        'object': province,
        'object_name': province.province_name,
        'cancel_url': 'citizen:province_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# DISTRICT VIEWS
# =====================================================

def district_list(request):
    """List all districts"""
    queryset = District.objects.select_related('province').annotate(commune_count=Count('communes')).order_by('district_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(district_name__icontains=search)
    
    province_id = request.GET.get('province', '')
    if province_id:
        queryset = queryset.filter(province_id=province_id)
    
    paginator = Paginator(queryset, 20)
    page = request.GET.get('page', 1)
    districts = paginator.get_page(page)

    context = {
        'districts': districts,
        'search': search,
        'provinces': Province.objects.all(),
        'selected_province': province_id,
        'total_count': paginator.count,
    }
    return render(request, 'citizen/district_list.html', context)


def district_create(request):
    """Create a new district"""
    if request.method == 'POST':
        form = DistrictForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតស្រុក/ខណ្ឌថ្មីដោយជោគជ័យ!')
            return redirect('citizen:district_list')
    else:
        form = DistrictForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតស្រុក/ខណ្ឌថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def district_edit(request, pk):
    """Edit a district"""
    district = get_object_or_404(District, pk=pk)
    if request.method == 'POST':
        form = DistrictForm(request.POST, instance=district)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែស្រុក/ខណ្ឌដោយជោគជ័យ!')
            return redirect('citizen:district_list')
    else:
        form = DistrictForm(instance=district)
    
    context = {
        'form': form,
        'title': f'កែប្រែស្រុក/ខណ្ឌ: {district.district_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def district_delete(request, pk):
    """Delete a district"""
    district = get_object_or_404(District, pk=pk)
    if request.method == 'POST':
        district.delete()
        messages.success(request, 'បានលុបស្រុក/ខណ្ឌដោយជោគជ័យ!')
        return redirect('citizen:district_list')
    
    context = {
        'object': district,
        'object_name': district.district_name,
        'cancel_url': 'citizen:district_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# COMMUNE VIEWS
# =====================================================

def commune_list(request):
    """List all communes"""
    queryset = Commune.objects.select_related('district', 'district__province').annotate(village_count=Count('villages')).order_by('commune_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(commune_name__icontains=search)
    
    district_id = request.GET.get('district', '')
    province_id = request.GET.get('province', '')
    
    if district_id:
        queryset = queryset.filter(district_id=district_id)
    if province_id:
        queryset = queryset.filter(district__province_id=province_id)
    
    paginator = Paginator(queryset, 20)
    page = request.GET.get('page', 1)
    communes = paginator.get_page(page)

    districts_ctx = District.objects.none()
    if province_id:
        districts_ctx = District.objects.filter(province_id=province_id).order_by('district_name')

    context = {
        'communes': communes,
        'search': search,
        'districts': districts_ctx,
        'selected_district': district_id,
        'selected_province': province_id,
        'provinces': Province.objects.all(),
        'total_count': paginator.count,
    }
    return render(request, 'citizen/commune_list.html', context)


def commune_create(request):
    """Create a new commune"""
    if request.method == 'POST':
        form = CommuneForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតឃុំ/សង្កាត់ថ្មីដោយជោគជ័យ!')
            return redirect('citizen:commune_list')
    else:
        form = CommuneForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតឃុំ/សង្កាត់ថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def commune_edit(request, pk):
    """Edit a commune"""
    commune = get_object_or_404(Commune, pk=pk)
    if request.method == 'POST':
        form = CommuneForm(request.POST, instance=commune)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែឃុំ/សង្កាត់ដោយជោគជ័យ!')
            return redirect('citizen:commune_list')
    else:
        form = CommuneForm(instance=commune)
    
    context = {
        'form': form,
        'title': f'កែប្រែឃុំ/សង្កាត់: {commune.commune_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def commune_delete(request, pk):
    """Delete a commune"""
    commune = get_object_or_404(Commune, pk=pk)
    if request.method == 'POST':
        commune.delete()
        messages.success(request, 'បានលុបឃុំ/សង្កាត់ដោយជោគជ័យ!')
        return redirect('citizen:commune_list')
    
    context = {
        'object': commune,
        'object_name': commune.commune_name,
        'cancel_url': 'citizen:commune_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# VILLAGE VIEWS
# =====================================================

def village_list(request):
    """List all villages"""
    queryset = Village.objects.select_related('commune', 'commune__district', 'commune__district__province').order_by('village_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(village_name__icontains=search)
    
    commune_id = request.GET.get('commune', '')
    district_id = request.GET.get('district', '')
    province_id = request.GET.get('province', '')

    if commune_id:
        queryset = queryset.filter(commune_id=commune_id)
    if district_id:
        queryset = queryset.filter(commune__district_id=district_id)
    if province_id:
        queryset = queryset.filter(commune__district__province_id=province_id)
    
    paginator = Paginator(queryset, 20)
    page = request.GET.get('page', 1)
    villages = paginator.get_page(page)
    
    districts_ctx = District.objects.none()
    communes_ctx = Commune.objects.none()
    
    if province_id:
        districts_ctx = District.objects.filter(province_id=province_id).order_by('district_name')
    if district_id:
        communes_ctx = Commune.objects.filter(district_id=district_id).order_by('commune_name')

    context = {
        'villages': villages,
        'search': search,
        'communes': communes_ctx,
        'districts': districts_ctx,
        'selected_commune': commune_id,
        'selected_district': district_id,
        'selected_province': province_id,
        'provinces': Province.objects.all(),
        'total_count': paginator.count,
    }
    return render(request, 'citizen/village_list.html', context)


def village_create(request):
    """Create a new village"""
    if request.method == 'POST':
        form = VillageForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតភូមិថ្មីដោយជោគជ័យ!')
            return redirect('citizen:village_list')
    else:
        form = VillageForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតភូមិថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def village_edit(request, pk):
    """Edit a village"""
    village = get_object_or_404(Village, pk=pk)
    if request.method == 'POST':
        form = VillageForm(request.POST, instance=village)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែភូមិដោយជោគជ័យ!')
            return redirect('citizen:village_list')
    else:
        form = VillageForm(instance=village)
    
    context = {
        'form': form,
        'title': f'កែប្រែភូមិ: {village.village_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def village_delete(request, pk):
    """Delete a village"""
    village = get_object_or_404(Village, pk=pk)
    if request.method == 'POST':
        village.delete()
        messages.success(request, 'បានលុបភូមិដោយជោគជ័យ!')
        return redirect('citizen:village_list')
    
    context = {
        'object': village,
        'object_name': village.village_name,
        'cancel_url': 'citizen:village_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# ADDRESS TYPE VIEWS
# =====================================================

def address_type_list(request):
    """List all address types"""
    queryset = AddressType.objects.order_by('address_type_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(address_type_name__icontains=search)
    
    context = {
        'address_types': queryset,
        'search': search,
    }
    return render(request, 'citizen/address_type_list.html', context)


def address_type_create(request):
    """Create a new address type"""
    if request.method == 'POST':
        form = AddressTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតប្រភេទអាសយដ្ឋានថ្មីដោយជោគជ័យ!')
            return redirect('citizen:address_type_list')
    else:
        form = AddressTypeForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតប្រភេទអាសយដ្ឋានថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def address_type_edit(request, pk):
    """Edit an address type"""
    address_type = get_object_or_404(AddressType, pk=pk)
    if request.method == 'POST':
        form = AddressTypeForm(request.POST, instance=address_type)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែប្រភេទអាសយដ្ឋានដោយជោគជ័យ!')
            return redirect('citizen:address_type_list')
    else:
        form = AddressTypeForm(instance=address_type)
    
    context = {
        'form': form,
        'title': f'កែប្រែប្រភេទអាសយដ្ឋាន: {address_type.address_type_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def address_type_delete(request, pk):
    """Delete an address type"""
    address_type = get_object_or_404(AddressType, pk=pk)
    if request.method == 'POST':
        address_type.delete()
        messages.success(request, 'បានលុបប្រភេទអាសយដ្ឋានដោយជោគជ័យ!')
        return redirect('citizen:address_type_list')
    
    context = {
        'object': address_type,
        'object_name': address_type.address_type_name,
        'cancel_url': 'citizen:address_type_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# DOCUMENT ATTACH TYPE VIEWS
# =====================================================

def document_attach_type_list(request):
    """List all document attach types"""
    queryset = DocumentAttachType.objects.order_by('document_attach_type_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(document_attach_type_name__icontains=search)
    
    context = {
        'document_types': queryset,
        'search': search,
    }
    return render(request, 'citizen/document_attach_type_list.html', context)


def document_attach_type_create(request):
    """Create a new document attach type"""
    if request.method == 'POST':
        form = DocumentAttachTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតប្រភេទឯកសារថ្មីដោយជោគជ័យ!')
            return redirect('citizen:document_attach_type_list')
    else:
        form = DocumentAttachTypeForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតប្រភេទឯកសារថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def document_attach_type_edit(request, pk):
    """Edit a document attach type"""
    doc_type = get_object_or_404(DocumentAttachType, pk=pk)
    if request.method == 'POST':
        form = DocumentAttachTypeForm(request.POST, instance=doc_type)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែប្រភេទឯកសារដោយជោគជ័យ!')
            return redirect('citizen:document_attach_type_list')
    else:
        form = DocumentAttachTypeForm(instance=doc_type)
    
    context = {
        'form': form,
        'title': f'កែប្រែប្រភេទឯកសារ: {doc_type.document_attach_type_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def document_attach_type_delete(request, pk):
    """Delete a document attach type"""
    doc_type = get_object_or_404(DocumentAttachType, pk=pk)
    if request.method == 'POST':
        doc_type.delete()
        messages.success(request, 'បានលុបប្រភេទឯកសារដោយជោគជ័យ!')
        return redirect('citizen:document_attach_type_list')
    
    context = {
        'object': doc_type,
        'object_name': doc_type.document_attach_type_name,
        'cancel_url': 'citizen:document_attach_type_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# FAMILY TYPE VIEWS
# =====================================================

def family_type_list(request):
    """List all family types"""
    queryset = FamilyType.objects.order_by('name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(name__icontains=search)
    
    context = {
        'family_types': queryset,
        'search': search,
    }
    return render(request, 'citizen/family_type_list.html', context)


def family_type_create(request):
    """Create a new family type"""
    if request.method == 'POST':
        form = FamilyTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតប្រភេទសមាជិកគ្រួសារថ្មីដោយជោគជ័យ!')
            return redirect('citizen:family_type_list')
    else:
        form = FamilyTypeForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតប្រភេទសមាជិកគ្រួសារថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def family_type_edit(request, pk):
    """Edit a family type"""
    family_type = get_object_or_404(FamilyType, pk=pk)
    if request.method == 'POST':
        form = FamilyTypeForm(request.POST, instance=family_type)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែប្រភេទសមាជិកគ្រួសារដោយជោគជ័យ!')
            return redirect('citizen:family_type_list')
    else:
        form = FamilyTypeForm(instance=family_type)
    
    context = {
        'form': form,
        'title': f'កែប្រែប្រភេទសមាជិកគ្រួសារ: {family_type.name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def family_type_delete(request, pk):
    """Delete a family type"""
    family_type = get_object_or_404(FamilyType, pk=pk)
    if request.method == 'POST':
        family_type.delete()
        messages.success(request, 'បានលុបប្រភេទសមាជិកគ្រួសារដោយជោគជ័យ!')
        return redirect('citizen:family_type_list')
    
    context = {
        'object': family_type,
        'object_name': family_type.name,
        'cancel_url': 'citizen:family_type_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# EDUCATION TYPE VIEWS
# =====================================================

def edu_type_list(request):
    """List all education types"""
    queryset = EduType.objects.order_by('edu_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(edu_name__icontains=search)
    
    context = {
        'edu_types': queryset,
        'search': search,
    }
    return render(request, 'citizen/edu_type_list.html', context)


def edu_type_create(request):
    """Create a new education type"""
    if request.method == 'POST':
        form = EduTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតប្រភេទការអប់រំថ្មីដោយជោគជ័យ!')
            return redirect('citizen:edu_type_list')
    else:
        form = EduTypeForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតប្រភេទការអប់រំថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def edu_type_edit(request, pk):
    """Edit an education type"""
    edu_type = get_object_or_404(EduType, pk=pk)
    if request.method == 'POST':
        form = EduTypeForm(request.POST, instance=edu_type)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែប្រភេទការអប់រំដោយជោគជ័យ!')
            return redirect('citizen:edu_type_list')
    else:
        form = EduTypeForm(instance=edu_type)
    
    context = {
        'form': form,
        'title': f'កែប្រែប្រភេទការអប់រំ: {edu_type.edu_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def edu_type_delete(request, pk):
    """Delete an education type"""
    edu_type = get_object_or_404(EduType, pk=pk)
    if request.method == 'POST':
        edu_type.delete()
        messages.success(request, 'បានលុបប្រភេទការអប់រំដោយជោគជ័យ!')
        return redirect('citizen:edu_type_list')
    
    context = {
        'object': edu_type,
        'object_name': edu_type.edu_name,
        'cancel_url': 'citizen:edu_type_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# WORK TYPE VIEWS
# =====================================================

def work_type_list(request):
    """List all work types"""
    queryset = WorkType.objects.order_by('work_type_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(work_type_name__icontains=search)
    
    context = {
        'work_types': queryset,
        'search': search,
    }
    return render(request, 'citizen/work_type_list.html', context)


def work_type_create(request):
    """Create a new work type"""
    if request.method == 'POST':
        form = WorkTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតប្រភេទការងារថ្មីដោយជោគជ័យ!')
            return redirect('citizen:work_type_list')
    else:
        form = WorkTypeForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតប្រភេទការងារថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def work_type_edit(request, pk):
    """Edit a work type"""
    work_type = get_object_or_404(WorkType, pk=pk)
    if request.method == 'POST':
        form = WorkTypeForm(request.POST, instance=work_type)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែប្រភេទការងារដោយជោគជ័យ!')
            return redirect('citizen:work_type_list')
    else:
        form = WorkTypeForm(instance=work_type)
    
    context = {
        'form': form,
        'title': f'កែប្រែប្រភេទការងារ: {work_type.work_type_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def work_type_delete(request, pk):
    """Delete a work type"""
    work_type = get_object_or_404(WorkType, pk=pk)
    if request.method == 'POST':
        work_type.delete()
        messages.success(request, 'បានលុបប្រភេទការងារដោយជោគជ័យ!')
        return redirect('citizen:work_type_list')
    
    context = {
        'object': work_type,
        'object_name': work_type.work_type_name,
        'cancel_url': 'citizen:work_type_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# EQUIPMENT TYPE VIEWS
# =====================================================

def equipment_type_list(request):
    """List all equipment types"""
    queryset = EquipmentType.objects.order_by('equipment_type_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(equipment_type_name__icontains=search)
    
    context = {
        'equipment_types': queryset,
        'search': search,
    }
    return render(request, 'citizen/equipment_type_list.html', context)


def equipment_type_create(request):
    """Create a new equipment type"""
    if request.method == 'POST':
        form = EquipmentTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតប្រភេទសម្ភារថ្មីដោយជោគជ័យ!')
            return redirect('citizen:equipment_type_list')
    else:
        form = EquipmentTypeForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតប្រភេទសម្ភារថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def equipment_type_edit(request, pk):
    """Edit an equipment type"""
    equipment_type = get_object_or_404(EquipmentType, pk=pk)
    if request.method == 'POST':
        form = EquipmentTypeForm(request.POST, instance=equipment_type)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែប្រភេទសម្ភារដោយជោគជ័យ!')
            return redirect('citizen:equipment_type_list')
    else:
        form = EquipmentTypeForm(instance=equipment_type)
    
    context = {
        'form': form,
        'title': f'កែប្រែប្រភេទសម្ភារ: {equipment_type.equipment_type_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def equipment_type_delete(request, pk):
    """Delete an equipment type"""
    equipment_type = get_object_or_404(EquipmentType, pk=pk)
    if request.method == 'POST':
        equipment_type.delete()
        messages.success(request, 'បានលុបប្រភេទសម្ភារដោយជោគជ័យ!')
        return redirect('citizen:equipment_type_list')
    
    context = {
        'object': equipment_type,
        'object_name': equipment_type.equipment_type_name,
        'cancel_url': 'citizen:equipment_type_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# PROPERTY TYPE VIEWS
# =====================================================

def property_type_list(request):
    """List all property types"""
    queryset = PropertyType.objects.order_by('property_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(property_name__icontains=search)
    
    context = {
        'property_types': queryset,
        'search': search,
    }
    return render(request, 'citizen/property_type_list.html', context)


def property_type_create(request):
    """Create a new property type"""
    if request.method == 'POST':
        form = PropertyTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតប្រភេទអចលនទ្រព្យថ្មីដោយជោគជ័យ!')
            return redirect('citizen:property_type_list')
    else:
        form = PropertyTypeForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតប្រភេទអចលនទ្រព្យថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'citizen/simple_form.html', context)


def property_type_edit(request, pk):
    """Edit a property type"""
    property_type = get_object_or_404(PropertyType, pk=pk)
    if request.method == 'POST':
        form = PropertyTypeForm(request.POST, instance=property_type)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែប្រភេទអចលនទ្រព្យដោយជោគជ័យ!')
            return redirect('citizen:property_type_list')
    else:
        form = PropertyTypeForm(instance=property_type)
    
    context = {
        'form': form,
        'title': f'កែប្រែប្រភេទអចលនទ្រព្យ: {property_type.property_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'citizen/simple_form.html', context)


def property_type_delete(request, pk):
    """Delete a property type"""
    property_type = get_object_or_404(PropertyType, pk=pk)
    if request.method == 'POST':
        property_type.delete()
        messages.success(request, 'បានលុបប្រភេទអចលនទ្រព្យដោយជោគជ័យ!')
        return redirect('citizen:property_type_list')
    
    context = {
        'object': property_type,
        'object_name': property_type.property_name,
        'cancel_url': 'citizen:property_type_list',
    }
    return render(request, 'citizen/confirm_delete.html', context)


# =====================================================
# AJAX ENDPOINTS FOR CASCADING DROPDOWNS
# =====================================================

def get_districts(request, province_id):
    """Get districts for a province (AJAX)"""
    districts = District.objects.filter(province_id=province_id).values('district_id', 'district_name')
    return JsonResponse(list(districts), safe=False)


def get_communes(request, district_id):
    """Get communes for a district (AJAX)"""
    communes = Commune.objects.filter(district_id=district_id).values('commune_id', 'commune_name')
    return JsonResponse(list(communes), safe=False)


def get_villages(request, commune_id):
    """Get villages for a commune (AJAX)"""
    villages = Village.objects.filter(commune_id=commune_id).values('village_id', 'village_name')
    return JsonResponse(list(villages), safe=False)

# =====================================================
# AJAX VIEWS (For Cascading Dropdowns)
# =====================================================

def load_districts(request):
    """Return districts for a given province (JSON)"""
    province_id = request.GET.get('province')
    districts = District.objects.none()
    if province_id:
        districts = District.objects.filter(province_id=province_id).order_by('district_name')
    return JsonResponse(list(districts.values('district_id', 'district_name')), safe=False)

def load_communes(request):
    """Return communes for a given district (JSON)"""
    district_id = request.GET.get('district')
    communes = Commune.objects.none()
    if district_id:
        communes = Commune.objects.filter(district_id=district_id).order_by('commune_name')
    return JsonResponse(list(communes.values('commune_id', 'commune_name')), safe=False)

def load_villages(request):
    """Return villages for a given commune (JSON)"""
    commune_id = request.GET.get('commune')
    villages = Village.objects.none()
    if commune_id:
        villages = Village.objects.filter(commune_id=commune_id).order_by('village_name')
    return JsonResponse(list(villages.values('village_id', 'village_name')), safe=False)



# =====================================================
# QUICK ADD API
# =====================================================

def quick_add_person_type(request):
    """AJAX view to create a new Person Type on the fly"""
    if request.method == 'POST':
        import json
        try:
            data = json.loads(request.body)
            name = data.get('name')
            if name:
                obj, created = PersonType.objects.get_or_create(person_type_name=name)
                return JsonResponse({'status': 'success', 'id': obj.pk, 'name': obj.person_type_name})
            return JsonResponse({'status': 'error', 'message': 'Name is required'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)

def quick_add_nationality(request):
    """AJAX view to create a new Nationality on the fly"""
    if request.method == 'POST':
        import json
        try:
            data = json.loads(request.body)
            name = data.get('name')
            if name:
                obj, created = Nationality.objects.get_or_create(nationality_name=name)
                return JsonResponse({'status': 'success', 'id': obj.pk, 'name': obj.nationality_name})
            return JsonResponse({'status': 'error', 'message': 'Name is required'})
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)})
    return JsonResponse({'status': 'error', 'message': 'Method not allowed'}, status=405)


# =====================================================
# RANDOM POPULATION GENERATOR
# =====================================================

import random
from datetime import date, timedelta

# Khmer names data
FIRST_NAMES_MALE = [
    'សុខា', 'វុឌ្ឃី', 'រដ្ឋា', 'វិសាល', 'ពិសិដ្ឋ', 'សុភា', 'ដារ៉ា', 'ណារិទ្ធ', 'បូរិន', 'សុវណ្ណ',
    'ធារិទ្ធ', 'វិទ្យា', 'សុខេង', 'ចាន់ថន', 'សម្បត្តិ', 'រតនា', 'សុវត្ថិ', 'វិចិត្រ', 'សុភាព', 'ថៃ',
    'ចន្ទា', 'ស្រេង', 'រ៉េត', 'គឹមសៀ', 'សារុន', 'ពៅ', 'វិន', 'ដា', 'ផល្គុន', 'រ៉ន',
]

FIRST_NAMES_FEMALE = [
    'សុគន្ធា', 'ស្រីពេជ្រ', 'សោភា', 'ចន្ទ្រា', 'នារី', 'មល្លិកា', 'បូផា', 'ចំរើន', 'រស្មី', 'សុភាព',
    'ស្រីមុំ', 'ស្រីឡៃ', 'សុខលី', 'រ៉ានី', 'ស្រីនាថ', 'មុនី', 'ស្រីពៅ', 'ចន្នី', 'រតនា', 'លក្ខិណា',
]

LAST_NAMES = [
    'សុខ', 'ចាន់', 'កែវ', 'ហ៊ុន', 'សម', 'ហេង', 'អ៊ុក', 'ណុប', 'វង់', 'ឈឿន',
    'ម៉េង', 'រស់', 'ឡុង', 'ខឹម', 'សែន', 'ប៊ុន', 'ទួន', 'ម៉ៅ', 'ភា', 'ប៉ែន',
]

ETHNICITIES = ['ខ្មែរ', 'ចិន', 'វៀតណាម', 'ចាម', 'ឡាវ']
ETHNICITY_WEIGHTS = [85, 5, 5, 3, 2]

OCCUPATIONS = [
    'កសិករ', 'អ្នកលក់ដូរ', 'គ្រូបង្រៀន', 'មន្ត្រីរាជការ', 'កម្មករ', 'អ្នកជំនួញ',
    'អ្នកបើកបរ', 'វេជ្ជបណ្ឌិត', 'គិលានុបដ្ឋាក', 'សិស្សនិស្សិត', 'ជាងសំណង់', 'អ្នកផ្សារ',
]


def generate_population_page(request):
    """Page for generating random population data"""
    provinces = Province.objects.all()
    return render(request, 'citizen/generate_population.html', {
        'provinces': provinces,
        'total_persons': Person.objects.count(),
    })


def generate_population_ajax(request):
    """AJAX endpoint for generating random persons"""
    if request.method != 'POST':
        return JsonResponse({'status': 'error', 'message': 'POST required'}, status=405)
    
    import json
    try:
        data = json.loads(request.body)
        count = int(data.get('count', 100))
        province_ids = data.get('provinces', [])
        min_age = int(data.get('min_age', 1))
        max_age = int(data.get('max_age', 90))
        male_percent = int(data.get('male_percent', 50))
        
        # Limit to 1000 per batch
        count = min(count, 1000)
        
        # Get reference data
        person_types = list(PersonType.objects.all())
        nationalities = list(Nationality.objects.all())
        
        if province_ids:
            provinces = list(Province.objects.filter(province_id__in=province_ids))
        else:
            provinces = list(Province.objects.all())
        
        if not provinces:
            return JsonResponse({'status': 'error', 'message': 'No provinces found'})
        
        created = 0
        errors = 0
        
        for i in range(count):
            try:
                person = generate_random_person(
                    person_types, nationalities, provinces,
                    min_age, max_age, male_percent
                )
                person.save()
                created += 1
            except Exception as e:
                errors += 1
        
        return JsonResponse({
            'status': 'success',
            'created': created,
            'errors': errors,
            'total': Person.objects.count(),
        })
        
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)})


def generate_random_person(person_types, nationalities, provinces, min_age=1, max_age=90, male_percent=50):
    """Generate a single random person"""
    # Determine sex based on percentage
    sex = 'M' if random.randint(1, 100) <= male_percent else 'F'
    
    # Generate name
    if sex == 'M':
        first_name = random.choice(FIRST_NAMES_MALE)
    else:
        first_name = random.choice(FIRST_NAMES_FEMALE)
    
    last_name = random.choice(LAST_NAMES)
    name_kh = f'{last_name} {first_name}'

    # Random date of birth
    today = date.today()
    min_days = min_age * 365
    max_days = max_age * 365
    age_days = random.randint(min_days, max_days)
    dob = today - timedelta(days=age_days)

    # Random place of birth
    province = random.choice(provinces)
    districts = list(District.objects.filter(province=province))
    district = random.choice(districts) if districts else None
    
    commune = None
    village = None
    if district:
        communes = list(Commune.objects.filter(district=district))
        commune = random.choice(communes) if communes else None
        if commune:
            villages = list(Village.objects.filter(commune=commune))
            village = random.choice(villages) if villages else None

    # Create person
    person = Person(
        person_type=random.choice(person_types) if person_types else None,
        name_kh=name_kh,
        sex=sex,
        dob=dob,
        nationality=random.choice(nationalities) if nationalities else None,
        phone1=random_phone() if random.random() > 0.3 else '',
        phone2=random_phone() if random.random() > 0.8 else '',
        ethnicity=random.choices(ETHNICITIES, weights=ETHNICITY_WEIGHTS)[0],
        occupation=random.choice(OCCUPATIONS),
        marital_status=random.choice(['single', 'married', 'divorced', 'widowed']),
        pob_province=province,
        pob_district=district,
        pob_commune=commune,
        pob_village=village,
        is_registered_voter=random.random() > 0.3,
        residence_status=random.choice(['permanent', 'temporary']),
        is_id_poor=random.random() > 0.85,
        has_disability=random.random() > 0.95,
        has_criminal_record=random.random() > 0.98,
    )

    if person.is_id_poor:
        person.id_poor_level = random.choice(['១', '២'])
        person.id_poor_code = f'IDC-{random.randint(100000, 999999)}'

    return person


def random_phone():
    """Generate random Cambodian phone number"""
    prefixes = ['010', '011', '012', '015', '016', '017', '061', '069', '070', '077', '078', '085', '086', '092', '093', '095', '096', '097', '098', '099']
    return f'{random.choice(prefixes)}{random.randint(100000, 999999)}'

