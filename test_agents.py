from agents import ReliefOrchestrator

def test_five_agents_and_dispatch():
    r = ReliefOrchestrator().run("Assam flood response", 7, 12000, "Limited", ["River road"])
    assert len(r["agents"]) == 5
    assert len(r["dispatch"]) == 3
    assert r["vehicles_assigned"] == 3

def test_critical_fuel_reduces_fleet():
    r = ReliefOrchestrator().run("Cyclone supply disruption", 9, 10000, "Critical", [])
    assert r["vehicles_assigned"] == 2

def test_all_corridors_blocked():
    r = ReliefOrchestrator().run("Landslide relief operation", 6, 8000, "Normal",
                                 ["River road", "North bridge", "Hill bypass"])
    assert any("No clear" in z["recommended_route"] for z in r["zones"])
