from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.db.models import Q, Count
from django.core.paginator import Paginator

from .models import OccupationType, Profit, OccupationNameType, Occupation
from .forms import OccupationTypeForm, ProfitForm, OccupationNameTypeForm, OccupationForm


def dashboard(request):
    """Occupation management dashboard"""
    context = {
        'total_occupations': Occupation.objects.count(),
        'total_occupation_types': OccupationType.objects.count(),
        'total_profits': Profit.objects.count(),
        'total_occupation_name_types': OccupationNameType.objects.count(),
        'recent_occupations': Occupation.objects.select_related('person', 'occupation_type', 'occupation_name_type', 'profit').order_by('-created_at')[:5],
    }
    return render(request, 'occupation/dashboard.html', context)


def analytics(request):
    """Occupation analytics view"""
    total_occupations = Occupation.objects.count()
    
    # Occupation Type Distribution
    type_data = list(Occupation.objects.values('occupation_type__occupation_type_name').annotate(count=Count('occupation_id')).order_by('-count'))
    
    # Occupation Name Type Distribution
    name_type_data = list(Occupation.objects.values('occupation_name_type__occupation_name_type').annotate(count=Count('occupation_id')).order_by('-count'))
    
    # Profit Distribution
    profit_data = list(Occupation.objects.values('profit__profit_name').annotate(count=Count('occupation_id')).order_by('profit__profit_name'))
    
    context = {
        'total_occupations': total_occupations,
        'type_data': type_data,
        'name_type_data': name_type_data,
        'profit_data': profit_data,
    }
    return render(request, 'occupation/analytics.html', context)


# =====================================================
# OCCUPATION TYPE VIEWS
# =====================================================

def occupation_type_list(request):
    """List all occupation types"""
    queryset = OccupationType.objects.order_by('occupation_type_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(occupation_type_name__icontains=search)
    
    context = {
        'occupation_types': queryset,
        'search': search,
    }
    return render(request, 'occupation/occupation_type_list.html', context)


def occupation_type_create(request):
    """Create a new occupation type"""
    if request.method == 'POST':
        form = OccupationTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតប្រភេទមុខរបរថ្មីដោយជោគជ័យ!')
            return redirect('occupation:occupation_type_list')
    else:
        form = OccupationTypeForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតប្រភេទមុខរបរថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'occupation/simple_form.html', context)


def occupation_type_edit(request, pk):
    """Edit an occupation type"""
    occupation_type = get_object_or_404(OccupationType, pk=pk)
    if request.method == 'POST':
        form = OccupationTypeForm(request.POST, instance=occupation_type)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែប្រភេទមុខរបរដោយជោគជ័យ!')
            return redirect('occupation:occupation_type_list')
    else:
        form = OccupationTypeForm(instance=occupation_type)
    
    context = {
        'form': form,
        'title': f'កែប្រែប្រភេទមុខរបរ: {occupation_type.occupation_type_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'occupation/simple_form.html', context)


def occupation_type_delete(request, pk):
    """Delete an occupation type"""
    occupation_type = get_object_or_404(OccupationType, pk=pk)
    if request.method == 'POST':
        occupation_type.delete()
        messages.success(request, 'បានលុបប្រភេទមុខរបរដោយជោគជ័យ!')
        return redirect('occupation:occupation_type_list')
    
    context = {
        'object': occupation_type,
        'object_name': occupation_type.occupation_type_name,
        'cancel_url': 'occupation:occupation_type_list',
    }
    return render(request, 'occupation/confirm_delete.html', context)


# =====================================================
# OCCUPATION NAME TYPE VIEWS
# =====================================================

def occupation_name_type_list(request):
    """List all occupation name types"""
    queryset = OccupationNameType.objects.order_by('occupation_name_type')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(occupation_name_type__icontains=search)
    
    context = {
        'occupation_name_types': queryset,
        'search': search,
    }
    return render(request, 'occupation/occupation_name_type_list.html', context)


def occupation_name_type_create(request):
    """Create a new occupation name type"""
    if request.method == 'POST':
        form = OccupationNameTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតឈ្មោះប្រភេទមុខរបរថ្មីដោយជោគជ័យ!')
            return redirect('occupation:occupation_name_type_list')
    else:
        form = OccupationNameTypeForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតឈ្មោះប្រភេទមុខរបរថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'occupation/simple_form.html', context)


