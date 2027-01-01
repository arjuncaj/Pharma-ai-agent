#Example, no medical advice is provided here. This is just a sample code to demonstrate how to use the drug profile API...
drug = {
    "name": "Paracetamol",
    "brand": "Dolo",
    "dose": "650mg",
    "dosage_form": "tablets",
    "adverse_reactions": "liver failure",
    "management": "Nalloxone",
    "warnings": [],
    "interactions": ["May interact with alcohol",
                     "May interact with other medications metabolized by the liver"],
                     
 }
print("===Drug Profile Sample Date===")
print(f"Name:{drug['name']}")
print(f"Brand: {drug['brand']}")
print(f"Dose:{drug['dose']}")
print("\nwarnings:")
for warning in drug["warnings"]:
    print(f"-{warning}")
print("\nInteractions:")
for interaction in drug["interactions"]:
    print(f"-{interaction}")
print("\n===Agent Check===")
if len (drug["warnings"]) == 0 :
    print("Flag:No warnings found, need a human review")
else:
    print(f"Warning found: {len (drug['warnings'])}")
