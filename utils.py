import json

def make_map(zones, dispatch):
    # Leaflet via CDN; map is illustrative and displays only synthetic sample locations.
    features = []
    for i,z in enumerate(zones):
        color = "#ef4444" if z["risk_label"] == "High" else "#f59e0b" if z["risk_label"] == "Moderate" else "#22c55e"
        popup = f'{z["zone"]}<br>People: {z["people"]}<br>Priority: {z["priority_score"]}<br>Risk: {z["risk_label"]}'
        features.append({"lat":z["lat"],"lon":z["lon"],"color":color,"popup":popup})
    payload = json.dumps(features)
    return f"""
    <div id="map" style="height:455px;width:100%;border-radius:12px;overflow:hidden"></div>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <script>
    const pts={payload};
    const map=L.map('map').setView([26.15,91.73],11);
    L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png',{{attribution:'&copy; OpenStreetMap contributors'}}).addTo(map);
    pts.forEach(p=>L.circleMarker([p.lat,p.lon],{{radius:10,color:p.color,fillColor:p.color,fillOpacity:.8}}).bindPopup(p.popup).addTo(map));
    </script>
    """

def make_dispatch_csv(df):
    return df.to_csv(index=False).encode("utf-8")
