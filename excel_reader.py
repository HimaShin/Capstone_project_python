from openpyxl import load_workbook


class ExcelReader:
    """Generic function to read data from Excel sheets"""
    
    def __init__(self, file_path):
        self.file_path = file_path
        self.workbook = None
        
    def load_excel(self):
        """Load the Excel workbook"""
        try:
            self.workbook = load_workbook(self.file_path)
            return True
        except Exception as e:
            print(f"Error loading Excel file: {e}")
            return False
    
    def get_sheet_data(self, sheet_name):
        """Read all data from a specific sheet"""
        if not self.workbook:
            self.load_excel()
        
        try:
            sheet = self.workbook[sheet_name]
            data = []
            
            # Get headers from first row
            headers = []
            for cell in sheet[1]:
                headers.append(cell.value)
            
            # Get data rows
            for row in sheet.iter_rows(min_row=2, values_only=True):
                row_data = {}
                for i, value in enumerate(row):
                    row_data[headers[i]] = value
                data.append(row_data)
            
            return data
        except Exception as e:
            print(f"Error reading sheet {sheet_name}: {e}")
            return []
    
    def get_test_data(self):
        """Get test data from default sheet"""
        return self.get_sheet_data("TestData")
    
    def close(self):
        """Close the workbook"""
        if self.workbook:
            self.workbook.close()