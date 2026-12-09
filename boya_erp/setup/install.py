"""One-time setup for a paint factory site. Every step is safe to run again."""

import frappe
from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

from boya_erp.overrides.formula import FORMULA_MANAGER_ROLE
from boya_erp.setup.custom_fields import get_custom_fields

# Parent group -> child groups
ITEM_GROUPS = {
	"Raw Material": ["Pigment", "Resin", "Solvent", "Filler", "Additive"],
	"Packaging": [],
	"Semi-finished Paint": [],
	"Finished Paint": ["Decorative Paint"],
}

# Paint quality parameters used on quality inspection templates (quality cards)
QUALITY_PARAMETERS = [
	"Viscosity",
	"Density",
	"Fineness of Grind",
	"Colour Difference (Delta E)",
	"Gloss (60 degrees)",
	"Solids Content",
	"pH",
	"Drying Time",
	"Hiding Power",
	"Appearance",
]

# Syria, export markets, and the usual trade currencies
CURRENCIES = ["SYP", "USD", "EUR", "SAR", "AED", "EGP"]

# Arabic and English are active now; Turkish stays enabled so it can be switched on per user later.
LANGUAGES = ["ar", "en", "tr"]

ROLES = [FORMULA_MANAGER_ROLE, "Paint Quality User", "Environment Officer"]


def after_install():
	setup_all()


def after_migrate():
	create_custom_fields(get_custom_fields(), update=True)


def setup_all():
	create_custom_fields(get_custom_fields(), update=True)
	create_roles()
	create_item_groups()
	create_quality_parameters()
	enable_records("Currency", CURRENCIES)
	enable_records("Language", LANGUAGES)
	frappe.db.commit()


def create_roles():
	for role in ROLES:
		if not frappe.db.exists("Role", role):
			frappe.get_doc({"doctype": "Role", "role_name": role, "desk_access": 1}).insert(
				ignore_permissions=True
			)


def create_item_groups():
	root = "All Item Groups"
	if not frappe.db.exists("Item Group", root):
		frappe.get_doc({"doctype": "Item Group", "item_group_name": root, "is_group": 1}).insert(
			ignore_permissions=True
		)
	for parent, children in ITEM_GROUPS.items():
		_ensure_item_group(parent, root, is_group=bool(children))
		for child in children:
			_ensure_item_group(child, parent, is_group=False)


def _ensure_item_group(name, parent, is_group):
	if frappe.db.exists("Item Group", name):
		if is_group and not frappe.db.get_value("Item Group", name, "is_group"):
			frappe.db.set_value("Item Group", name, "is_group", 1)
		return
	frappe.get_doc(
		{
			"doctype": "Item Group",
			"item_group_name": name,
			"parent_item_group": parent,
			"is_group": 1 if is_group else 0,
		}
	).insert(ignore_permissions=True)


def create_quality_parameters():
	for parameter in QUALITY_PARAMETERS:
		if not frappe.db.exists("Quality Inspection Parameter", parameter):
			frappe.get_doc({"doctype": "Quality Inspection Parameter", "parameter": parameter}).insert(
				ignore_permissions=True
			)


def enable_records(doctype, names):
	for name in names:
		if frappe.db.exists(doctype, name):
			frappe.db.set_value(doctype, name, "enabled", 1)
