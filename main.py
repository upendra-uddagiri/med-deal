from medicine_search import MedicineSearch
from alternatives import Alternatives
from pharmacy_finder import PharmacyFinder
from alert_manager import AlertManager
from notification_manager import NotificationManager

medicine_search = MedicineSearch()
alternatives = Alternatives()
pharmacy_finder = PharmacyFinder()
alert_manager = AlertManager()
notification_manager = NotificationManager()

print("=" * 40)
print("   💊 Welcome to MedDeal")
print("=" * 40)

while True:
    medicine = input("\nEnter medicine name (or 'quit' to exit): ").strip()

    if medicine.lower() == "quit":
        print("\n👋 Goodbye! Stay Healthy!")
        break

    # Step 1 - Search medicine
    rxcui = medicine_search.search(medicine)

    # Step 2 - Generic alternatives
    if rxcui:
        alternatives.get_alternatives(rxcui)
    else:
        print("⚠️ No alternatives found")

    # Step 3 - Nearby pharmacies
    print("\n🏪 Finding nearby pharmacies...")
    p_list = pharmacy_finder.find_pharmacies()
    if p_list:
        print("-" * 40)
        print("Nearby Pharmacies")
        print("-" * 40)
        for pharmacy in p_list[:5]:
            print(f"🏪 {pharmacy['name']} - {pharmacy['distance_km']} km")
    else:
        print("⚠️ No pharmacies found nearby")

    # Step 4 - Price alert
    print("-" * 40)
    ch = input("\nDo you want to set a price alert? (yes/no): ").strip().lower()
    if ch == "yes":
        target = float(input("Enter your target price (₹): "))
        email = input("Enter your email: ")
        alert_manager.save_alert(medicine, target, email)

    # Step 5 - Check existing alerts
    print("\n🔔 Checking your existing alerts...")
    alert_manager.check_alerts(notification_manager)

    # Step 6 - Search again?
    again = input("\nSearch another medicine? (yes/no): ").strip().lower()
    if again != "yes":
        print("\n👋 Goodbye! Stay Healthy!")
        break

