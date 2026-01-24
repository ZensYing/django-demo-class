from django.contrib import admin
from .models import FeedbackType, Feedback, FeedbackDocAttach


class FeedbackDocAttachInline(admin.TabularInline):
    model = FeedbackDocAttach
    extra = 1


@admin.register(FeedbackType)
class FeedbackTypeAdmin(admin.ModelAdmin):
    list_display = ('feedback_type_id', 'name', 'created_at', 'updated_at')
    search_fields = ('name',)
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ('feedback_id', 'feedback_type', 'description', 'created_at', 'updated_at')
    list_filter = ('feedback_type',)
    search_fields = ('description',)
    readonly_fields = ('created_at', 'updated_at')
    inlines = [FeedbackDocAttachInline]


@admin.register(FeedbackDocAttach)
class FeedbackDocAttachAdmin(admin.ModelAdmin):
    list_display = ('feedback_doc_attach_id', 'feedback', 'doc_attach_name', 'created_at', 'updated_at')
    list_filter = ('feedback',)
    search_fields = ('doc_attach_name',)
    readonly_fields = ('created_at', 'updated_at')
