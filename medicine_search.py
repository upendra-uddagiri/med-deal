from dotenv import load_dotenv
load_dotenv()
import requests
import os

class MedicineSearch:
    def __init__(self):
        self.url = os.environ["MEDICINE_SEARCH_ENDPOINT"]

    def search(self, drug_name):
        try:
            response = requests.get(url=self.url + drug_name)
            data = response.json()
            results = data["results"]
        except KeyError:
            print("❌ No Medicine Found")
            return None

        rxcui = None
        try:
            for drug in results:
                openfda = drug.get("openfda", {})
                print("-" * 40)
                print("💊 Medicine Details")
                print("-" * 40)
                print("Brand Name  :", openfda.get("brand_name", ["N/A"])[0])
                print("Generic Name:", openfda.get("generic_name", ["N/A"])[0])
                print("Manufacturer:", openfda.get("manufacturer_name", ["N/A"])[0])
                print("Route       :", openfda.get("route", ["N/A"])[0])
                print("Purpose     :", drug.get("purpose", ["N/A"])[0])
                rxcui = openfda.get("rxcui", [None])[0]
        except (KeyError, TypeError):
            print("⚠️ Some details missing for this medicine")

        return rxcui