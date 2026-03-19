// Copyright (c) 2026, Frappe Technologies and contributors
// For license information, please see license.txt

frappe.ui.form.on('Employee Recognition', {
	refresh: function(frm) {
		// Add custom logic here
	},

	recognized_employee: function(frm) {
		// Automatically fetch and set department from the recognized employee
		if (frm.doc.recognized_employee) {
			frappe.call({
				method: 'frappe.client.get',
				args: {
					doctype: 'Employee',
					name: frm.doc.recognized_employee
				},
				callback: function(r) {
					if (r.message && r.message.department) {
						frm.set_value('department', r.message.department);
					}
				}
			});
		}
	}
});