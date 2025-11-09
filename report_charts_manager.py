import os
from datetime import datetime

class ReportChartsManager:
    def __init__(self, base_folder="report_charts"):
        """
        Initialize the report manager.
        Reports will be saved under base_folder/YYYY-MM/
        """
        self.base_folder = base_folder
        today_str = datetime.today().strftime("%Y-%m")
        self.folder = os.path.join(base_folder, today_str)
        os.makedirs(self.folder, exist_ok=True)

    def get_path(self, filename):
        """
        Return full path to save a file in the current month's folder
        """
        return os.path.join(self.folder, filename)

    def clear_old_reports(self):
        """
        Optional: delete all old reports in the folder (for cleanup)
        """
        for f in os.listdir(self.folder):
            file_path = os.path.join(self.folder, f)
            try:
                if os.path.isfile(file_path):
                    os.unlink(file_path)
            except Exception as e:
                print(f"Error deleting {file_path}: {e}")

    def list_reports(self):
        """
        Return a list of all files in the current report folder
        """
        return os.listdir(self.folder)

# ===========================
# Example Usage
# ===========================
if __name__ == "__main__":
    manager = ReportChartsManager()
    print("Reports folder:", manager.folder)
    print("Current files:", manager.list_reports())
    # Get full path to save a new chart
    chart_path = manager.get_path("energy_report.png")
    print("Save new chart to:", chart_path)
