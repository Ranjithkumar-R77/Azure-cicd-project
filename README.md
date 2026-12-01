# Azure CI/CD Pipeline Demo

A small Flask web app with tests, Docker packaging, Azure Container Registry (ACR), Azure Pipelines, and Azure App Service (Linux custom container).

## Files
- `app.py` — web page and `/health` endpoint
- `tests/test_app.py` — basic automated tests
- `Dockerfile` — container build definition
- `azure-pipelines.yml` — test → build/push → deploy pipeline

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python app.py
```
Open http://127.0.0.1:8000 and http://127.0.0.1:8000/health.

## Run with Docker
```bash
docker build -t azure-cicd-demo:local .
docker run --rm -p 8000:8000 azure-cicd-demo:local
```

## Azure setup (one-time)
1. Create an Azure Resource Group.
2. Create an Azure Container Registry (ACR). Keep its login server, e.g. `myregistry.azurecr.io`.
3. Create an Azure DevOps project and import/push this repository; use branch `main`.
4. In Azure DevOps → Project Settings → Service connections, create:
   - **Docker Registry** connection to your ACR, named for example `acr-connection`.
   - **Azure Resource Manager** connection to the subscription/resource group containing your App Service, named for example `azure-rm-connection`.
   Grant the pipeline permission to use both connections.
5. Create a **Linux Web App** in Azure App Service with **Docker Container** publishing. Use a supported App Service plan. Configure its container port as `8000` (App setting `WEBSITES_PORT=8000`).
6. In the App Service's container settings, configure ACR as the image source and ensure App Service has permission to pull from ACR (managed identity with `AcrPull` is recommended). The pipeline will update the image during deployment.
7. Edit `azure-pipelines.yml` variables and replace all `YOUR-...` values with the exact service connection names, ACR login server, and App Service name.
8. Create a pipeline in Azure DevOps pointing to `azure-pipelines.yml`, then run it. Subsequent pushes to `main` trigger it automatically.

## Important configuration notes
- The `acrServiceConnection` variable must be the **Docker Registry** service connection name.
- The `azureServiceConnection` variable must be the **Azure Resource Manager** service connection name.
- `acrLoginServer` is the registry's full login server, not just its resource name.
- `appServiceName` is the App Service resource name.
- Keep secrets in Azure DevOps service connections/secret variables; do not commit credentials.
- Azure resources may incur charges. Review pricing and clean up resources when finished.

## Monitoring
- Azure DevOps → Pipelines → Runs: stage status, logs, duration, and test output.
- Azure Portal → App Service → Log stream: application/container logs (enable logging first).
- App Service → Diagnose and solve problems / Metrics: availability and performance.
- Optional: enable Application Insights for request telemetry and alerts.
