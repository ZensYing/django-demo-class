from django.db import models
from citizen.models import Person


# =====================================================
# OCCUPATION MANAGEMENT
# =====================================================

class OccupationType(models.Model):
    """ប្រភេទមុខរបរ"""
    occupation_type_id = models.AutoField(primary_key=True)
    occupation_type_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_occupation_type'

    def __str__(self):
        return self.occupation_type_name


class Profit(models.Model):
    """ប្រាក់ចំណូល"""
    profit_id = models.AutoField(primary_key=True)
    profit_name = models.CharField(max_length=100, verbose_name='ចន្លោះប្រាក់ចំណូល')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_profit'

    def __str__(self):
        return self.profit_name


class OccupationNameType(models.Model):
    """ឈ្មោះប្រភេទមុខរបរ"""
    occupation_name_type_id = models.AutoField(primary_key=True)
    occupation_name_type = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_occupation_name_type'

    def __str__(self):
        return self.occupation_name_type


class Occupation(models.Model):
    """មុខរបរ"""
    occupation_id = models.AutoField(primary_key=True)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='occupations')
    occupation_type = models.ForeignKey(OccupationType, on_delete=models.SET_NULL, null=True)
    occupation_name_type = models.ForeignKey(OccupationNameType, on_delete=models.SET_NULL, null=True)
    profit = models.ForeignKey(Profit, on_delete=models.SET_NULL, null=True)
    doc_attach = models.FileField(upload_to='occupations/documents/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'tbl_occupation'

    def __str__(self):
        return f"{self.person.name_kh} - {self.occupation_type.occupation_type_name if self.occupation_type else ''}"