def occupation_name_type_edit(request, pk):
    """Edit an occupation name type"""
    occupation_name_type = get_object_or_404(OccupationNameType, pk=pk)
    if request.method == 'POST':
        form = OccupationNameTypeForm(request.POST, instance=occupation_name_type)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែឈ្មោះប្រភេទមុខរបរដោយជោគជ័យ!')
            return redirect('occupation:occupation_name_type_list')
    else:
        form = OccupationNameTypeForm(instance=occupation_name_type)
    
    context = {
        'form': form,
        'title': f'កែប្រែឈ្មោះប្រភេទមុខរបរ: {occupation_name_type.occupation_name_type}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'occupation/simple_form.html', context)


def occupation_name_type_delete(request, pk):
    """Delete an occupation name type"""
    occupation_name_type = get_object_or_404(OccupationNameType, pk=pk)
    if request.method == 'POST':
        occupation_name_type.delete()
        messages.success(request, 'បានលុបឈ្មោះប្រភេទមុខរបរដោយជោគជ័យ!')
        return redirect('occupation:occupation_name_type_list')
    
    context = {
        'object': occupation_name_type,
        'object_name': occupation_name_type.occupation_name_type,
        'cancel_url': 'occupation:occupation_name_type_list',
    }
    return render(request, 'occupation/confirm_delete.html', context)


# =====================================================
# PROFIT VIEWS
# =====================================================

def profit_list(request):
    """List all profits"""
    queryset = Profit.objects.order_by('profit_name')
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(profit_name__icontains=search)
    
    context = {
        'profits': queryset,
        'search': search,
    }
    return render(request, 'occupation/profit_list.html', context)


def profit_create(request):
    """Create a new profit"""
    if request.method == 'POST':
        form = ProfitForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានបង្កើតចន្លោះប្រាក់ចំណូលថ្មីដោយជោគជ័យ!')
            return redirect('occupation:profit_list')
    else:
        form = ProfitForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតចន្លោះប្រាក់ចំណូលថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'occupation/simple_form.html', context)


def profit_edit(request, pk):
    """Edit a profit"""
    profit = get_object_or_404(Profit, pk=pk)
    if request.method == 'POST':
        form = ProfitForm(request.POST, instance=profit)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែចន្លោះប្រាក់ចំណូលដោយជោគជ័យ!')
            return redirect('occupation:profit_list')
    else:
        form = ProfitForm(instance=profit)
    
    context = {
        'form': form,
        'title': f'កែប្រែចន្លោះប្រាក់ចំណូល: {profit.profit_name}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'occupation/simple_form.html', context)


def profit_delete(request, pk):
    """Delete a profit"""
    profit = get_object_or_404(Profit, pk=pk)
    if request.method == 'POST':
        profit.delete()
        messages.success(request, 'បានលុបចន្លោះប្រាក់ចំណូលដោយជោគជ័យ!')
        return redirect('occupation:profit_list')
    
    context = {
        'object': profit,
        'object_name': profit.profit_name,
        'cancel_url': 'occupation:profit_list',
    }
    return render(request, 'occupation/confirm_delete.html', context)


# =====================================================
# OCCUPATION VIEWS
# =====================================================

def occupation_list(request):
    """List all occupations"""
    queryset = Occupation.objects.select_related('person', 'occupation_type', 'occupation_name_type', 'profit').order_by('-created_at')
    
    search = request.GET.get('search', '')
    if search:
        queryset = queryset.filter(
            Q(person__name_kh__icontains=search) |
            Q(person__name_en__icontains=search)
        )
    
    occupation_type_id = request.GET.get('occupation_type', '')
    if occupation_type_id:
        queryset = queryset.filter(occupation_type_id=occupation_type_id)
    
    paginator = Paginator(queryset, 10)
    page = request.GET.get('page', 1)
    occupations = paginator.get_page(page)
    
    context = {
        'occupations': occupations,
        'search': search,
        'occupation_types': OccupationType.objects.all(),
        'selected_occupation_type': occupation_type_id,
    }
    return render(request, 'occupation/occupation_list.html', context)


def occupation_create(request):
    """Create a new occupation"""
    if request.method == 'POST':
        form = OccupationForm(request.POST, request.FILES)
        if form.is_valid():
            occupation = form.save()
            messages.success(request, 'បានបង្កើតមុខរបរថ្មីដោយជោគជ័យ!')
            return redirect('occupation:occupation_detail', pk=occupation.pk)
    else:
        form = OccupationForm()
    
    context = {
        'form': form,
        'title': 'បង្កើតមុខរបរថ្មី',
        'button_text': 'បង្កើត',
    }
    return render(request, 'occupation/occupation_form.html', context)


def occupation_detail(request, pk):
    """View occupation details"""
    occupation = get_object_or_404(
        Occupation.objects.select_related('person', 'occupation_type', 'occupation_name_type', 'profit'),
        pk=pk
    )
    context = {
        'occupation': occupation,
    }
    return render(request, 'occupation/occupation_detail.html', context)


def occupation_edit(request, pk):
    """Edit an occupation"""
    occupation = get_object_or_404(Occupation, pk=pk)
    if request.method == 'POST':
        form = OccupationForm(request.POST, request.FILES, instance=occupation)
        if form.is_valid():
            form.save()
            messages.success(request, 'បានកែប្រែមុខរបរដោយជោគជ័យ!')
            return redirect('occupation:occupation_detail', pk=pk)
    else:
        form = OccupationForm(instance=occupation)
    
    context = {
        'form': form,
        'occupation': occupation,
        'title': f'កែប្រែមុខរបរ: {occupation.person.name_kh if occupation.person else ""}',
        'button_text': 'រក្សាទុក',
    }
    return render(request, 'occupation/occupation_form.html', context)


def occupation_delete(request, pk):
    """Delete an occupation"""
    occupation = get_object_or_404(Occupation, pk=pk)
    if request.method == 'POST':
        occupation.delete()
        messages.success(request, 'បានលុបមុខរបរដោយជោគជ័យ!')
        return redirect('occupation:occupation_list')
    
    context = {
        'occupation': occupation,
    }
    return render(request, 'occupation/occupation_confirm_delete.html', context)
