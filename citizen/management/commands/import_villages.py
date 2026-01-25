import csv
import json
import os
from django.core.management.base import BaseCommand
from django.conf import settings
from citizen.models import Province, District, Commune, Village

class Command(BaseCommand):
    help = 'Import Villages from CSV using BULK CREATE for performance'

    def handle(self, *args, **options):
        # Paths
        json_path = os.path.join(settings.BASE_DIR, 'static/datasource/data-Dr22vH_4.json')
        csv_path = os.path.join(settings.BASE_DIR, 'static/datasource/CambodiaVillagesList2025.csv')

        if not os.path.exists(json_path) or not os.path.exists(csv_path):
            self.stdout.write(self.style.ERROR('Files missing.'))
            return

        # 1. Load JSON Dictionary (Code -> Name) for lookup
        self.stdout.write("Loading JSON definitions...")
        name_map = {}
        with open(json_path, 'r', encoding='utf-8') as f:
            jdata = json.load(f)
            for item in jdata:
                try:
                    c = int(item[3])
                    name_map[c] = item[1].strip()
                except: pass
        
        # 2. Pre-fetch ALL Communes to minimize DB hits
        self.stdout.write("Fetching existing Communes from DB...")
        communes_db = Commune.objects.select_related('district', 'district__province').all()
        # Map: (commune_name, district_name, province_name) -> Commune Object
        commune_lookup = {}
        for c in communes_db:
            key = (c.commune_name, c.district.district_name, c.district.province.province_name)
            commune_lookup[key] = c
            
        self.stdout.write(f"Loaded {len(commune_lookup)} Communes from DB.")

        # 3. Create Villages
        self.stdout.write("Preparing Villages...")
        
        # CLEAR EXISTING to avoid duplicates (Optional, but safer for re-run)
        Village.objects.all().delete()
        self.stdout.write("Cleared existing villages.")

        new_villages = []
        skipped = 0
        
        with open(csv_path, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    v_name = row['village_kh'].strip()
                    c_code_str = row['commune_code'].strip()
                    if not c_code_str: continue
                    
                    c_code = int(c_code_str)

                    # Resolve Names from JSON Map
                    c_name = name_map.get(c_code)
                    d_code = (c_code // 100) * 100
                    d_name = name_map.get(d_code)
                    p_code = (c_code // 10000) * 10000
                    p_name = name_map.get(p_code)

                    if not (c_name and d_name and p_name):
                        skipped += 1
                        continue

                    # Find Commune Object
                    key = (c_name, d_name, p_name)
                    commune = commune_lookup.get(key)
                    
                    if not commune:
                        skipped += 1
                        continue

                    new_villages.append(Village(
                        commune=commune,
                        village_name=v_name
                    ))

                except Exception:
                    skipped += 1

        self.stdout.write(f"Prepared {len(new_villages)} villages. Skipped {skipped}.")

        # 4. Bulk Insert
        if new_villages:
            self.stdout.write("Inserting into DB (Bulk)...")
            Village.objects.bulk_create(new_villages, batch_size=2000)
            self.stdout.write(self.style.SUCCESS(f"Successfully created {len(new_villages)} villages."))
        else:
            self.stdout.write("No villages to insert.")
