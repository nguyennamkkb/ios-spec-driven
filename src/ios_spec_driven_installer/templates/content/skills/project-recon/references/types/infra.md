# Infra-as-code · Kubernetes · CI/CD · DevOps

**Safety warning:** infra reconnaissance must never run commands that change real resources: `terraform apply/destroy/import`, `pulumi up`, `kubectl apply/delete/edit/scale`, `helm install/upgrade`, `ansible-playbook` (without `--check`), `aws … create/delete`. Even `terraform plan` needs credentials and can lock state — only run it with user permission.

## Quick identification

| Signal | Tool |
|---|---|
| `*.tf`, `.terraform.lock.hcl`, `terragrunt.hcl` | Terraform / OpenTofu / Terragrunt |
| `Pulumi.yaml`, `cdk.json`, `*.bicep`, CloudFormation `template.y*ml` | Pulumi, AWS CDK, Bicep, CFN |
| `Chart.yaml`, `values*.yaml`, `templates/` | Helm chart |
| `kustomization.yaml`, `base/` + `overlays/` | Kustomize |
| `apiVersion:` + `kind:` in YAML | Raw Kubernetes manifests |
| `argocd/`, `Application` CRD, `flux-system/` | GitOps |
| `playbooks/`, `roles/`, `inventory` | Ansible |
| `Dockerfile*`, `docker-compose*.yml` | Containers |
| `.github/workflows/`, `.gitlab-ci.yml`, `Jenkinsfile`, `azure-pipelines.yml`, `.circleci/` | CI/CD |

## Typical layer model

| Layer | Contents |
|---|---|
| Environments | dev/staging/prod — `envs/` directories, `overlays/`, TF workspaces, `values-prod.yaml` |
| Platform | networking (VPC, subnets), IAM, DNS, clusters, registries |
| Data | DBs, caches, buckets, queues — usually with `prevent_destroy`, backups |
| Applications | deployments, services, ingresses, functions, jobs |
| Cross-cutting | secrets (Vault, SOPS, Sealed Secrets, External Secrets), observability (Prometheus, Grafana, Datadog), policy (OPA, Kyverno) |
| Delivery | CI/CD pipelines, GitOps sync, promotion process between environments |
| Reuse | Terraform `modules/`, Helm library charts, Kustomize bases |

## What to read first

1. Environment structure: which environments exist and where they differ (`diff` values/tfvars between dev and prod).
2. Terraform: `backend` (where state lives, whether locking is enabled), `providers`, `modules/` (inputs/outputs), root module per environment. `terraform fmt -check` and `terraform validate` (after `init -backend=false`) are safe.
3. Kubernetes/Helm: render the final YAML with `helm template` or `kustomize build overlays/prod` and read that (safe, never touches the cluster).
4. Secrets: the management mechanism; look for leaked secrets (`grep -rniE "password|secret|token|api_key" --include=*.{tf,yaml,yml,json} . | grep -v "var\.\|\${{\|valueFrom"`) — report locations, never print values.
5. CI/CD: triggers (push/tag/manual), stages, permissions (OIDC vs. static keys), deploy steps, approval gates for prod.
6. Relationship to application code: which images are built from which repos, how tags work, where the app gets its environment variables.

## Useful commands (safe)

```bash
terraform -chdir=envs/dev init -backend=false && terraform -chdir=envs/dev validate
grep -rhoE 'resource "[a-z0-9_]+"' --include=*.tf . | sort | uniq -c | sort -rn | head -30   # resource type statistics
grep -rhoE 'module "[^"]+"' --include=*.tf . | sort -u
helm template my-release ./chart -f values-prod.yaml | grep -E "^kind:" | sort | uniq -c
kustomize build overlays/prod | grep -E "^kind:|^  name:" | paste - - | head -40
hadolint Dockerfile 2>/dev/null ; tflint 2>/dev/null ; checkov -d . --quiet 2>/dev/null | tail -20
```

## Sample flow trace

Commit to `main` → CI workflow (test, build image, push registry tag `sha`) → tag updated in manifest/values (bot or GitOps) → ArgoCD/Flux sync or `helm upgrade` → rollout → health checks → ingress/DNS → users. For Terraform: PR → `plan` shown in CI → review → `apply` (who/what is allowed?).

## Characteristic risks

- Local or unlocked Terraform state; drift between code and reality (manual console edits).
- Prod and dev sharing resources/credentials; missing `prevent_destroy` on DBs.
- Plaintext secrets in repos/values; static cloud keys in CI instead of OIDC.
- `:latest` images, unpinned provider/chart/action versions (`uses: foo@main`).
- Missing resource limits/requests, probes; containers running as root.
- Prod deploy pipeline with no approval or rollback.
- Copy-pasted modules between environments instead of reuse.
