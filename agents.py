"""Transparent multi-agent relief planning engine. No external API keys required."""
from datetime import datetime
from math import ceil

def demo_data(scenario):
    # Synthetic demo coordinates near Guwahati for map demonstration.
    return {
        "zones": [
            {"zone":"Riverside Relief Camp","lat":26.1445,"lon":91.7362,"base_people":4200,"base_risk":70},
            {"zone":"Lowland Community","lat":26.1800,"lon":91.7700,"base_people":3600,"base_risk":62},
            {"zone":"Transit Shelter","lat":26.1150,"lon":91.6900,"base_people":2400,"base_risk":45},
            {"zone":"Hill-side Relief Point","lat":26.2050,"lon":91.7100,"base_people":1800,"base_risk":35},
        ],
        "inventory": [
            {"supplier":"Regional Warehouse 01","resource":"Drinking water","available":6500,"unit":"packs"},
            {"supplier":"Regional Warehouse 02","resource":"Food kits","available":4200,"unit":"kits"},
            {"supplier":"Medical Partner 03","resource":"First-aid kits","available":900,"unit":"kits"},
            {"supplier":"Regional Warehouse 04","resource":"Emergency blankets","available":3000,"unit":"blankets"},
        ]
    }

class ReliefOrchestrator:
    """Runs specialist agents in sequence and records explicit handoffs."""
    def run(self, scenario, severity, affected, fuel, blocked):
        data = demo_data(scenario)
        scale = affected / 12000
        zones = []
        for i, raw in enumerate(data["zones"]):
            people = round(raw["base_people"] * scale)
            route_penalty = 12 if "River road" in blocked else 0
            route_penalty += 10 if "North bridge" in blocked else 0
            route_penalty += 8 if "Hill bypass" in blocked else 0
            risk = min(99, max(5, round(raw["base_risk"] * severity / 7 + route_penalty)))
            accessibility = max(5, 100-risk)
            score = round((people / max(1, affected)) * 55 + severity * 3 + accessibility * .12, 1)
            zones.append({**raw, "people":people, "route_risk":risk,
                          "risk_label":"High" if risk >= 75 else "Moderate" if risk >= 45 else "Lower",
                          "priority_score":score,
                          "recommended_route": self._route(blocked, risk)})
        zones.sort(key=lambda z: z["priority_score"], reverse=True)

        inventory = data["inventory"]
        # Inventory agent estimates per-resource demand. Values are intentionally demo-only.
        resource_demand = {
            "Drinking water": ceil(affected * 0.55),
            "Food kits": ceil(affected * 0.35),
            "First-aid kits": ceil(affected * 0.075),
            "Emergency blankets": ceil(affected * 0.25),
        }
        coverage = []
        for item in inventory:
            requested = resource_demand[item["resource"]]
            coverage.append({"resource":item["resource"],"available":item["available"],"requested":requested})
            item["estimated_demand"] = requested
            item["coverage"] = f'{min(100, round(item["available"]/max(1,requested)*100))}%'

        fleet = [
            {"vehicle":"Truck RG-01","capacity":2500},
            {"vehicle":"Truck RG-02","capacity":2000},
            {"vehicle":"Van RG-03","capacity":900},
            {"vehicle":"Truck RG-04","capacity":1800},
            {"vehicle":"Van RG-05","capacity":700},
        ]
        if fuel == "Critical":
            fleet = fleet[:2]
        elif fuel == "Limited":
            fleet = fleet[:3]

        dispatch = []
        for idx, zone in enumerate(zones[:len(fleet)]):
            dispatch.append({
                "Priority":f'P{idx+1}',"Relief zone":zone["zone"],
                "People":zone["people"],"Vehicle":fleet[idx]["vehicle"],
                "Capacity (units)":fleet[idx]["capacity"],
                "Route":zone["recommended_route"],"Risk":f'{zone["route_risk"]}/100'
            })
        readiness = max(25, min(98, round(100 - severity*4 - (18 if fuel=="Critical" else 9 if fuel=="Limited" else 0) - len(blocked)*3)))
        ts = datetime.now().strftime("%H:%M:%S")
        agents = [
            {"icon":"🌧️","name":"Disaster Intelligence","status":"Situation assessed","output":f"Severity {severity}/10"},
            {"icon":"📦","name":"Inventory Agent","status":"Stock and demand compared","output":f"{len(inventory)} resource types"},
            {"icon":"🛣️","name":"Route Intelligence","status":"Corridors scored","output":f"{len(blocked)} closures"},
            {"icon":"🚚","name":"Fleet Allocation","status":"Capacity assigned","output":f"{len(fleet)} vehicles"},
            {"icon":"🧭","name":"Coordination Agent","status":"Priority plan assembled","output":f"{len(dispatch)} assignments"},
        ]
        timeline = [
            {"agent":"Disaster Intelligence Agent","event":"Situation profile created","detail":f"{scenario}. {affected:,} people are included in the demonstration scenario at severity {severity}/10.","input":"Scenario, severity, affected population","output":f"{len(zones)} assessed zones"},
            {"agent":"Inventory Agent","event":"Resource demand compared with stock","detail":"Calculated illustrative demand for water, food, first aid and blankets; compared it against regional sample inventory.","input":"Affected population and sample stock","output":"Resource coverage table"},
            {"agent":"Route Intelligence Agent","event":"Route risk recalculated","detail":"Applied user-selected corridor closures and severity to route-risk scores. Route alternatives are illustrative and are not turn-by-turn navigation.","input":", ".join(blocked) if blocked else "No closures selected","output":"Zone route-risk scores"},
            {"agent":"Fleet Allocation Agent","event":"Vehicles assigned to priority zones","detail":f"Applied {fuel.lower()} fuel constraint and allocated available demonstration vehicles by zone priority.","input":f"{fuel} fuel availability","output":f"{len(fleet)} available vehicles"},
            {"agent":"Coordination Agent","event":"Coordinated relief plan generated","detail":"Combined zone priority, stock coverage, route risk and fleet capacity into a proposed dispatch schedule for human review.","input":"All specialist-agent outputs","output":f"{len(dispatch)} recommended assignments"},
        ]
        constraints = [
            f"Fuel availability is set to {fuel.lower()}; this limits the demonstration fleet.",
            f"{len(blocked)} simulated corridor closure(s) are applied.",
            "Sample inventory and fleet capacities are synthetic and must be replaced with verified partner data.",
            "Route risk is a transparent heuristic, not a live road-closure or safety feed.",
            "Dispatch requires human approval; the prototype does not contact real-world operators.",
        ]
        return {"zones":zones,"inventory":inventory,"coverage":coverage,"dispatch":dispatch,
                "vehicles_assigned":len(fleet),"readiness":readiness,"agents":agents,
                "timeline":timeline,"constraints":constraints}

    @staticmethod
    def _route(blocked, risk):
        candidates = ["River road", "North bridge", "Hill bypass"]
        available = [x for x in candidates if x not in blocked]
        if not available:
            return "No clear demo corridor — manual review"
        if risk >= 75 and "Hill bypass" in available:
            return "Hill bypass (demo)"
        return available[0] + " (demo)"
