from django.contrib import admin
from .models import OccupationType, Profit, OccupationNameType, Occupation


@admin.register(OccupationType)
class OccupationTypeAdmin(admin.ModelAdmin):
    list_display = ('occupation_type_id', 'occupation_type_name', 'created_at')
    search_fields = ('occupation_type_name',)


@admin.register(Profit)
class ProfitAdmin(admin.ModelAdmin):
    list_display = ('profit_id', 'profit_name', 'created_at')
    search_fields = ('profit_name',)


@admin.register(OccupationNameType)
class OccupationNameTypeAdmin(admin.ModelAdmin):
    list_display = ('occupation_name_type_id', 'occupation_name_type', 'created_at')
    search_fields = ('occupation_name_type',)


@admin.register(Occupation)
class OccupationAdmin(admin.ModelAdmin):
    list_display = ('occupation_id', 'person', 'occupation_type', 'occupation_name_type', 'profit', 'created_at')
    search_fields = ('person__name_kh',)
    list_filter = ('occupation_type', 'occupation_name_type', 'profit')
