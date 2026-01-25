from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse, FileResponse
from django.views.decorators.http import require_POST
from django.core.paginator import Paginator
from django.db.models import Count, Q
from .models import FeedbackType, Feedback, FeedbackDocAttach
from .forms import FeedbackTypeForm, FeedbackForm, FeedbackDocAttachForm, FeedbackWithAttachmentsForm

# Import models from other apps for dashboard
from citizen.models import Person, Province
from occupation.models import Occupation, OccupationType


def dashboard(request):
    """Dashboard view with statistics from all modules"""
    # Feedback stats
    total_types = FeedbackType.objects.count()
    total_feedbacks = Feedback.objects.count()
    total_attachments = FeedbackDocAttach.objects.count()
    
    # Recent feedbacks
    recent_feedbacks = Feedback.objects.select_related('feedback_type').prefetch_related('attachments')[:5]
    
    # Feedback by type stats
    feedback_by_type = FeedbackType.objects.annotate(
        feedback_count=Count('feedbacks')
    ).order_by('-feedback_count')[:5]
    
    # Citizen stats
    total_persons = Person.objects.count()
    total_provinces = Province.objects.count()
    male_count = Person.objects.filter(sex='M').count()
    female_count = Person.objects.filter(sex='F').count()
    
    # Occupation stats
    total_occupations = Occupation.objects.count()
    total_occupation_types = OccupationType.objects.count()
    
    context = {
        'total_types': total_types,
        'total_feedbacks': total_feedbacks,
        'total_attachments': total_attachments,
        'recent_feedbacks': recent_feedbacks,
        'feedback_by_type': feedback_by_type,
        # Citizen stats
        'total_persons': total_persons,
        'total_provinces': total_provinces,
        'male_count': male_count,
        'female_count': female_count,
        # Occupation stats
        'total_occupations': total_occupations,
        'total_occupation_types': total_occupation_types,
    }
    return render(request, 'feedback/dashboard.html', context)


# ===== Feedback Type Views =====

def feedback_type_list(request):
    """List all feedback types"""
    search = request.GET.get('search', '')
    feedback_types = FeedbackType.objects.annotate(feedback_count=Count('feedbacks'))
    
    if search:
        feedback_types = feedback_types.filter(name__icontains=search)
    
    paginator = Paginator(feedback_types, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'search': search,
    }
    return render(request, 'feedback/feedback_type_list.html', context)


def feedback_type_create(request):
    """Create a new feedback type"""
    if request.method == 'POST':
        form = FeedbackTypeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Feedback type created successfully!')
            return redirect('feedback_type_list')
    else:
        form = FeedbackTypeForm()
    
    return render(request, 'feedback/feedback_type_form.html', {
        'form': form,
        'title': 'Create Feedback Type',
        'button_text': 'Create'
    })


def feedback_type_edit(request, pk):
    """Edit an existing feedback type"""
    feedback_type = get_object_or_404(FeedbackType, pk=pk)
    
    if request.method == 'POST':
        form = FeedbackTypeForm(request.POST, instance=feedback_type)
        if form.is_valid():
            form.save()
            messages.success(request, 'Feedback type updated successfully!')
            return redirect('feedback_type_list')
    else:
        form = FeedbackTypeForm(instance=feedback_type)
    
    return render(request, 'feedback/feedback_type_form.html', {
        'form': form,
        'title': 'Edit Feedback Type',
        'button_text': 'Update',
        'feedback_type': feedback_type
    })


def feedback_type_delete(request, pk):
    """Delete a feedback type"""
    feedback_type = get_object_or_404(FeedbackType, pk=pk)
    
    if request.method == 'POST':
        feedback_type.delete()
        messages.success(request, 'Feedback type deleted successfully!')
        return redirect('feedback_type_list')
    
    return render(request, 'feedback/feedback_type_confirm_delete.html', {
        'feedback_type': feedback_type
    })


# ===== Feedback Views =====

