"""Cookie domain settings."""

import unittest

from main.settings import _cookie_domains


class CookieDomainSettingsTests(unittest.TestCase):
    def test_subdomain_defaults_to_parent_domain(self):
        session_domain, csrf_domain = _cookie_domains("https://adventures.example.com")

        self.assertEqual(session_domain, ".example.com")
        self.assertEqual(csrf_domain, ".example.com")

    def test_session_cookie_domain_can_be_overridden(self):
        session_domain, csrf_domain = _cookie_domains(
            "https://adventures.example.com",
            session_cookie_domain="",
        )

        self.assertIsNone(session_domain)
        self.assertIsNone(csrf_domain)

    def test_csrf_cookie_domain_can_be_overridden_separately(self):
        session_domain, csrf_domain = _cookie_domains(
            "https://adventures.example.com",
            session_cookie_domain=".example.com",
            csrf_cookie_domain="",
        )

        self.assertEqual(session_domain, ".example.com")
        self.assertIsNone(csrf_domain)
