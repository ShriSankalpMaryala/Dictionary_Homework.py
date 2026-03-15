country_info = {"Netherlands": "Amsterdam", "Mexico": "Mexico City", "France": "Paris"}
print(country_info)
country_info["color"] = "Red"
print(country_info)

country_info["India_National_Sport"] = "Hockey"
print(country_info)

del country_info["Netherlands"]
print(country_info)
if "Netherlands" in country_info:
    print(country_info["Amsterdam"])