import pandas as pd
import logging
import os

logger = logging.getLogger(__name__)

class ExcelWriter:
    """
    Utility class to export dictionaries or lists of dictionaries to an Excel file using pandas.
    """
    @staticmethod
    def write_to_excel(data, file_path, sheet_name="Data"):
        """
        Writes data to an Excel file.
        :param data: list of dicts representing rows, or a flat dict to be a single row.
        :param file_path: path to save the .xlsx file.
        :param sheet_name: name of the sheet.
        """
        try:
            # Ensure the directory exists
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            # Convert dictionary to list if only one row is provided
            if isinstance(data, dict):
                data = [data]
                
            df = pd.DataFrame(data)
            df.to_excel(file_path, index=False, sheet_name=sheet_name)
            logger.info(f"Successfully saved data to Excel: {file_path}")
        except Exception as e:
            logger.error(f"Failed to write to Excel: {e}")
            raise
