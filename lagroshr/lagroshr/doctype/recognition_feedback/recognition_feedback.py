# Copyright (c) 2026, Abbey and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class RecognitionFeedback(Document):
	def validate(self):
		# Rule 1: An employee cannot rate the same recognition more than once
		if self.employee and self.recognition:
			existing = frappe.db.exists("Recognition Feedback", {
				"employee": self.employee,
				"recognition": self.recognition,
				"name": ["!=", self.name]  # Exclude current record when updating
			})
			if existing:
				frappe.throw("You have already provided feedback for this recognition")

		# Rule 2: Recognized employee cannot rate their own recognition
		if self.employee and self.recognition:
			recognition_doc = frappe.get_doc("Employee Recognition", self.recognition)
			if recognition_doc.recognized_employee == self.employee:
				frappe.throw("You cannot provide feedback on your own recognition")

	def before_save(self):
		# Auto-set date if not set
		if not self.date:
			self.date = frappe.utils.today()
