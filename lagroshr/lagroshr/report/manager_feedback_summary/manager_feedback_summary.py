# Copyright (c) 2026, Abbey and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters=None):
	"""Return columns and data for the report.

	This is the main entry point for the report. It accepts the filters as a
	dictionary and should return columns and data. It is called by the framework
	every time the report is refreshed or a filter is updated.
	"""
	columns = get_columns()
	data = get_data()

	return columns, data


def get_columns() -> list[dict]:
	"""Return columns for the report.

	One field definition per column, just like a DocType field definition.
	"""
	return [
		{
			"label": _("Manager"),
			"fieldname": "manager",
			"fieldtype": "Link",
			"options": "Employee",
			"width": 200,
		},
		{
			"label": _("Total Feedback"),
			"fieldname": "total_feedback",
			"fieldtype": "Int",
			"width": 150,
		},
		{
			"label": _("Average Rating"),
			"fieldname": "avg_rating",
			"fieldtype": "Float",
			"width": 150,
		},
	]


def get_data() -> list[dict]:
	"""Return data for the report.

	The report data is a list of rows, with each row being a dictionary.
	"""
	data = frappe.db.sql("""
		SELECT
			manager,
			COUNT(name) as total_feedback,
			AVG(CAST(leadership_rating AS DECIMAL(10,2))) as avg_rating
		FROM `tabManager Appraisal`
		WHERE manager IS NOT NULL
		GROUP BY manager
		ORDER BY avg_rating DESC
	""", as_dict=True)
	return data