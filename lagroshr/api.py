import frappe

@frappe.whitelist()
def get_recognition_feed():

    return frappe.db.sql("""
        SELECT
            recognition_title,
            achievement_description,
            recognized_employee,
            recognition_date
        FROM `tabEmployee Recognition`
        WHERE status='Published'
        ORDER BY recognition_date DESC
        LIMIT 20
    """, as_dict=True)
