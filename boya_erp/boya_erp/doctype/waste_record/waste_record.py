import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import getdate


class WasteRecord(Document):
	def validate(self):
		if self.quantity is not None and self.quantity <= 0:
			frappe.throw(_("Quantity must be greater than zero."))
		if self.disposal_date and getdate(self.disposal_date) < getdate(self.posting_date):
			frappe.throw(_("Disposal date cannot be before the record date."))

	def before_submit(self):
		if not self.disposal_method:
			frappe.throw(_("Set the disposal method before submitting."))
