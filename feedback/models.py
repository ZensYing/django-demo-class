from django.db import models
import os


class FeedbackType(models.Model):
    """
    TblFeedbackType - Stores types/categories of feedback
    """
    feedback_type_id = models.AutoField(primary_key=True, db_column='FeedbackTypeID')
    name = models.CharField(max_length=255, db_column='Name')
    created_at = models.DateTimeField(auto_now_add=True, db_column='Created_at')
    updated_at = models.DateTimeField(auto_now=True, db_column='Updated_at')

    class Meta:
        db_table = 'TblFeedbackType'
        verbose_name = 'Feedback Type'
        verbose_name_plural = 'Feedback Types'
        ordering = ['-created_at']

    def __str__(self):
        return self.name


class Feedback(models.Model):
    """
    TblFeedback - Stores feedback entries
    """
    feedback_id = models.AutoField(primary_key=True, db_column='FeedbackID')
    feedback_type = models.ForeignKey(
        FeedbackType, 
        on_delete=models.CASCADE, 
        related_name='feedbacks',
        db_column='FeedbackTypeID'
    )
    description = models.TextField(db_column='Description')
    created_at = models.DateTimeField(auto_now_add=True, db_column='Created_at')
    updated_at = models.DateTimeField(auto_now=True, db_column='Updated_at')

    class Meta:
        db_table = 'TblFeedback'
        verbose_name = 'Feedback'
        verbose_name_plural = 'Feedbacks'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.feedback_type.name} - {self.description[:50]}..."


def feedback_attachment_path(instance, filename):
    """Generate file path for feedback attachments"""
    return f'feedback_attachments/{instance.feedback.feedback_id}/{filename}'


class FeedbackDocAttach(models.Model):
    """
    TblFeedbackDocAttach - Stores document attachments for feedback
    """
    feedback_doc_attach_id = models.AutoField(primary_key=True, db_column='FeedbackDocAttachID')
    feedback = models.ForeignKey(
        Feedback, 
        on_delete=models.CASCADE, 
        related_name='attachments',
        db_column='FeedbackID'
    )
    doc_attach_name = models.CharField(max_length=255, db_column='DocAttachName')
    doc_attach = models.FileField(upload_to=feedback_attachment_path, db_column='DocAttach')
    created_at = models.DateTimeField(auto_now_add=True, db_column='Created_at')
    updated_at = models.DateTimeField(auto_now=True, db_column='Updated_at')

    class Meta:
        db_table = 'TblFeedbackDocAttach'
        verbose_name = 'Feedback Document Attachment'
        verbose_name_plural = 'Feedback Document Attachments'
        ordering = ['-created_at']

    def __str__(self):
        return self.doc_attach_name

    def filename(self):
        return os.path.basename(self.doc_attach.name)
