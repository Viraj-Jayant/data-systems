# Tender API

## Purpose

`tender_api` is the HTTP application that exposes the Tender Reviewer project through a versioned API.

It is the delivery layer, not the owner of tender-review domain logic or Google ADK workflow definitions. It should call the project-level services/orchestration interfaces and translate between HTTP contracts and project contracts.

## Responsibilities

- Create and configure the FastAPI application.
- Expose versioned HTTP routes.
- Validate incoming requests and shape outgoing responses.
- Delegate tender-review execution to `tender_reviewer`.
- Translate application outcomes and errors into appropriate HTTP responses.
- Provide API-level health and readiness endpoints where required.

## Out of scope

- Defining tender-review business rules.
- Owning Google ADK workflow nodes or graph construction.
- Duplicating project domain models unnecessarily.
- Authentication and authorization in the current iteration.
- Implementing a background queue or durable job system before the execution requirements are defined.

## Application layout

```text
tender_api/
├── src/
│   └── tender_api/
│       ├── main.py
│       ├── dependencies.py
│       ├── core/
│       │   └── config.py
│       ├── api/
│       │   └── v1/
│       │       ├── router.py
│       │       └── routes/
│       │           ├── health.py
│       │           └── tenders.py
│       ├── schemas/
│       │   └── tenders.py
│       ├── services/
│       │   └── tender_service.py
│       └── auth/
│           ├── principals.py
│           ├── dependencies.py
│           └── policies.py
├── tests/
├── .env.example
└── README.md
```

The `auth/` directory is a reserved architectural boundary only. Authentication and authorization are not implemented or enabled. It may be removed until needed if keeping empty placeholder modules creates confusion.

## Request flow

A typical request should follow this direction:

```text
HTTP client
    |
    v
FastAPI route
    |
    v
Request/response schema
    |
    v
API service
    |
    v
Tender Reviewer project interface
    |
    v
Google ADK workflow
```

Keep route handlers thin. Put API orchestration and translation in the application service layer, while keeping tender-review behavior in the project package.

## API versioning

Place externally exposed routes under `/api/v1`. Introduce a new API version only when a breaking contract change requires it; do not version internal Python modules in the same way.

## Current endpoints and status

- `GET /health`: basic application health endpoint.
- `POST /api/v1/tenders`: intended tender-review entry point. The scaffold may return `501 Not Implemented` until the execution and result-delivery contract is implemented.

Do not describe the tender endpoint as production-ready until request validation, file handling, execution behavior, error mapping, and result delivery have been implemented and tested.

## Long-running execution

Tender review may take longer than a typical synchronous HTTP request. Before implementing the production endpoint, decide whether the API should:

- wait for the review and return the completed result; or
- accept a review, return a job identifier, and expose status/result endpoints.

If execution is moved to a background worker, define job persistence, retry behavior, idempotency, and failure handling as part of that design. Do not introduce a queue solely as a speculative abstraction.

The project's asynchronous event iterator can support progress streaming, but an HTTP streaming contract (for example, Server-Sent Events) must be designed and serialized explicitly. Returning an ADK event iterator directly is not a complete HTTP response implementation.

## Configuration and secrets

Keep API-specific settings in `core/config.py` and load them from environment variables. Use `.env.example` to document expected variable names and safe example values.

Never commit real credentials, tokens, or secrets. Keep project/workflow configuration in the Tender Reviewer project unless it is specifically an API runtime setting.

## Authentication and authorization

Authentication and authorization are intentionally deferred for this scaffold.

**Future note:** Revisit identity, authentication, authorization, and policy enforcement as a cross-project concern. Prefer a consistent shared approach when another project provides a concrete use case. Do not add placeholder security behavior that implies the application is protected when it is not.

## Testing

At minimum, add tests for:

- Application creation and route registration.
- Health endpoint behavior.
- Request and response schema validation.
- API service delegation to the project interface.
- Error-to-HTTP response mapping.
- The chosen synchronous, asynchronous, or streaming execution contract.

Use dependency overrides or injected service interfaces to isolate API tests from external model calls and ADK execution.

## Running locally

The exact command depends on the monorepo's packaging and environment setup. Once the app's import path and dependency extras are finalized, document the canonical command here. A typical development invocation may look like:

```bash
uvicorn tender_api.main:app --reload
```

Adjust the module path if the repository's installed package layout requires it.

## Production readiness checklist

- [ ] Pin and validate FastAPI, Pydantic, and project dependencies.
- [ ] Finalize request, response, and error contracts.
- [ ] Decide synchronous response versus background-job execution.
- [ ] Implement file-upload/storage handling safely.
- [ ] Add structured logging and request correlation.
- [ ] Add tests for API and service boundaries.
- [ ] Configure deployment, health checks, and operational settings.
- [ ] Revisit authentication and authorization when the shared approach is defined.
