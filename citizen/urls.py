from django.urls import path
from . import views

app_name = 'citizen'

urlpatterns = [
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    path('api/dashboard-data/', views.dashboard_data, name='dashboard_data'),
    path('analytics/', views.analytics, name='analytics'),
    path('api/analytics-data/', views.analytics_data, name='analytics_data'),
    
    # Person (Citizens)
    path('persons/', views.person_list, name='person_list'),
    path('persons/create/', views.person_create, name='person_create'),
    path('persons/<int:pk>/', views.person_detail, name='person_detail'),
    path('persons/<int:pk>/edit/', views.person_edit, name='person_edit'),
    path('persons/<int:pk>/delete/', views.person_delete, name='person_delete'),
    
    # Person Types
    path('person-types/', views.person_type_list, name='person_type_list'),
    path('person-types/create/', views.person_type_create, name='person_type_create'),
    path('person-types/<int:pk>/edit/', views.person_type_edit, name='person_type_edit'),
    path('person-types/<int:pk>/delete/', views.person_type_delete, name='person_type_delete'),
    
    # Nationalities
    path('nationalities/', views.nationality_list, name='nationality_list'),
    path('nationalities/create/', views.nationality_create, name='nationality_create'),
    path('nationalities/<int:pk>/edit/', views.nationality_edit, name='nationality_edit'),
    path('nationalities/<int:pk>/delete/', views.nationality_delete, name='nationality_delete'),
    
    # Provinces
    path('provinces/', views.province_list, name='province_list'),
    path('provinces/create/', views.province_create, name='province_create'),
    path('provinces/<int:pk>/edit/', views.province_edit, name='province_edit'),
    path('provinces/<int:pk>/delete/', views.province_delete, name='province_delete'),
    
    # Districts
    path('districts/', views.district_list, name='district_list'),
    path('districts/create/', views.district_create, name='district_create'),
    path('districts/<int:pk>/edit/', views.district_edit, name='district_edit'),
    path('districts/<int:pk>/delete/', views.district_delete, name='district_delete'),
    
    # Communes
    path('communes/', views.commune_list, name='commune_list'),
    path('communes/create/', views.commune_create, name='commune_create'),
    path('communes/<int:pk>/edit/', views.commune_edit, name='commune_edit'),
    path('communes/<int:pk>/delete/', views.commune_delete, name='commune_delete'),
    
    # Villages
    path('villages/', views.village_list, name='village_list'),
    path('villages/create/', views.village_create, name='village_create'),
    path('villages/<int:pk>/edit/', views.village_edit, name='village_edit'),
    path('villages/<int:pk>/delete/', views.village_delete, name='village_delete'),
    
    # Address Types
    path('address-types/', views.address_type_list, name='address_type_list'),
    path('address-types/create/', views.address_type_create, name='address_type_create'),
    path('address-types/<int:pk>/edit/', views.address_type_edit, name='address_type_edit'),
    path('address-types/<int:pk>/delete/', views.address_type_delete, name='address_type_delete'),
    
    # Document Attach Types
    path('document-types/', views.document_attach_type_list, name='document_attach_type_list'),
    path('document-types/create/', views.document_attach_type_create, name='document_attach_type_create'),
    path('document-types/<int:pk>/edit/', views.document_attach_type_edit, name='document_attach_type_edit'),
    path('document-types/<int:pk>/delete/', views.document_attach_type_delete, name='document_attach_type_delete'),
    
    # Family Types
    path('family-types/', views.family_type_list, name='family_type_list'),
    path('family-types/create/', views.family_type_create, name='family_type_create'),
    path('family-types/<int:pk>/edit/', views.family_type_edit, name='family_type_edit'),
    path('family-types/<int:pk>/delete/', views.family_type_delete, name='family_type_delete'),
    
    # Education Types
    path('education-types/', views.edu_type_list, name='edu_type_list'),
    path('education-types/create/', views.edu_type_create, name='edu_type_create'),
    path('education-types/<int:pk>/edit/', views.edu_type_edit, name='edu_type_edit'),
    path('education-types/<int:pk>/delete/', views.edu_type_delete, name='edu_type_delete'),
    
    # Work Types
    path('work-types/', views.work_type_list, name='work_type_list'),
    path('work-types/create/', views.work_type_create, name='work_type_create'),
    path('work-types/<int:pk>/edit/', views.work_type_edit, name='work_type_edit'),
    path('work-types/<int:pk>/delete/', views.work_type_delete, name='work_type_delete'),
    
    # Equipment Types
    path('equipment-types/', views.equipment_type_list, name='equipment_type_list'),
    path('equipment-types/create/', views.equipment_type_create, name='equipment_type_create'),
    path('equipment-types/<int:pk>/edit/', views.equipment_type_edit, name='equipment_type_edit'),
    path('equipment-types/<int:pk>/delete/', views.equipment_type_delete, name='equipment_type_delete'),
    
    # Property Types
    path('property-types/', views.property_type_list, name='property_type_list'),
    path('property-types/create/', views.property_type_create, name='property_type_create'),
    path('property-types/<int:pk>/edit/', views.property_type_edit, name='property_type_edit'),
    path('property-types/<int:pk>/delete/', views.property_type_delete, name='property_type_delete'),
    
    # AJAX endpoints for cascading dropdowns
    path('api/districts/<int:province_id>/', views.get_districts, name='get_districts'),
    path('api/communes/<int:district_id>/', views.get_communes, name='get_communes'),
    path('api/villages/<int:commune_id>/', views.get_villages, name='get_villages'),
    
    # AJAX for Cascade Dropdowns (Query Param based)
    path('ajax/load-districts/', views.load_districts, name='ajax_load_districts'),
    path('ajax/load-communes/', views.load_communes, name='ajax_load_communes'),
    path('ajax/load-villages/', views.load_villages, name='ajax_load_villages'),

    # Quick Add APIs
    path('api/quick-add/person-type/', views.quick_add_person_type, name='quick_add_person_type'),
    path('api/quick-add/nationality/', views.quick_add_nationality, name='quick_add_nationality'),
    path('api/quick-add/occupation-type/', views.quick_add_occupation_type, name='quick_add_occupation_type'),
    path('api/quick-add/occupation-name-type/', views.quick_add_occupation_name_type, name='quick_add_occupation_name_type'),
    path('api/quick-add/profit/', views.quick_add_profit, name='quick_add_profit'),
    
    # Random Population Generator
    path('generate-population/', views.generate_population_page, name='generate_population'),
    path('api/generate-population/', views.generate_population_ajax, name='generate_population_ajax'),
    
    # Search
    path('api/search-persons/', views.search_persons, name='search_persons'),
]
