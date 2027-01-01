import json
import requests

DRUG = "Acetaminophen"
URL = "https://api.fda.gov/drug/label.json"

def first_text(value):
    # Label fields are often lists of strings; take the first safely.
    if isinstance(value, list) and value:
        return str(value[0])
    if isinstance(value, str) and value:
        return value
    return None

def short(text, limit=300):
    if not text:
        return None
    return text[:limit] + ("..." if len(text) > limit else "")

summary = {"search_drug": DRUG, "flags": []}

try:
    response = requests.get(
        URL,
        params={"search": f'openfda.generic_name:"{DRUG}"', "limit": 1},
        timeout=20,
    )
    print("Status code:", response.status_code)
    if response.status_code != 200:
        summary["flags"].append(
            f"API returned status {response.status_code} - human review needed"
        )
    else:
        data = response.json()
        results = data.get("results", [])
        if not results:
            summary["flags"].append("No results returned - human review needed")
        else:
            label = results[0]
            openfda = label.get("openfda", {})
            summary["brand_name"] = first_text(openfda.get("brand_name"))
            summary["generic_name"] = first_text(openfda.get("generic_name"))
            summary["indications_and_usage"] = short(
                first_text(label.get("indications_and_usage"))
            )
            summary["warnings"] = short(first_text(label.get("warnings")))
            for field in ["brand_name", "generic_name",
                          "indications_and_usage", "warnings"]:
                if not summary.get(field):
                    summary["flags"].append(
                        f"Missing {field} - human review needed"
                    )
except requests.RequestException as error:
    summary["flags"].append(f"Request failed: {error} - human review needed")

print(json.dumps(summary, indent=2))
with open("fetched_drug.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
print("Saved fetched_drug.json")
