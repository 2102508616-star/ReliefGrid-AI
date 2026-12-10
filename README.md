# ReliefGrid AI

**Autonomous Multi-Agent Emergency Response & Supply Chain Coordination Platform**

ReliefGrid AI is a hackathon prototype that demonstrates a coordinated emergency relief workflow through five specialist agents.

## Agent architecture
1. **Disaster Intelligence Agent** — assesses the selected scenario, severity and affected population.
2. **Inventory Agent** — compares illustrative resource demand with sample supplier inventory.
3. **Route Intelligence Agent** — recalculates transparent route-risk heuristics when simulated corridors are blocked.
4. **Fleet Allocation Agent** — assigns available demonstration vehicles under fuel constraints.
5. **Coordination Agent** — combines outputs into a prioritised dispatch proposal for human review.

## Run locally (Windows PowerShell)

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501`.

## Deploy to Google Cloud Run

Prerequisites: Google Cloud project, billing if required, Google Cloud CLI installed and authenticated.

```bash
gcloud auth login
gcloud config set project YOUR_PROJECT_ID
gcloud run deploy reliefgrid-ai --source . --region asia-south1 --allow-unauthenticated
```

Follow prompts to enable required APIs. Open the HTTPS URL returned by Cloud Run and test it.

## Judge demo
1. Open the Operations map and explain the sample relief zones.
2. Change severity and affected population.
3. Block River road or North bridge.
4. Run the coordinated response.
5. Show how route risk, fleet allocation, priority ranking and dispatch change.
6. Open the Agent collaboration tab and explain each agent handoff.
7. Download the dispatch CSV and demonstrate human approval.

## Honest prototype boundaries
- All zone demand, stock levels and fleet capacities are synthetic demonstration data.
- The map points are illustrative locations around Guwahati, not live incident locations.
- The app does not track real vehicles, contact suppliers or dispatch real relief.
- Route risk is a simple heuristic, not verified road safety or turn-by-turn navigation.
- A real deployment needs verified weather/emergency feeds, supplier and fleet integrations, secure identity, audit logs, routing services and operational authorisation.

## Submission checklist
- Public GitHub repository.
- One branch only (normally `main`).
- Repository under 10 MB.
- Cloud Run URL tested in a private browser.
- Submit the public GitHub repository URL ending in `.git` where requested.
