# Tender Reviewer

## Purpose

`tender_reviewer` is the project-specific domain and workflow package responsible for reviewing tender documents. It contains the tender domain model, document-processing utilities, Google ADK workflow definition and nodes, and orchestration helpers.

The package is designed to be reusable independently of the HTTP interface. It should not depend on FastAPI or other API-delivery concerns.

## Responsibilities

- Represent a tender review request and its domain data.
- Prepare and process tender documents, including PDF page selection and extraction.
- Define and execute the Google ADK tender-review workflow.
- Manage ADK sessions and expose workflow events to callers.
- Provide project-level observability hooks where appropriate.

## Out of scope

- HTTP routing and request/response schemas.
- Authentication and authorization.
- API deployment and web-server configuration.
- Long-running job persistence, queue management, and worker lifecycle unless explicitly added as project capabilities.

## Package layout

```text
tender_reviewer/
└── src/
    └── tender_reviewer/
        ├── config.py
        ├── domain/
        │   └── models.py
        ├── document/
        │   └── pdf_processor.py
        ├── workflow/
        │   ├── nodes.py
        │   └── definitions.py
        ├── orchestration/
        │   ├── session.py
        │   └── runner.py
        └── observability/
            └── events.py
```

The exact module set may evolve as implementation details are validated against the installed Google ADK version.

## Import convention

Within the monorepo, use the agreed package import convention:

```python
from data_systems.projects.tender_reviewer.src.config import load_settings
from data_systems.projects.tender_reviewer.src.domain.models import Tender
from data_systems.projects.tender_reviewer.src.workflow.definitions import build_workflow
from data_systems.projects.tender_reviewer.src.orchestration.session import create_session_service
from data_systems.projects.tender_reviewer.src.orchestration.runner import review_tender

from data_systems.shared.contracts.ai.llm.capabilities import Modality
```

Keep imports consistent with the repository's established package layout. Do not introduce alternate import roots without updating the project structure and packaging configuration deliberately.

## Main execution flow

At a high level:

1. Load project settings.
2. Construct a `Tender` request/domain object.
3. Build the workflow and create the session service.
4. Invoke the orchestration entry point.
5. Consume the returned ADK events.
6. Interpret the final workflow state/result at the calling layer.

The orchestration function currently exposes workflow events as an asynchronous iterator. Callers consume it with `async for`. If a use case requires a single aggregated result instead, add that as an explicit interface rather than silently changing the event-streaming contract.

## Configuration

Keep environment-specific configuration in the project configuration module and environment variables. Do not commit secrets or environment-specific credentials.

Document each required setting in the relevant environment example file when one is introduced.

## Dependencies

Project dependencies should be declared through the monorepo's root dependency-management approach and the appropriate optional dependency group. Avoid adding a second independent dependency-management file unless the repository adopts that convention.

## Current implementation status

Treat the scaffold as an architectural starting point, not as proof that every workflow node or ADK integration is production-ready.

Before relying on the end-to-end workflow, validate:

- Google ADK API compatibility against the pinned version.
- Workflow graph construction and execution.
- PDF handling and multimodal model compatibility.
- Session persistence and state propagation.
- Error handling and cleanup.
- Actual extraction, summarization, and review behavior.

Any placeholder or experimental node behavior should be replaced and tested before production use.

## Future considerations

- Define a stable result contract for completed reviews.
- Add durable job/result persistence if reviews need to outlive a process.
- Add worker/queue execution if requests become long-running.
- Add structured logging, tracing, and workflow-level metrics.
- Revisit authentication and authorization as a shared cross-project concern when there is a concrete requirement. They are intentionally not part of the current project scope.
