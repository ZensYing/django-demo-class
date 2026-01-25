import csv
import json
import os
from django.core.management.base import BaseCommand
from django.conf import settings
from citizen.models import Province, District, Commune, Village

class Command(BaseCommand):
    help = 'Import Villages from CSV, linking to Communes via JSON Code mapping'

    def handle(self, *args, **options):
        # Paths
        json_path = os.path.join(settings.BASE_DIR, 'static/datasource/data-Dr22vH_4.json')
        csv_path = os.path.join(settings.BASE_DIR, 'static/datasource/CambodiaVillagesList2025.csv')

        if not os.path.exists(json_path):
            self.stdout.write(self.style.ERROR(f'JSON file missing: {json_path}'))
            return
        if not os.path.exists(csv_path):
            self.stdout.write(self.style.ERROR(f'CSV file missing: {csv_path}'))
            return

        # 1. Load JSON Map (Code -> Name)
        self.stdout.write("Loading JSON definitions...")
        name_map = {}
        with open(json_path, 'r', encoding='utf-8') as f:
            jdata = json.load(f)
            for item in jdata:
                try:
                    # item format: [id, name_kh, name_en, code, ...]
                    c = int(item[3])
                    name_map[c] = item[1].strip()
                except (ValueError, IndexError):
                    pass
        
        self.stdout.write(f"Loaded {len(name_map)} codes from JSON.")

        # 2. Import Villages
        self.stdout.write("Importing Villages...")
        
        # Cache for performance: {commune_code: CommuneObject}
        commune_cache = {}
        
        count = 0
        skipped = 0

        with open(csv_path, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            
            for row in reader:
                try:
                    v_name = row['village_kh'].strip()
                    c_code_str = row['commune_code'].strip()
                    if not c_code_str:
                        continue
                        
                    c_code = int(c_code_str)

                    if c_code not in commune_cache:
                        # Resolve Code to DB Object
                        c_name = name_map.get(c_code)
                        
                        # Parent District Code (Last 2 digits usually 00 for district itself, so commune // 100 * 100)
                        d_code = (c_code // 100) * 100
                        d_name = name_map.get(d_code)

                        # Parent Province Code
                        p_code = (c_code // 10000) * 10000
                        p_name = name_map.get(p_code)

                        if not (c_name and d_name and p_name):
                            # self.stdout.write(self.style.WARNING(f"Definitions missing for Commune {c_code}"))
                            skipped += 1
                            continue
                        
                        try:
                            commune_obj = Commune.objects.get(
                                commune_name=c_name,
                                district__district_name=d_name,
                                district__province__province_name=p_name
                            )
                            commune_cache[c_code] = commune_obj
                        
                        except Commune.DoesNotExist:
                            # self.stdout.write(self.style.WARNING(f"Commune DB not found: {c_name} in {d_name}, {p_name}"))
                            skipped += 1
                            continue
                        except Commune.MultipleObjectsReturned:
                             # Should not happen with hierarchy check
                             skipped += 1
                             continue

                    # Create Village
                    parent_commune = commune_cache[c_code]
                    Village.objects.get_or_create(
                        commune=parent_commune,
                        village_name=v_name,
                        defaults={'village_name': v_name}
                    )
                    
                    count += 1
                    if count % 2000 == 0:
                        self.stdout.write(f"Processed {count} villages...")

                except Exception as e:
                    self.stdout.write(self.style.ERROR(f"Error row: {e}"))
                    skipped += 1

        self.stdout.write(self.style.SUCCESS(f"Finished. Imported {count} villages. Skipped {skipped}."))
