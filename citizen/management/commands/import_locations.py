import json
import os
from django.core.management.base import BaseCommand
from django.conf import settings
from citizen.models import Province, District, Commune, Village

class Command(BaseCommand):
    help = 'Import location data (Province, District, Commune) from JSON datasource using NIS Codes'

    def handle(self, *args, **options):
        file_path = os.path.join(settings.BASE_DIR, 'static/datasource/data-Dr22vH_4.json')
        
        if not os.path.exists(file_path):
            self.stdout.write(self.style.ERROR(f'File not found: {file_path}'))
            return

        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error reading JSON: {str(e)}'))
            return

        self.stdout.write(self.style.SUCCESS(f'Successfully loaded {len(data)} records'))

        # Dictionaries to store mapping between NIS Code (int) and DB objects
        provinces = {}
        districts = {}
        communes = {}
        
        # Helper to parse code
        def get_code(record):
            try:
                return int(record[3])
            except (ValueError, IndexError):
                return 0

        # Sort by code to ensure parents usually come before children
        # e.g., 10000 before 10200 before 10201
        sorted_data = sorted(data, key=get_code)

        count_prov = 0
        count_dist = 0
        count_com = 0
        
        for item in sorted_data:
            try:
                code_str = item[3].strip()
                if not code_str:
                    continue
                code = int(code_str)
            except (ValueError, IndexError):
                self.stdout.write(self.style.WARNING(f'Skipping invalid row: {item}'))
                continue

            name_kh = item[1].strip()
            # name_en = item[2].strip() # Available if needed later

            if code % 10000 == 0:
                # Province (Ends in 0000)
                # Example: 10000, 20000, 120000
                prov, created = Province.objects.get_or_create(
                    province_name=name_kh,
                    defaults={'province_name': name_kh}
                )
                provinces[code] = prov
                if created:
                    count_prov += 1
            
            elif code % 100 == 0:
                # District (Ends in 00, but not 0000)
                # Example: 10200, 21000
                # Parent Province Code: Round down to nearest 10000
                parent_code = (code // 10000) * 10000
                
                if parent_code in provinces:
                    dist, created = District.objects.get_or_create(
                        district_name=name_kh,
                        province=provinces[parent_code],
                        defaults={'district_name': name_kh}
                    )
                    districts[code] = dist
                    if created:
                        count_dist += 1
                else:
                    self.stdout.write(self.style.WARNING(f'Province {parent_code} not found for District {code} ({name_kh})'))

            else:
                # Commune (Ends in something else)
                # Example: 10201
                # Parent District Code: Round down to nearest 100
                parent_code = (code // 100) * 100
                
                if parent_code in districts:
                    com, created = Commune.objects.get_or_create(
                        commune_name=name_kh,
                        district=districts[parent_code],
                        defaults={'commune_name': name_kh}
                    )
                    communes[code] = com
                    if created:
                        count_com += 1
                else:
                    self.stdout.write(self.style.WARNING(f'District {parent_code} not found for Commune {code} ({name_kh})'))

        self.stdout.write(self.style.SUCCESS(f'Import Summary:'))
        self.stdout.write(self.style.SUCCESS(f'  - Provinces: {count_prov} created / {Province.objects.count()} total'))
        self.stdout.write(self.style.SUCCESS(f'  - Districts: {count_dist} created / {District.objects.count()} total'))
        self.stdout.write(self.style.SUCCESS(f'  - Communes:  {count_com} created / {Commune.objects.count()} total'))
