import frappe
from frappe.tests.utils import FrappeTestCase

# Uses the site's own company and UOMs instead of ERPNext's generated test records.
test_ignore = ["Company", "Warehouse", "Work Order", "Batch", "UOM"]


def make_waste_record(**kwargs):
	company = frappe.get_all("Company", limit=1, pluck="name")[0]
	doc = frappe.get_doc(
		{
			"doctype": "Waste Record",
			"company": company,
			"posting_date": "2026-12-01",
			"waste_type": "Waste Solvent",
			"quantity": 40,
			"uom": "Kg",
		}
	)
	doc.update(kwargs)
	return doc


class TestWasteRecord(FrappeTestCase):
	def test_rejects_zero_quantity(self):
		self.assertRaises(frappe.ValidationError, make_waste_record(quantity=0).insert)

	def test_submit_requires_disposal_method(self):
		doc = make_waste_record().insert()
		self.assertRaises(frappe.ValidationError, doc.submit)
		doc.reload()
		doc.disposal_method = "Solvent Recovery"
		doc.save()
		doc.submit()
		self.assertEqual(doc.docstatus, 1)
