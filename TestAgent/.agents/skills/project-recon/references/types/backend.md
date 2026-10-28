# Backend / API / Microservice

## Quick identification

| Stack | Signs | Framework |
|---|---|---|
| Node/TS | `package.json` | `express`, `fastify`, `koa`, `hono`, `@nestjs/core`, `@trpc/server`, `@apollo/server` |
| Python | `pyproject.toml`, `requirements*.txt` | `manage.py`+`settings.py` (Django/DRF), `fastapi`, `flask`, `celery` |
| Go | `go.mod`, `cmd/*/main.go` | `gin`, `echo`, `chi`, `fiber`, `net/http`, gRPC (`*.proto`) |
| Java/Kotlin | `pom.xml`, `build.gradle` | Spring Boot (`@SpringBootApplication`), Ktor, Quarkus, Micronaut |
| .NET | `*.csproj`, `*.sln`, `Program.cs` | ASP.NET Core (Minimal API / Controllers) |
| PHP | `composer.json`, `artisan` | Laravel, Symfony |
| Ruby | `Gemfile`, `config/routes.rb` | Rails, Sinatra |
| Rust | `Cargo.toml` | `axum`, `actix-web`, `rocket` |
| Serverless | `serverless.yml`, `template.yaml` (SAM), `functions/`, `wrangler.toml` | Lambda, Cloud Functions, Workers |

## Typical layer model

| Shared layer | Common names |
|---|---|
| Transport/Entry | routes, controllers, handlers, resolvers (GraphQL), gRPC services, consumers (queue), cron/scheduler, CLI commands |
| Middleware | auth, validation, rate limit, logging, error handler, CORS |
| Application/Domain | services, use cases, domain models, policies |
| Data | repositories, models/entities (ORM: Prisma, TypeORM, Sequelize, SQLAlchemy, Django ORM, GORM, JPA/Hibernate, EF Core, Eloquent, ActiveRecord), migrations, raw SQL |
| Integration | external API clients, queue producers, cache (Redis), storage (S3), email/SMS |
| Wiring | `main`, `app.module.ts`, `Program.cs`/`Startup.cs`, Spring `@Configuration`, `settings.py`, `wire.go`, `config/` |

Common styles: layered (controller → service → repository), Clean/Hexagonal (`domain/`, `application/`, `infrastructure/`, `ports/adapters`), modular monolith (`modules/<context>/`), microservices (one service per folder/repo).

## What to read first

1. Entry + composition root (table above) → in what order middleware is registered.
2. **API surface** — the L4 feature list:
   - OpenAPI/Swagger (`openapi.yaml`, `swagger.json`, `@ApiTags` decorators), GraphQL schema (`*.graphql`, `schema.gql`), `*.proto`.
   - Or grep routes: `grep -rnE "\.(get|post|put|patch|delete)\(['\"]/" src` (Express), `@(Get|Post)Mapping` (Spring), `@app\.(get|post)`/`@router\.` (FastAPI), `urls.py` (Django), `config/routes.rb`, `routes/*.php`, `r\.(GET|POST)` (Go).
   - Non-HTTP inputs: queue consumers, cron jobs, webhooks.
3. **Data model:** ORM schema (`schema.prisma`, `models.py`, entities), migrations folder (read the newest migration to see the direction of travel). Draw an ERD for the 5–10 main tables if needed.
4. Auth/authz: middleware, guards, policies; how the current user is resolved.
5. Error handling & standard responses (global error handler, error format).
6. Configuration & infrastructure dependencies: `.env.example`, `docker-compose.yml` (DB, Redis, queue, mail catcher).
7. One representative endpoint from route → DB and back (L5).

## Useful commands

```bash
docker compose config --services 2>/dev/null                     # dependent services
ls migrations db/migrate prisma/migrations alembic/versions src/main/resources/db 2>/dev/null | tail
grep -rnE "process\.env\.|os\.environ|os\.Getenv|getenv\(|@Value\(\"\\\$\{" --include=*.{ts,js,py,go,java,kt} . | grep -oE "[A-Z][A-Z0-9_]{3,}" | sort -u
# Tests (usually safe with a dedicated test DB/container — read the test config first)
npm test | pytest -q | go test ./... | ./gradlew test | dotnet test | bundle exec rspec | php artisan test
```
Do **not** run: `migrate` against a shared DB, `db:seed`, `deploy`, scripts that send real emails/webhooks, consumers connected to the production queue.

## Sample flow trace

`POST /orders` → router → middleware (auth → body validation) → controller → service (check stock, compute price, **transaction**) → repository (INSERT) → publish event (queue/outbox) → response DTO → error handler mapping exceptions → HTTP status. Record: transaction boundaries, idempotency, retries, where logging/tracing lives.

## Type-specific risks

- Business logic in controllers, or in SQL/stored procedures/ORM hooks (hard to see).
- N+1 queries, unindexed queries, irreversible migrations.
- Transactions not covering multiple operations; side effects (sending email) inside transactions.
- Endpoints missing auth/authz, IDOR (fetching by id without ownership checks), string-concatenated SQL.
- Hard-coded secrets, committed `.env`, logging of sensitive data.
- Background jobs/cron with no monitoring, not idempotent.
- API versioning: multiple versions running together (`/v1`, `/v2`) — which clients still use the old one?
- Microservices: inter-service contracts (event schemas, protos) — changing one side breaks the other; find where the shared contract is defined.
