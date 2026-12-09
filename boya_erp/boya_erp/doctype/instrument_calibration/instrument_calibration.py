import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import add_months, getdate, today


class InstrumentCalibration(Document):
	def validate(self):
		if not self.interval_months or self.interval_months < 1:
			frappe.throw(_("Calibration interval must be at least 1 month."))
		self.next_due_date = add_months(self.calibration_date, self.interval_months)


def get_overdue_instruments():
	"""Latest calibration per instrument whose next due date has passed."""
	rows = frappe.get_all(
		"Instrument Calibration",
		fields=["name", "instrument_name", "instrument_code", "next_due_date"],
		order_by="calibration_date desc",
	)
	latest = {}
	for row in rows:
		key = row.instrument_code or row.instrument_name
		latest.setdefault(key, row)
	return [r for r in latest.values() if r.next_due_date and getdate(r.next_due_date) < getdate(today())]
