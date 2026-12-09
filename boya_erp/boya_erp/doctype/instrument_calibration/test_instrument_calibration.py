import frappe
from frappe.tests.utils import FrappeTestCase
from frappe.utils import getdate

from boya_erp.boya_erp.doctype.instrument_calibration.instrument_calibration import (
	get_overdue_instruments,
)


class TestInstrumentCalibration(FrappeTestCase):
	def test_next_due_date_follows_interval(self):
		doc = frappe.get_doc(
			{
				"doctype": "Instrument Calibration",
				"instrument_name": "Viscometer",
				"instrument_code": "VIS-01",
				"calibration_date": "2026-01-15",
				"interval_months": 6,
				"result": "Pass",
			}
		).insert()
		self.assertEqual(getdate(doc.next_due_date), getdate("2026-07-15"))
		self.assertIn("VIS-01", [r.instrument_code for r in get_overdue_instruments()])
