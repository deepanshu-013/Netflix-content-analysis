import os
import papermill as pm

# Define paths
notebooks = [
    "01_data_cleaning_info.ipynb",
    "02_eda_visualization.ipynb",
    "03_statistical_analysis.ipynb",
    "04_content_recommender_system.ipynb",
    "05_advance_visuaization.ipynb"
]

output_folder = "outputs"
os.makedirs(output_folder, exist_ok=True)

def run_notebooks():
    for nb in notebooks:
        output_path = os.path.join(output_folder, nb.replace(".ipynb", "_output.ipynb"))
        print(f"Running {nb} ...")
        pm.execute_notebook(nb, output_path)
        print(f"Output saved to {output_path}\n")

if __name__ == "__main__":
    run_notebooks()
    print("All notebooks executed successfully.")
