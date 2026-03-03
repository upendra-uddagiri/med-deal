import requests

class Alternatives:
    def __init__(self):
        self.base_url = "https://rxnav.nlm.nih.gov/REST"

    def get_alternatives(self, rxcui):
        if not rxcui:
            print("⚠️ No rxcui provided")
            return []

        response = requests.get(f"{self.base_url}/rxcui/{rxcui}/related.json?tty=IN")
        data = response.json()
        concept_groups = data["relatedGroup"].get("conceptGroup", [])

        print("-" * 40)
        print("💊 Generic Alternatives")
        print("-" * 40)

        alts = []
        for group in concept_groups:
            for drug in group.get("conceptProperties", []):
                print("Generic Name:", drug["name"])
                print("RxCUI      :", drug["rxcui"])
                alts.append({
                    "name": drug["name"],
                    "rxcui": drug["rxcui"]
                })

        if not alts:
            print("No alternatives found.")

        return alts