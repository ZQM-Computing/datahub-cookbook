# Installation and runtime prerequisites

## Current offline pattern

The dataset-URN example uses a bundled fixture and Python standard-library processing. It does not require DataHub, Docker, PostgreSQL, DuckDB, credentials, or network access.

```bash
python examples/pattern.py
python -m unittest discover -s tests -v
```

## Optional DataHub service

Live catalog and UI patterns require a DataHub deployment and a supported backing service configuration. This repository does not pin a DataHub release or include a verified deployment manifest.

Use the official [DataHub deployment documentation](https://docs.datahub.com/docs/deploy) and choose one release's complete deployment profile. Record image tags/digests, Docker/Compose or Kubernetes versions, backing-store dependencies, ports, persistent volumes, and upgrade/cleanup steps. Do not infer that Postgres or DuckDB alone constitutes a complete DataHub deployment. Use synthetic metadata and keep admin endpoints private.

**Status: offline fixture runnable; live DataHub deployment and source-platform integrations not implemented or validated.**
