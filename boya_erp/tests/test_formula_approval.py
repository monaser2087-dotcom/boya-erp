import frappe
from frappe.tests.utils import FrappeTestCase

from boya_erp.overrides.formula import FORMULA_MANAGER_ROLE


def _make_item(code, group, is_stock=1):
	if not frappe.db.exists("Item", code):
		frappe.get_doc(
			{
				"doctype": "Item",
				"item_code": code,
				"item_name": code,
				"item_group": group,
				"stock_uom": "Kg",
				"is_stock_item": is_stock,
			}
		).insert()
	return code


def _make_bom(approved=0):
	company = frappe.get_all("Company", limit=1, pluck="name")[0]
	product = _make_item("TEST-BASE-WHITE", "Semi-finished Paint")
	pigment = _make_item("TEST-TIO2", "Pigment")
	bom = frappe.get_doc(
		{
			"doctype": "BOM",
			"item": product,
			"company": company,
			"quantity": 100,
			"formula_version": "v1",
			"formula_approved": approved,
			"items": [{"item_code": pigment, "qty": 22.5, "rate": 2, "paint_stage": "Grinding"}],
		}
	)
	bom.insert()
	return bom


TEST_USER = "formula.tester@example.com"


def _make_test_user():
	# Administrator always has every role, so role checks need an ordinary user.
	if not frappe.db.exists("User", TEST_USER):
		frappe.get_doc(
			{"doctype": "User", "email": TEST_USER, "first_name": "Formula", "send_welcome_email": 0}
		).insert(ignore_permissions=True)
	user = frappe.get_doc("User", TEST_USER)
	user.remove_roles(FORMULA_MANAGER_ROLE)
	user.add_roles("Manufacturing Manager", "Stock User")
	return user


class TestFormulaApproval(FrappeTestCase):
	def setUp(self):
		frappe.set_user("Administrator")
		_make_item("TEST-BASE-WHITE", "Semi-finished Paint")
		_make_item("TEST-TIO2", "Pigment")
		self.user = _make_test_user()

	def tearDown(self):
		frappe.set_user("Administrator")

	def test_approval_needs_formula_manager_role(self):
		frappe.set_user(TEST_USER)
		self.assertRaises(frappe.ValidationError, _make_bom, approved=1)

	def test_approval_records_who_and_when(self):
		self.user.add_roles(FORMULA_MANAGER_ROLE)
		frappe.set_user(TEST_USER)
		bom = _make_bom(approved=1)
		self.assertEqual(bom.formula_approved_by, TEST_USER)
		self.assertIsNotNone(bom.formula_approved_on)
		self.assertEqual(bom.items[0].paint_stage, "Grinding")

	def test_work_order_rejects_unapproved_formula(self):
		bom = _make_bom(approved=0)
		bom.submit()
		company = frappe.get_all("Company", limit=1, pluck="name")[0]
		wo = frappe.get_doc(
			{
				"doctype": "Work Order",
				"production_item": bom.item,
				"bom_no": bom.name,
				"qty": 100,
				"company": company,
				"skip_transfer": 1,
				"fg_warehouse": frappe.db.get_value("Warehouse", {"company": company, "is_group": 0}),
				"wip_warehouse": frappe.db.get_value("Warehouse", {"company": company, "is_group": 0}),
			}
		)
		self.assertRaises(frappe.ValidationError, wo.insert)
