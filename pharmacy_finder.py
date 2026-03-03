import requests
import math
class PharmacyFinder:
    def __init__(self):
        self.location_url = "https://ipinfo.io/json/"
        self.overpass_url = "https://overpass-api.de/api/interpreter"
        self.lat=0
        self.long=0
        self.pharmacies = []
    def calculate_distance(self, lat1, lon1, lat2, lon2):
        r = 6371

        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)

        a = (math.sin(dlat / 2) ** 2 +
             math.cos(math.radians(lat1)) *
             math.cos(math.radians(lat2)) *
             math.sin(dlon / 2) ** 2)

        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return r * c
    def get_location(self):
        response = requests.get(url=self.location_url)
        data = response.json()

        if "loc" in data:
            # returns "loc": "17.3850,78.4867" — needs splitting
            loc = data["loc"].split(",")
            self.lat = float(loc[0])
            self.long = float(loc[1])
            return True
        else:
            print("Location API failed:", data)
            return False

    def find_pharmacies(self):
        if self.get_location():
            print("Searching near:", self.lat, self.long)

            query = f"""
            [out:json][timeout:25];
            (
              node["amenity"="pharmacy"](around:3000,{self.lat},{self.long});
              way["amenity"="pharmacy"](around:3000,{self.lat},{self.long});
              relation["amenity"="pharmacy"](around:3000,{self.lat},{self.long});
            );
            out center;
            """

            p_response = requests.post(
                self.overpass_url,
                data={'data': query}
            )

            if p_response.status_code == 200:
                data=p_response.json()
                elements = data.get("elements", [])

                for place in elements:
                    name = place.get("tags", {}).get("name", "Unnamed")
                    lat =float( place.get("lat"))
                    lon = float(place.get("lon"))

                    distance = self.calculate_distance(self.lat, self.long, lat, lon)

                    self.pharmacies.append({
                        "name": name,
                        "lat": lat,
                        "lon": lon,
                        "distance_km": round(distance, 2)
                    })
                self.pharmacies.sort(key=lambda x: x["distance_km"])
        return self.pharmacies
