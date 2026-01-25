import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from citizen.models import (
    Person, PersonType, Nationality, Province, District, Commune, Village
)


# Khmer first names
FIRST_NAMES_MALE = [
    'សុខា', 'វុឌ្ឃី', 'រដ្ឋា', 'វិសាល', 'ពិសិដ្ឋ', 'សុភា', 'ដារ៉ា', 'ណារិទ្ធ', 'បូរិន', 'សុវណ្ណ',
    'ធារិទ្ធ', 'វិទ្យា', 'សុខេង', 'ចាន់ថន', 'សម្បត្តិ', 'រតនា', 'សុវត្ថិ', 'វិចិត្រ', 'សុភាព', 'ថៃ',
    'ចន្ទា', 'ស្រេង', 'រ៉េត', 'គឹមសៀ', 'សារុន', 'ពៅ', 'វិន', 'ដា', 'ផល្គុន', 'រ៉ន',
    'ឆេង', 'ចាន់តុលា', 'ប៊ុនថុន', 'វណ្ណ', 'សុខុម', 'សុផល', 'សុខឡេង', 'វាសនា', 'ពិទូ', 'ដានី',
]

FIRST_NAMES_FEMALE = [
    'សុគន្ធា', 'ស្រីពេជ្រ', 'សោភា', 'ចន្ទ្រា', 'នារី', 'មល្លិកា', 'បូផា', 'ចំរើន', 'រស្មី', 'សុភាព',
    'ស្រីមុំ', 'ស្រីឡៃ', 'សុខលី', 'រ៉ានី', 'ស្រីនាថ', 'មុនី', 'ស្រីពៅ', 'ចន្នី', 'រតនា', 'លក្ខិណា',
    'ស្រីណុច', 'សុចរិត', 'ស្រីនួន', 'សុខា', 'សុផានី', 'សុធី', 'រស្មី', 'សីហា', 'នីតា', 'ម៉ារីណា',
    'សុភាព', 'ស្រីលក់', 'សុជាតា', 'សុភា', 'ស្រីម៉ម', 'បៀ', 'សារី', 'សុផល', 'មុនីរត្ន៍', 'ស៊ីណា',
]

LAST_NAMES = [
    'សុខ', 'ចាន់', 'កែវ', 'ហ៊ុន', 'សម', 'ហេង', 'អ៊ុក', 'ណុប', 'វង់', 'ឈឿន',
    'ម៉េង', 'រស់', 'ឡុង', 'ខឹម', 'សែន', 'ប៊ុន', 'ទួន', 'ម៉ៅ', 'ភា', 'ប៉ែន',
    'អ៊ុំ', 'ណន', 'ចេក', org', 'សុន', 'សង', 'យឹម', 'ហួត', org', 'ឈួន',
    'សារ', 'ថៃ', 'ហ៊ាន', 'ចេង', org', 'អ៊ីវ', 'លី', 'ផន', 'អ៊ុន', 'ថុល',
]

ETHNICITIES = ['ខ្មែរ', 'ចិន', 'វៀតណាម', 'ចាម', 'ឡាវ', 'ថៃ', 'ភ្នង']
ETHNICITY_WEIGHTS = [85, 5, 4, 2, 2, 1, 1]

OCCUPATIONS = [
    'កសិករ', 'អ្នកលក់ដូរ', 'គ្រូបង្រៀន', 'មន្ត្រីរាជការ', 'កម្មករ', 'អ្នកជំនួញ',
    'អ្នកបើកបរ', 'វេជ្ជបណ្ឌិត', 'គិលានុបដ្ឋាក', 'វិស្វករ', 'មេធាវី', 'សិស្សនិស្សិត',
    'ជាងសំណង់', 'អ្នកនេសាទ', 'អ្នកថែសួន', 'អ្នកផ្សារ', 'អ្នកម៉ាស្សា', 'អ្នកធ្វើសក់',
]


class Command(BaseCommand):
    help = 'Generate random population data'

    def add_arguments(self, parser):
        parser.add_argument('count', type=int, help='Number of persons to generate')
        parser.add_argument('--province', type=int, help='Province ID to focus on (optional)')

    def handle(self, *args, **options):
        count = options['count']
        province_id = options.get('province')

        self.stdout.write(f'Generating {count} random persons...')

        # Get reference data
        person_types = list(PersonType.objects.all())
        nationalities = list(Nationality.objects.all())
        provinces = list(Province.objects.all())

        if province_id:
            provinces = [p for p in provinces if p.province_id == province_id]

        if not provinces:
            self.stdout.write(self.style.ERROR('No provinces found!'))
            return

        created = 0
        for i in range(count):
            try:
                person = self.generate_person(person_types, nationalities, provinces)
                person.save()
                created += 1
                if created % 100 == 0:
                    self.stdout.write(f'Created {created}/{count} persons...')
            except Exception as e:
                self.stdout.write(self.style.WARNING(f'Error creating person: {e}'))

        self.stdout.write(self.style.SUCCESS(f'Successfully created {created} persons!'))

    def generate_person(self, person_types, nationalities, provinces):
        sex = random.choice(['M', 'F'])
        
        # Generate name
        if sex == 'M':
            first_name = random.choice(FIRST_NAMES_MALE)
        else:
            first_name = random.choice(FIRST_NAMES_FEMALE)
        
        last_name = random.choice(LAST_NAMES)
        name_kh = f'{last_name} {first_name}'

        # Random date of birth (age 1-90)
        today = date.today()
        age_days = random.randint(365, 90 * 365)
        dob = today - timedelta(days=age_days)

        # Random place of birth
        province = random.choice(provinces)
        districts = list(District.objects.filter(province=province))
        district = random.choice(districts) if districts else None
        
        commune = None
        village = None
        if district:
            communes = list(Commune.objects.filter(district=district))
            commune = random.choice(communes) if communes else None
            if commune:
                villages = list(Village.objects.filter(commune=commune))
                village = random.choice(villages) if villages else None

        # Other random data
        person = Person(
            person_type=random.choice(person_types) if person_types else None,
            name_kh=name_kh,
            sex=sex,
            dob=dob,
            nationality=random.choice(nationalities) if nationalities else None,
            phone1=self.random_phone() if random.random() > 0.3 else '',
            phone2=self.random_phone() if random.random() > 0.8 else '',
            ethnicity=random.choices(ETHNICITIES, weights=ETHNICITY_WEIGHTS)[0],
            occupation=random.choice(OCCUPATIONS),
            marital_status=random.choice(['single', 'married', 'divorced', 'widowed']),
            pob_province=province,
            pob_district=district,
            pob_commune=commune,
            pob_village=village,
            is_registered_voter=random.random() > 0.3,
            residence_status=random.choice(['permanent', 'temporary']),
            is_id_poor=random.random() > 0.85,
            has_disability=random.random() > 0.95,
            has_criminal_record=random.random() > 0.98,
        )

        if person.is_id_poor:
            person.id_poor_level = random.choice(['១', '២'])
            person.id_poor_code = f'IDC-{random.randint(100000, 999999)}'

        return person

    def random_phone(self):
        prefixes = ['010', '011', '012', '015', '016', '017', '061', '069', '070', '071', '077', '078', '085', '086', '087', '088', '089', '092', '093', '095', '096', '097', '098', '099']
        return f'{random.choice(prefixes)}{random.randint(100000, 999999)}'
