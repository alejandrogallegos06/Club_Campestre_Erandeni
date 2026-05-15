# reports.py
import csv
import os

def export_to_csv(data, filename, fieldnames):
    """
    Exports data to a CSV file. 
    Note: Excel can open CSV files natively.
    """
    try:
        # If data is empty, we can't get keys
        if not data:
            print("\033[93mNo hay datos para exportar.\033[0m")
            return

        with open(filename, 'w', newline='', encoding='utf-8-sig') as file:
            # extrasaction='ignore' allows exporting even if the data has extra fields like 'id'
            writer = csv.DictWriter(file, fieldnames=fieldnames, extrasaction='ignore')
            writer.writeheader()
            writer.writerows(data)
        print(f"\033[92mDatos exportados exitosamente a {filename}\033[0m")
        print("\033[94mTip: Puedes abrir este archivo directamente con Excel.\033[0m")
    except Exception as e:
        print(f"\033[91mError al exportar: {e}\033[0m")
