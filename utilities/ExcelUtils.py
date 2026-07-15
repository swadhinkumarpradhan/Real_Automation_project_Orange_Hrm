from openpyxl import load_workbook

class ExcelUtils:

    @staticmethod
    def get_data(path, sheet):

        workbook = load_workbook(path)

        ws = workbook[sheet]

        data = []

        for row in ws.iter_rows(min_row=2, values_only=True):

            data.append(row)

        workbook.close()

        return data