"""Optional demo data so the whole system can be tried straight away.

    python manage.py seed_demo

Creates Hargeisa districts/towns, water sources, three demo accounts, one
meter with readings, bills, a payment and a report. Safe to run twice.
The project itself ships with an empty database; use this only for demos.
"""
import datetime
from decimal import Decimal

from django.contrib.auth.models import User
from django.core.management.base import BaseCommand
from django.db import transaction

from biyoraad.accounts.models import Profile
from biyoraad.billing.models import Bill, Meter, Payment, WaterUsage
from biyoraad.locations.models import District, Region, Town
from biyoraad.reports.models import Report
from biyoraad.water_sources.models import WaterSource

PLACES = [
    ('Maroodi Jeex', '26 June', '26 June', '9.565000', '44.077000'),
    ('Maroodi Jeex', 'Ahmed Dhagax', 'Ahmed Dhagax', '9.560000', '44.060000'),
    ('Maroodi Jeex', 'Gacan Libaax', 'Gacan Libaax', '9.544000', '44.042000'),
    ('Maroodi Jeex', 'Ibraahin Koodbuur', 'Ibraahin Koodbuur', '9.558000', '44.052000'),
    ('Maroodi Jeex', '31 May', '31 May', '9.575000', '44.040000'),
    ('Maroodi Jeex', 'Macalin Haaruun', 'Macalin Haaruun', '9.556000', '44.071000'),
    ('Maroodi Jeex', 'Mohamed Mooge', 'Mohamed Mooge', '9.569000', '44.098000'),
    ('Maroodi Jeex', 'Mohamoud Haybe', 'Mohamoud Haybe', '9.552000', '44.085000'),
]
SOURCES = [
    ('26 June Borehole', 'borehole', '26 June', 'available'),
    ('Gacan Libaax Public Well', 'well', 'Gacan Libaax', 'available'),
    ('Mohamed Mooge Public Well', 'well', 'Mohamed Mooge', 'low'),
    ('Macalin Haaruun Borehole', 'borehole', 'Macalin Haaruun', 'under_maintenance'),
]
DEMO_PASSWORD = 'Demo12345!'


class Command(BaseCommand):
    help = 'Load optional demo data (Hargeisa and its districts).'

    @transaction.atomic
    def handle(self, *args, **options):
        towns = {}
        for region_name, district_name, town_name, lat, lng in PLACES:
            region, _ = Region.objects.get_or_create(name=region_name)
            district, _ = District.objects.get_or_create(
                name=district_name, region=region)
            town, _ = Town.objects.get_or_create(
                name=town_name, district=district)
            towns[town_name] = (region, district, town, lat, lng)

        sources = {}
        for name, kind, town_name, availability in SOURCES:
            region, district, town, lat, lng = towns[town_name]
            sources[name], _ = WaterSource.objects.get_or_create(
                name=name,
                defaults=dict(
                    source_type=kind, region=region, district=district,
                    town=town, latitude=Decimal(lat), longitude=Decimal(lng),
                    availability_status=availability,
                ),
            )

        def user(username, role, **extra):
            account, created = User.objects.get_or_create(
                username=username, defaults=extra)
            if created:
                account.set_password(DEMO_PASSWORD)
                account.save()
            Profile.objects.get_or_create(user=account, defaults={'role': role})
            return account

        admin = user('admin', 'administrator', is_staff=True,
                     is_superuser=True, first_name='Demo', last_name='Admin')
        officer = user('officer', 'water_officer',
                       first_name='Demo', last_name='Officer')
        member = user('member', 'community_member',
                      first_name='Demo', last_name='Member')

        meter, _ = Meter.objects.get_or_create(
            meter_number='MTR-001',
            defaults=dict(
                customer=member,
                water_source=sources['26 June Borehole'],
                installed_date=datetime.date(2026, 1, 1),
            ),
        )
        if not meter.usages.exists():
            for month, (prev, cur) in enumerate([(0, 12), (12, 30)], start=10):
                usage = WaterUsage.objects.create(
                    meter=meter, reading_date=datetime.date(2026, month, 1),
                    previous_reading=prev, current_reading=cur,
                    recorded_by=officer,
                )
                Bill.objects.create(
                    customer=member, usage=usage,
                    amount=Bill.calculate_amount(usage),
                    due_date=datetime.date(2026, month, 28),
                )
            first = Bill.objects.order_by('id').first()
            Payment.objects.create(bill=first, amount=first.amount,
                                   method='evc', reference='EVC-DEMO-1',
                                   received_by=officer)
            Bill.objects.exclude(status='paid').first().refresh_status()

        if not Report.objects.exists():
            Report.objects.create(
                title='Low water pressure', report_type='water_shortage',
                description='Water is very weak in the morning.',
                location=towns['Mohamed Mooge'][2],
                water_source=sources['Mohamed Mooge Public Well'],
                submitted_by=member,
            )
        self.stdout.write(self.style.SUCCESS(
            f'Demo data ready. Accounts: admin / officer / member, '
            f'password {DEMO_PASSWORD}  (change before any real use)'))
