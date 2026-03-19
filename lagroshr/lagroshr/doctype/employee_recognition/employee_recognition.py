import frappe
from frappe.model.document import Document


class EmployeeRecognition(Document):
	def validate(self):
		# Add any validation logic here
		pass

	def before_save(self):
		# Auto-set recognition_date if not set
		if not self.recognition_date:
			self.recognition_date = frappe.utils.today()

	def on_update(self):
		# Send notification when recognition is published
		if self.status == "Published" and self.get_db_value("status") != "Published":
			self.send_publish_notification()

	def send_publish_notification(self):
		# Send notification to the recognized employee
		if self.recognized_employee:
			employee_user = frappe.db.get_value("Employee", self.recognized_employee, "user_id")
			if employee_user:
				frappe.sendmail(
					recipients=[employee_user],
					subject=f"Congratulations! You received a recognition: {self.recognition_title}",
					template="recognition_published",
					args={
						"recognition_title": self.recognition_title,
						"recognized_by": self.recognized_by,
						"description": self.achievement_description
					},
					header="Recognition Published"
				)