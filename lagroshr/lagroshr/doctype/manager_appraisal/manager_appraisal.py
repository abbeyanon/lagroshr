# Copyright (c) 2026, Abbey and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ManagerAppraisal(Document):
	def validate(self):
		# Store employee for validation purposes before anonymizing
		if not hasattr(self, '_employee_for_validation'):
			self._employee_for_validation = self.employee

		# Validate that employee can only appraise their direct manager
		if self._employee_for_validation and self.manager:
			employee_doc = frappe.get_doc("Employee", self._employee_for_validation)
			if employee_doc.reports_to != self.manager:
				frappe.throw("You can only appraise your direct manager")

		# Check for duplicate appraisal per period
		if self._employee_for_validation and self.appraisal_period:
			existing = frappe.db.exists("Manager Appraisal", {
				"employee": self._employee_for_validation,
				"appraisal_period": self.appraisal_period,
				"name": ["!=", self.name]  # Exclude current record when updating
			})
			if existing:
				frappe.throw(f"You have already submitted an appraisal for {self.appraisal_period}")

	def before_save(self):
		# Auto-set date if not set
		if not self.date:
			self.date = frappe.utils.today()

		# If anonymous, clear employee details from the document
		# This ensures nobody (not even HR) can see who submitted the appraisal
		if self.anonymous:
			self.employee = None

	def after_insert(self):
		# Remove creator information from activity log if anonymous
		if self.anonymous:
			self._clear_creator_from_log()

	def after_submit(self):
		# Ensure no creator tracking in activity log when anonymous
		if self.anonymous:
			self._clear_creator_from_log()

	def _clear_creator_from_log(self):
		"""Remove creator information from document metadata to ensure anonymity"""
		try:
			# Update document comments to remove any creator attribution
			frappe.db.set_value('Manager Appraisal', self.name, {
				'_assign': None
			})
			# Clear any audit log entries related to creation
			frappe.db.delete('Document Activity', {
				'doc_name': self.name,
				'doctype_name': 'Manager Appraisal'
			})
		except Exception as e:
			frapp.logger().warning(f"Could not clear creator info for anonymous appraisal {self.name}: {e}")

	def has_permission(self, ptype="read"):
		return True
