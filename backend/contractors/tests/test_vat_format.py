from django.test import SimpleTestCase

from contractors.vat_format import VatFormatError, split_vat_id


class SplitVatIdTests(SimpleTestCase):
    def test_splits_country_and_number(self):
        self.assertEqual(split_vat_id("DE123456789"), ("DE", "123456789"))

    def test_removes_spaces_dots_and_dashes(self):
        self.assertEqual(split_vat_id(" at u-123.456 78 "), ("AT", "U12345678"))

    def test_greece_uses_el(self):
        self.assertEqual(split_vat_id("GR123456789"), ("EL", "123456789"))

    def test_switzerland_is_rejected(self):
        with self.assertRaisesMessage(VatFormatError, "Switzerland"):
            split_vat_id("CHE-123.456.789")

    def test_unknown_country(self):
        with self.assertRaises(VatFormatError):
            split_vat_id("US123456789")

    def test_too_short(self):
        with self.assertRaises(VatFormatError):
            split_vat_id("DE1")

    def test_invalid_characters(self):
        with self.assertRaises(VatFormatError):
            split_vat_id("DE12345<script>")
