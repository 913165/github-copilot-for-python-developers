# Section 20: Going Live

Every program is one small file. Open it in PyCharm and click **Run**.

| Lecture | Programs |
|---|---|
| 1. Introduction | [`lunch/__init__.py`](lunch/__init__.py), [`lunch/db.py`](lunch/db.py), [`lunch/main.py`](lunch/main.py), [`lunch/models.py`](lunch/models.py), [`lunch/settings.py`](lunch/settings.py) |
| 2. Secrets and Settings | [`env_example.txt`](env_example.txt) (write your own password, and rename it to .env), [`show_settings.py`](show_settings.py) |
| 3. Logging | [`lunch/log.py`](lunch/log.py) |
| 4. Packing the App with Docker | [`Dockerfile`](Dockerfile), [`dockerignore_example.txt`](dockerignore_example.txt), [`requirements.txt`](requirements.txt) |
| 5. Docker Compose | [`compose.yaml`](compose.yaml) |
| 6. Tests with GitHub Actions | [`test_lunch.py`](test_lunch.py), [`workflow_tests.yml`](workflow_tests.yml) |
| 7. Deploying to a Linux Server | [`Caddyfile`](Caddyfile), [`compose_server.yaml`](compose_server.yaml), [`deploy.sh`](deploy.sh) |
| 8. Deploying to Azure | - |

All Copilot prompts of this section: [prompts.md](prompts.md)

## When Azure says no

- **"The selected region is currently not accepting new customers"**: West Europe is closed for new accounts. Take another region, for example `germanywestcentral`, in every command.
- **"UNAUTHORIZED"** at `az containerapp create`: the image on GitHub is still private. Make it public in the settings of the package.
