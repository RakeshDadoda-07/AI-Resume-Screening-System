import json

path = "notebooks/resume_analysis.ipynb"

with open(path, "r", encoding="utf-8") as f:
    notebook = json.load(f)

for cell in notebook["cells"]:
    if cell["cell_type"] == "code":
        source = "".join(cell["source"])

        source = source.replace(
            "BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(os.getcwd()))) if os.path.basename(os.getcwd()) == 'notebooks' else os.getcwd()",
            "BASE_DIR = os.path.dirname(os.path.abspath(os.getcwd())) if os.path.basename(os.getcwd()) == 'notebooks' else os.path.abspath(os.getcwd())"
        )

        cell["source"] = source.splitlines(True)

with open(path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=2)

print("Notebook dataset path fixed successfully!")
