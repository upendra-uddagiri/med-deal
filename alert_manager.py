import os, json
from price_database import medicine_prices

class AlertManager:
    def __init__(self):
        self.file = "alerts.json"

    def get_price(self, medicine_name):
        for item in medicine_prices:
            if item["medicine"].strip().lower() == medicine_name.strip().lower():
                return item["price_inr"]
        return None

    def save_alert(self, medicine_name, target_price, email):
        alert = {
            "medicine": medicine_name,
            "target_price": target_price,
            "email": email
        }
        if os.path.exists(self.file):
            with open(self.file, "r") as f:
                try:
                    alerts = json.load(f)
                except json.JSONDecodeError:
                    alerts = []
        else:
            alerts = []

        alerts.append(alert)

        with open(self.file, "w") as f:
            json.dump(alerts, f, indent=4)

        print("✅ Alert saved successfully!")

    def get_alerts(self):
        if os.path.exists(self.file):
            with open(self.file, "r") as f:
                try:
                    return json.load(f)
                except json.JSONDecodeError:
                    return []
        return []

    def check_alerts(self, notification_manager):
        alerts = self.get_alerts()

        if not alerts:
            print("No alerts set yet!")
            return

        for alert in alerts:
            medicine = alert["medicine"]
            target = alert["target_price"]
            email = alert["email"]

            current_price = self.get_price(medicine)

            if current_price is None:
                print(f"⚠️ Medicine '{medicine}' not found in database")
                continue

            print(f"💊 {medicine} → Current: ₹{current_price} | Target: ₹{target}")

            if current_price <= target:
                print(f"🔔 Price alert triggered for {medicine}!")
                notification_manager.send_email(
                    to=email,
                    medicine=medicine,
                    current_price=current_price,
                    target_price=target
                )
            else:
                print(f"❌ Price not reached yet for {medicine}")