def calculate_average_sales(sales_list):
    if len(sales_list) == 0:
        return 0.0
    return sum(sales_list) / len(sales_list)
def find_top_salesperson(sales_data):
    top_id = None
    top_avg = -1
    for emp_id, region, sales in sales_data:
        avg = calculate_average_sales(sales)
        if avg > top_avg or (avg == top_avg and (top_id is None or emp_id < top_id)):
            top_avg = avg
            top_id = emp_id
    return top_id
def get_employees_in_region(sales_data, region_name):
    result = []
    for emp_id, region, sales in sales_data:
        if region == region_name:
            result.append(emp_id)
    return sorted(result)
def get_regional_sales_total(sales_data):
    region_totals = {}
    for emp_id, region, sales in sales_data:
        if region not in region_totals:
            region_totals[region] = 0
        region_totals[region] += sum(sales)
    return sorted(region_totals.items())
def analyze_sales_data(sales_data):
    top_salesperson = find_top_salesperson(sales_data)
    north_employees = get_employees_in_region(sales_data, "North")
    region_summary = get_regional_sales_total(sales_data)
    return (top_salesperson, north_employees, region_summary)

sales_data = [
    ('E101', 'North', [50000, 60000, 55000]),
    ('E201', 'South', [70000, 75000, 80000]),
    ('E102', 'North', [85000, 90000, 95000]),
    ('E301', 'West',  [65000, 60000, 58000])
]
print(analyze_sales_data(sales_data))