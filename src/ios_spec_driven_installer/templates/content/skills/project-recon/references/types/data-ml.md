# Data pipeline · Analytics engineering · ML

## Quick identification

| Signal | Type |
|---|---|
| `dbt_project.yml`, `models/`, `macros/`, `seeds/` | dbt (analytics engineering) |
| `dags/`, `airflow.cfg`, `airflow` imports | Airflow; similar: `prefect`, `dagster` (`definitions.py`), `luigi`, `mage` |
| Many `*.ipynb`, `notebooks/` | Exploration/research — usually not production code |
| `dvc.yaml`, `MLproject`, `mlruns/`, `wandb/`, `params.yaml`, `conf/` (Hydra) | ML training with experiment tracking |
| `torch`, `tensorflow`, `jax`, `sklearn`, `xgboost`, `transformers` in requirements | ML framework |
| `spark`, `pyspark`, `databricks.yml`, `*.scala` | Big data / Spark |
| `serving/`, `bentofile.yaml`, `Dockerfile` + FastAPI predict | Model serving |
| `great_expectations/`, `soda/`, dbt tests | Data quality checks |

## Typical layer model

Data flows through **stages** rather than UI→DB layers. Use these layers:

| Layer | Contents |
|---|---|
| Source (Ingest) | connectors, extractors, landing files, CDC, API pulls |
| Raw (Bronze/Staging) | `staging/`, `stg_*` models, source schemas (`sources.yml`) |
| Transform (Silver/Intermediate) | cleaning, joins, `int_*` |
| Serve (Gold/Marts) | `marts/`, `fct_*`, `dim_*`, feature store |
| Model (ML) | feature engineering → train → evaluate → registry |
| Serve/Consume | dashboards, prediction APIs, reverse ETL, batch scoring |
| Orchestration | DAGs, schedules, triggers, retries |
| Config | `params.yaml`, `profiles.yml`, Hydra configs, connections |

## What to read first

1. README + data lineage diagram if available (`dbt docs`, data catalog).
2. Orchestration: list of DAGs/jobs + schedules → the L4 "feature" list.
   ```bash
   grep -rnE "schedule(_interval)?\s*=|@daily|cron" dags/ | head -30
   ```
3. dbt: `dbt_project.yml` (model directories, materializations), `models/**/sources.yml`, then `dbt ls` (lists models, safe) — **never** run `dbt run` against a real warehouse.
4. ML: training entry point (`train.py`, `src/train`, `pipeline.py`), config (`params.yaml`), evaluation approach (`evaluate.py`, metrics), where the model is stored (registry/S3), serving code.
5. Notebooks: read only to understand intent; determine which notebooks **run in the pipeline** (papermill, Databricks jobs) and which are just drafts.
6. Data connections: `profiles.yml`, Airflow connections, environment variables — **list names only**, never print credentials.

## Useful commands

```bash
dbt ls --resource-type model 2>/dev/null | head -50       # needs a profile; if missing, read the models/ directory
dvc dag 2>/dev/null                                        # DVC pipeline graph
python -m pytest -q tests/ 2>/dev/null                     # unit tests for transforms
grep -rnE "read_(csv|parquet|sql)|spark\.read|\.to_(csv|parquet|sql)|write\.(mode|save)" --include=*.py . | head -40   # data read/write points
jupyter nbconvert --to script --stdout notebooks/x.ipynb 2>/dev/null | head -100   # read a notebook as code
```

## Sample flow trace

A metric on a dashboard (e.g. daily revenue) → model `fct_revenue_daily` → depends on `int_orders` → `stg_orders` ← source `raw.orders` ← ingest job at 02:00 → quality checks → dashboard refresh. For ML: prediction request → load model version X → feature transform (does it **match** training?) → output → logging.

## Characteristic risks

- Logic lives only in notebooks: unversioned, untested, cell execution order depends on state.
- Train/serve skew: features computed differently during training vs. serving.
- Personal data (PII) in data samples, committed notebook outputs, logs.
- Absolute paths / hard-coded buckets, dates, timezones.
- Not reproducible: missing seeds, unpinned library versions, unversioned training data.
- Non-idempotent jobs (re-runs → duplicated data); no backfill process.
- Upstream model changes break downstream consumers silently (missing data tests/contracts).
- Large data/model files committed to git instead of DVC/LFS.
