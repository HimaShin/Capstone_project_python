from openpyxl import Workbook

# Create a new workbook
wb = Workbook()
ws = wb.active
ws.title = "TestData"

# Add headers
headers = ["TestCase", "Subregion", "ExpectedStatus", "ExpectedCountryCount"]
ws.append(headers)

# Add test data
test_data = [
    ["TC001", "Northern Europe", 200, 10],
    ["TC002", "Southern Europe", 200, 15],
    ["TC003", "Western Europe", 200, 9],
    ["TC004", "Eastern Europe", 200, 10],
    ["TC005", "Southern Asia", 200, 9]
]

for row in test_data:
    ws.append(row)

# Save the file
wb.save("api_test_data.xlsx")
print("Excel file created successfully!")