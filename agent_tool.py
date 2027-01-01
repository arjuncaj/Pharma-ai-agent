import json


def summarise_drug(drug):
    return (
        f"{drug.get('name', 'Unnamed example')} | "
        f"dose: {drug.get('dose') or 'not recorded'} | "
        f"warnings: {len(drug.get('warnings', []))} | "
        f"interactions: {len(drug.get('interactions', []))}"
    )


def check_drug(drug):
    flags = []
    if not drug.get("warnings"):
        flags.append("Missing warnings - needs human review")
    if not drug.get("dose"):
        flags.append("Missing dose - needs human review")
    if not drug.get("interactions"):
        flags.append("Missing interactions - needs human review")
    return flags


# Example/synthetic data only - not real drug information or medical advice.
drugs = [
    {
        "name": "Example Drug A",
        "dose": "Example dose text",
        "warnings": ["Example warning text"],
        "interactions": ["Example interaction text"],
    },
    {
        "name": "Example Drug B",
        "dose": "",
        "warnings": [],
        "interactions": ["Example interaction text"],
    },
    {
        "name": "Example Drug C",
        "dose": "Example dose text",
        "warnings": ["Example warning text"],
        "interactions": [],
    },
]

report = []

for drug in drugs:
    summary = summarise_drug(drug)
    flags = check_drug(drug)
    print(summary)
    print("  Flags:", flags if flags else "None")
    report.append({"summary": summary, "flags": flags})

with open("drug_report.json", "w") as file:
    json.dump(report, file, indent=2)

with open("drug_report.json") as file:
    saved_report = json.load(file)

print(f"Saved report entries: {len(saved_report)}")