def feedback_list(request):
    """List all feedbacks"""
    search = request.GET.get('search', '')
    type_filter = request.GET.get('type', '')
    
    feedbacks = Feedback.objects.select_related('feedback_type').prefetch_related('attachments')
    
    if search:
        feedbacks = feedbacks.filter(description__icontains=search)
    
    if type_filter:
        feedbacks = feedbacks.filter(feedback_type_id=type_filter)
    
    paginator = Paginator(feedbacks, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    feedback_types = FeedbackType.objects.all()
    
    context = {
        'page_obj': page_obj,
        'search': search,
        'type_filter': type_filter,
        'feedback_types': feedback_types,
    }
    return render(request, 'feedback/feedback_list.html', context)


def feedback_create(request):
    """Create a new feedback with optional attachments"""
    if request.method == 'POST':
        form = FeedbackWithAttachmentsForm(request.POST, request.FILES)
        if form.is_valid():
            feedback = form.save()
            
            # Handle multiple attachments
            files = request.FILES.getlist('attachments')
            for f in files:
                FeedbackDocAttach.objects.create(
                    feedback=feedback,
                    doc_attach_name=f.name,
                    doc_attach=f
                )
            
            messages.success(request, 'Feedback created successfully!')
            return redirect('feedback_list')
    else:
        form = FeedbackWithAttachmentsForm()
    
    return render(request, 'feedback/feedback_form.html', {
        'form': form,
        'title': 'Create Feedback',
        'button_text': 'Create'
    })


def feedback_detail(request, pk):
    """View feedback details with attachments"""
    feedback = get_object_or_404(
        Feedback.objects.select_related('feedback_type').prefetch_related('attachments'),
        pk=pk
    )
    
    return render(request, 'feedback/feedback_detail.html', {
        'feedback': feedback
    })


def feedback_edit(request, pk):
    """Edit an existing feedback"""
    feedback = get_object_or_404(Feedback, pk=pk)
    
    if request.method == 'POST':
        form = FeedbackWithAttachmentsForm(request.POST, request.FILES, instance=feedback)
        if form.is_valid():
            feedback = form.save()
            
            # Handle new attachments
            files = request.FILES.getlist('attachments')
            for f in files:
                FeedbackDocAttach.objects.create(
                    feedback=feedback,
                    doc_attach_name=f.name,
                    doc_attach=f
                )
            
            messages.success(request, 'Feedback updated successfully!')
            return redirect('feedback_detail', pk=pk)
    else:
        form = FeedbackWithAttachmentsForm(instance=feedback)
    
    return render(request, 'feedback/feedback_form.html', {
        'form': form,
        'title': 'Edit Feedback',
        'button_text': 'Update',
        'feedback': feedback
    })


def feedback_delete(request, pk):
    """Delete a feedback"""
    feedback = get_object_or_404(Feedback, pk=pk)
    
    if request.method == 'POST':
        feedback.delete()
        messages.success(request, 'Feedback deleted successfully!')
        return redirect('feedback_list')
    
    return render(request, 'feedback/feedback_confirm_delete.html', {
        'feedback': feedback
    })


# ===== Attachment Views =====

def attachment_add(request, feedback_pk):
    """Add attachment to a feedback"""
    feedback = get_object_or_404(Feedback, pk=feedback_pk)
    
    if request.method == 'POST':
        form = FeedbackDocAttachForm(request.POST, request.FILES)
        if form.is_valid():
            attachment = form.save(commit=False)
            attachment.feedback = feedback
            attachment.save()
            messages.success(request, 'Attachment added successfully!')
            return redirect('feedback_detail', pk=feedback_pk)
    else:
        form = FeedbackDocAttachForm()
    
    return render(request, 'feedback/attachment_form.html', {
        'form': form,
        'feedback': feedback,
        'title': 'Add Attachment'
    })


@require_POST
def attachment_delete(request, pk):
    """Delete an attachment"""
    attachment = get_object_or_404(FeedbackDocAttach, pk=pk)
    feedback_pk = attachment.feedback.feedback_id
    attachment.delete()
    messages.success(request, 'Attachment deleted successfully!')
    return redirect('feedback_detail', pk=feedback_pk)


def attachment_download(request, pk):
    """Download an attachment"""
    attachment = get_object_or_404(FeedbackDocAttach, pk=pk)
    return FileResponse(attachment.doc_attach.open(), as_attachment=True, filename=attachment.filename())


# ===== Device/Session Management Views =====

def device_list(request):
    """List all active sessions/devices for the current user"""
    from user_sessions.models import Session
    from django.utils import timezone
    
    # Get all sessions for the current user
    sessions = Session.objects.filter(user=request.user).order_by('-last_activity')
    
    # Get current session key
    current_session_key = request.session.session_key
    
    # Parse session data for display
    devices = []
    for session in sessions:
        is_current = session.session_key == current_session_key
        devices.append({
            'session_key': session.session_key,
            'ip': session.ip,
            'user_agent': session.user_agent,
            'last_activity': session.last_activity,
            'is_current': is_current,
            'device_type': get_device_type(session.user_agent),
            'browser': get_browser_info(session.user_agent),
        })
    
    return render(request, 'feedback/device_list.html', {
        'devices': devices,
        'device_count': len(devices),
    })


def get_device_type(user_agent):
    """Determine device type from user agent"""
    if not user_agent:
        return 'desktop'
    user_agent = user_agent.lower()
    if 'mobile' in user_agent or 'android' in user_agent or 'iphone' in user_agent:
        return 'mobile'
    elif 'tablet' in user_agent or 'ipad' in user_agent:
        return 'tablet'
    else:
        return 'desktop'


def get_browser_info(user_agent):
    """Extract browser name from user agent"""
    if not user_agent:
        return 'Unknown'
    user_agent = user_agent.lower()
    if 'chrome' in user_agent and 'edg' not in user_agent:
        return 'Chrome'
    elif 'firefox' in user_agent:
        return 'Firefox'
    elif 'safari' in user_agent and 'chrome' not in user_agent:
        return 'Safari'
    elif 'edg' in user_agent:
        return 'Edge'
    elif 'opera' in user_agent or 'opr' in user_agent:
        return 'Opera'
    else:
        return 'Unknown Browser'


@require_POST
def device_logout(request, session_key):
    """Logout from a specific device/session"""
    from user_sessions.models import Session
    
    # Ensure user can only delete their own sessions
    session = get_object_or_404(Session, session_key=session_key, user=request.user)
    
    # Don't allow logging out of current session via this view
    if session.session_key == request.session.session_key:
        messages.error(request, 'មិនអាចចាកចេញពីឧបករណ៍បច្ចុប្បន្ន។ សូមប្រើប៊ូតុងចាកចេញធម្មតា។')
        return redirect('device_list')
    
    session.delete()
    messages.success(request, 'បានចាកចេញពីឧបករណ៍ដោយជោគជ័យ!')
    return redirect('device_list')


@require_POST
def device_logout_all(request):
    """Logout from all devices except current one"""
    from user_sessions.models import Session
    
    current_session_key = request.session.session_key
    
    # Delete all sessions except current
    deleted_count = Session.objects.filter(user=request.user).exclude(session_key=current_session_key).delete()[0]
    
    if deleted_count > 0:
        messages.success(request, f'បានចាកចេញពី {deleted_count} ឧបករណ៍ផ្សេងទៀតដោយជោគជ័យ!')
    else:
        messages.info(request, 'គ្មានឧបករណ៍ផ្សេងទៀតដែលត្រូវចាកចេញទេ។')
    
    return redirect('device_list')

def project_diagram(request):
    """View to display project structure and diagrams"""
    return render(request, 'feedback/project_diagram.html')
