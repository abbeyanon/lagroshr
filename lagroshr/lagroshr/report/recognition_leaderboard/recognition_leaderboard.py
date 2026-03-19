import frappe

def execute(filters=None):

    columns = [
        {"label": "Employee", "fieldname": "employee", "fieldtype": "Link", "options": "Employee", "width": 200},
        {"label": "Employee Name", "fieldname": "employee_name", "fieldtype": "Data", "width": 200},
        {"label": "Recognitions", "fieldname": "recognitions", "fieldtype": "Int", "width": 120},
        {"label": "Average Rating", "fieldname": "avg_rating", "fieldtype": "Float", "width": 120},
        {"label": "Total Ratings", "fieldname": "total_ratings", "fieldtype": "Int", "width": 120}
    ]

    data = frappe.db.sql("""
        SELECT
            er.recognized_employee AS employee,
            emp.employee_name,
            COUNT(DISTINCT er.name) as recognitions,
            ROUND(AVG(CAST(rf.rating AS DECIMAL(10,2))), 2) as avg_rating,
            COUNT(rf.rating) as total_ratings
        FROM `tabEmployee Recognition` er
        LEFT JOIN `tabEmployee` emp ON emp.name = er.recognized_employee
        LEFT JOIN `tabRecognition Feedback` rf ON er.name = rf.recognition
        WHERE er.status = 'Published'
        GROUP BY er.recognized_employee, emp.employee_name
        ORDER BY avg_rating DESC, recognitions DESC
    """, as_dict=True)

    chart = {
        "data": {
            "labels": [d.employee_name for d in data],
            "datasets": [
                {
                    "name": "Average Rating",
                    "values": [d.avg_rating or 0 for d in data],
                    "chartType": "bar"
                },
                {
                    "name": "Total Recognitions",
                    "values": [d.recognitions for d in data],
                    "chartType": "line"
                }
            ],
        },
        "type": "bar",
    }
    return columns, data, None, chart