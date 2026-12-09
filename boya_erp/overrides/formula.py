"""Formula (BOM) approval rules.

In a paint factory the BOM is the formula. A formula version must be approved
by the lab / R&D before production can use it.
"""

import frappe
from frappe import _
from frappe.utils import now_datetime

FORMULA_MANAGER_ROLE = "Paint Formula Manager"


def validate_bom(doc, method=None):
	before = doc.get_doc_before_save()
	was_approved = bool(before and before.get("formula_approved"))

	if doc.get("formula_approved") and not was_approved:
		if FORMULA_MANAGER_ROLE not in frappe.get_roles():
			frappe.throw(
				_("Only users with the role {0} can approve a formula.").format(_(FORMULA_MANAGER_ROLE))
			)
		doc.formula_approved_by = frappe.session.user
		doc.formula_approved_on = now_datetime()

	if not doc.get("formula_approved"):
		doc.formula_approved_by = None
		doc.formula_approved_on = None


def validate_work_order(doc, method=None):
	if not doc.bom_no:
		return
	if not frappe.db.get_value("BOM", doc.bom_no, "formula_approved"):
		frappe.throw(
			_("Formula {0} is not approved. A work order can only use an approved formula.").format(
				frappe.bold(doc.bom_no)
			)
		)
