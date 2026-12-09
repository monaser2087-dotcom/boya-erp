app_name = "boya_erp"
app_title = "Boya ERP"
app_publisher = "Boya ERP"
app_description = "Paint factory customizations for ERPNext"
app_email = "info@example.com"
app_license = "mit"

required_apps = ["erpnext", "hrms"]

# Runs once when the app is installed on a site: custom fields, item groups,
# quality parameters, currencies and languages.
after_install = "boya_erp.setup.install.after_install"

# Re-applies custom fields on every `bench migrate`, so changes here reach
# existing sites without a manual step.
after_migrate = "boya_erp.setup.install.after_migrate"

doc_events = {
	# A formula (BOM) records who approved it; only the formula manager role may approve.
	"BOM": {
		"validate": "boya_erp.overrides.formula.validate_bom",
	},
	# A work order may only use an approved formula.
	"Work Order": {
		"validate": "boya_erp.overrides.formula.validate_work_order",
	},
}
