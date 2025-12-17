from django.test import TestCase
from datetime import date, timedelta
from .forms import BookingDatesForm

class BookingDatesFormTest(TestCase):

    def setUp(self):
        self.today = date.today()
        self.tomorrow = self.today + timedelta(days=1)
        self.day_after = self.today + timedelta(days=2)

    def test_valid_dates(self):
        form_data = {
            'checkin': self.today,
            'checkout': self.tomorrow
        }
        form = BookingDatesForm(data=form_data)
        self.assertTrue(form.is_valid())

    def test_checkin_in_past(self):
        yesterday = self.today - timedelta(days=1)
        form_data = {
            'checkin': yesterday,
            'checkout': self.tomorrow
        }
        form = BookingDatesForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn("La fecha de entrada no puede ser anterior a hoy.", form.non_field_errors())

    def test_checkout_before_checkin(self):
        form_data = {
            'checkin': self.tomorrow,
            'checkout': self.today
        }
        form = BookingDatesForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn("La fecha de salida debe ser posterior a la fecha de entrada.", form.non_field_errors())

    def test_checkout_equals_checkin(self):
        form_data = {
            'checkin': self.tomorrow,
            'checkout': self.tomorrow
        }
        form = BookingDatesForm(data=form_data)
        self.assertFalse(form.is_valid())
        self.assertIn("La fecha de salida debe ser posterior a la fecha de entrada.", form.non_field_errors())
