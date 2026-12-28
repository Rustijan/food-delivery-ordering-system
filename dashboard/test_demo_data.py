import shutil
import tempfile
from io import StringIO

from django.core.management import call_command
from django.test import TestCase, override_settings

from accounts.models import User
from orders.models import Order


class PopulateDemoDataTests(TestCase):
    def test_works_on_an_empty_database_and_can_run_twice(self):
        # Seeding copies photos into MEDIA_ROOT; keep them out of the real media folder.
        media = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, media, ignore_errors=True)
        with override_settings(MEDIA_ROOT=media):
            call_command("populate_demo_data", stdout=StringIO())
            call_command("populate_demo_data", stdout=StringIO())

        self.assertEqual(Order.objects.count(), 3)
        for username in ("owner_marco", "courier_alex", "customer_emily"):
            self.assertTrue(User.objects.get(username=username).check_password("pass1234"))
