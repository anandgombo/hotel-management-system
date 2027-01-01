from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase

from . import entities, models


class BaseAppTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user("tester", password="pw-12345")
        call_command("seed_demo")

    def login(self):
        self.client.force_login(self.user)

    def test_healthz_is_public(self):
        response = self.client.get("/healthz/")
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"status": "ok"})

    def test_dashboard_requires_login(self):
        response = self.client.get("/")
        self.assertRedirects(response, "/login/?next=/")

    def test_demo_login_works(self):
        self.assertTrue(self.client.login(username="demo", password="Demo@2026"))
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_seed_creates_data_for_every_module(self):
        for ent in entities.ENTITIES:
            with self.subTest(ent=ent["slug"]):
                self.assertGreater(getattr(models, ent["model"]).objects.count(), 0)

    def test_seed_is_idempotent(self):
        before = {e["slug"]: getattr(models, e["model"]).objects.count() for e in entities.ENTITIES}
        call_command("seed_demo")
        after = {e["slug"]: getattr(models, e["model"]).objects.count() for e in entities.ENTITIES}
        self.assertEqual(before, after)

    def test_module_list_pages_render(self):
        self.login()
        for ent in entities.ENTITIES:
            with self.subTest(ent=ent["slug"]):
                response = self.client.get("/" + ent["slug"] + "/")
                self.assertEqual(response.status_code, 200)

    def test_module_create_forms_render(self):
        self.login()
        for ent in entities.ENTITIES:
            with self.subTest(ent=ent["slug"]):
                response = self.client.get("/" + ent["slug"] + "/new/")
                self.assertEqual(response.status_code, 200)
