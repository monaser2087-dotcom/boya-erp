"""Custom fields added to standard ERPNext / HRMS doctypes.

Labels are in English; Arabic comes from boya_erp/translations/ar.csv.
"""

PAINT_STAGES = "\nPremix\nGrinding\nLet-down\nTinting\nFilling"


def get_custom_fields():
	return {
		"Item": [
			{
				"fieldname": "paint_section",
				"label": "Paint Details",
				"fieldtype": "Section Break",
				"insert_after": "description",
				"collapsible": 1,
			},
			{
				"fieldname": "density_g_ml",
				"label": "Density (g/ml)",
				"fieldtype": "Float",
				"precision": "3",
				"insert_after": "paint_section",
				"description": "Used to convert kg to litres.",
			},
			{
				"fieldname": "is_hazardous",
				"label": "Hazardous Material",
				"fieldtype": "Check",
				"insert_after": "density_g_ml",
			},
			{
				"fieldname": "paint_column_break",
				"fieldtype": "Column Break",
				"insert_after": "is_hazardous",
			},
			{
				"fieldname": "un_number",
				"label": "UN Number",
				"fieldtype": "Data",
				"insert_after": "paint_column_break",
				"depends_on": "eval:doc.is_hazardous",
			},
			{
				"fieldname": "adr_class",
				"label": "ADR Class",
				"fieldtype": "Data",
				"insert_after": "un_number",
				"depends_on": "eval:doc.is_hazardous",
			},
			{
				"fieldname": "sds_file",
				"label": "Safety Data Sheet (SDS)",
				"fieldtype": "Attach",
				"insert_after": "adr_class",
			},
		],
		"BOM": [
			{
				"fieldname": "formula_section",
				"label": "Formula",
				"fieldtype": "Section Break",
				"insert_after": "quantity",
			},
			{
				"fieldname": "formula_version",
				"label": "Formula Version",
				"fieldtype": "Data",
				"insert_after": "formula_section",
				"in_list_view": 1,
				"description": "For example v1, v2.",
			},
			{
				"fieldname": "formula_approved",
				"label": "Formula Approved",
				"fieldtype": "Check",
				"insert_after": "formula_version",
				"in_list_view": 1,
				"allow_on_submit": 1,
			},
			{
				"fieldname": "formula_column_break",
				"fieldtype": "Column Break",
				"insert_after": "formula_approved",
			},
			{
				"fieldname": "formula_approved_by",
				"label": "Approved By",
				"fieldtype": "Link",
				"options": "User",
				"read_only": 1,
				"allow_on_submit": 1,
				"insert_after": "formula_column_break",
			},
			{
				"fieldname": "formula_approved_on",
				"label": "Approved On",
				"fieldtype": "Datetime",
				"read_only": 1,
				"allow_on_submit": 1,
				"insert_after": "formula_approved_by",
			},
		],
		"BOM Item": [
			{
				"fieldname": "paint_stage",
				"label": "Stage",
				"fieldtype": "Select",
				"options": PAINT_STAGES,
				"insert_after": "item_name",
				"in_list_view": 1,
				"columns": 1,
			},
		],
		"Workstation": [
			{
				"fieldname": "is_mixing_tank",
				"label": "Mixing Tank",
				"fieldtype": "Check",
				"insert_after": "workstation_name",
			},
			{
				"fieldname": "tank_capacity",
				"label": "Tank Capacity",
				"fieldtype": "Float",
				"insert_after": "is_mixing_tank",
				"depends_on": "eval:doc.is_mixing_tank",
			},
			{
				"fieldname": "tank_capacity_uom",
				"label": "Capacity UOM",
				"fieldtype": "Link",
				"options": "UOM",
				"insert_after": "tank_capacity",
				"depends_on": "eval:doc.is_mixing_tank",
			},
		],
		"Employee": [
			{
				"fieldname": "qualified_machines",
				"label": "Qualified Machines",
				"fieldtype": "Small Text",
				"insert_after": "designation",
				"description": "Tanks and machines this employee is trained to operate.",
			},
		],
	}
