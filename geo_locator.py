import requests

def get_geo_info(ip):

    try:
        response = requests.get(f"http://ip-api.com/json/{ip}")
        data = response.json()

        if data["status"] == "success":
            return {
                "country": data["country"],
                "city": data["city"],
                "isp": data["isp"]
            }
        return None

    except:
        return None
