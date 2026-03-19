// Copyright (c) 2026, Abbey and contributors
// For license information, please see license.txt

frappe.ui.form.on('Manager Appraisal', {
	refresh: function(frm) {
		// Set up anonymous field behavior
		frm.trigger('anonymous');
	},

	anonymous: function(frm) {
		if (frm.doc.anonymous) {
			// Hide and clear employee field for everyone when anonymous is ticked
			frm.set_df_property('employee', 'hidden', 1);
			frm.set_df_property('employee', 'read_only', 1);
		} else {
			// Show employee field when not anonymous
			frm.set_df_property('employee', 'hidden', 0);
			frm.set_df_property('employee', 'read_only', 0);
		}
	},

	employee: function(frm) {
		// Auto-set manager based on employee's reports_to
		if (frm.doc.employee) {
			frappe.db.get_value('Employee', frm.doc.employee, 'reports_to', function(value) {
				if (value.reports_to) {
					frm.set_value('manager', value.reports_to);
				}
			});
		}
	}
});
