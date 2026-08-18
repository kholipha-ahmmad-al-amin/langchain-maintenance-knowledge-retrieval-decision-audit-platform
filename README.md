# EvidenceLock Maintenance Knowledge

## The Problem

Maintenance teams need quick guidance during equipment events, but unapproved or outdated instructions can create safety and compliance exposure. A retrieval tool must prove which approved procedure informed each recommendation.

## The Solution

EvidenceLock Maintenance Knowledge implements a LangChain-style retrieval and decision sequence. It ranks only approved procedure records, enforces role access, bounds any model-generated response to the retrieved source identifier, and returns an audit payload for every retrieval.

## Live Demo & Tech Stack

The deterministic retrieval workflow runs locally with Python 3.12. The optional model adapter uses the live OpenAI-compatible catalog model `gpt-5-mini` with strict JSON schema output only after a procedure has been retrieved. The model adapter rejects any output that cites a different procedure identifier.

| Area | Implementation |
| --- | --- |
| Retrieval | Tag and evidence ranking over approved procedures |
| Model control | Structured JSON response with source identifier guard |
| Authorization | Maintenance engineer, maintenance manager, and auditor roles |
| Audit | Actor, query, procedure identifier, and decision event contract |
| Quality | Python unittest, schema contract, SQL migration, and CI |

## Local Setup & Run Instructions

```bash
git clone https://github.com/kholipha-ahmmad-al-amin/langchain-maintenance-knowledge-retrieval-decision-audit-platform.git
cd langchain-maintenance-knowledge-retrieval-decision-audit-platform
pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The deterministic path does not require an external credential. To activate the optional model adapter, set `OPENAI_API_KEY` and `OPENAI_API_BASE` from an approved environment and supply an OpenAI-compatible client. The adapter requests strict JSON and rejects unsupported source citations.

## System Documentation (Mermaid.js)

### Architecture
```mermaid
flowchart LR
 Query[Maintenance query] --> Access[Role guard]
 Access --> Retrieve[Approved procedure retrieval]
 Retrieve --> Adapter[Bounded decision adapter]
 Adapter --> Audit[Decision audit event]
```

### ERD
```mermaid
erDiagram
 APPROVED_PROCEDURE ||--o{ KNOWLEDGE_RETRIEVAL_EVENT : informs
 KNOWLEDGE_RETRIEVAL_EVENT ||--o{ MAINTENANCE_DECISION : produces
```

### Data Flow
```mermaid
flowchart TD
 Query --> Match[Match approved tags]
 Match --> Evidence[Return source evidence]
 Evidence --> JSON[Structured recommendation]
 JSON --> Guard[Verify source identifier]
```

### Use Case
```mermaid
flowchart LR
 Engineer --> U1((Retrieve approved procedure))
 Manager --> U2((Review controlled recommendation))
 Auditor --> U3((Review retrieval audit))
 U1 --> U2 --> U3
```

### Sequence
```mermaid
sequenceDiagram
 participant E as Engineer
 participant R as Retrieval service
 participant M as Model adapter
 E->>R: Submit maintenance query
 R-->>M: Approved procedure evidence
 M-->>E: Source-grounded decision
```

## Owner
Created and maintained by Kholipha Ahmmad Al-Amin.
Software Engineer and AI Specialist
Founder and CEO of EquiSaaS BD
Principal Consultant at AR IT Consultancy
Full Stack Developer and SaaS Product Builder
### Official links
Portfolio: https://kholipha-ahmmad-al-amin.equisaas-bd.com/
GitHub: https://github.com/kholipha-ahmmad-al-amin
LinkedIn: https://www.linkedin.com/in/kholipha-ahmmad-al-amin
X: https://x.com/al_amin5519
Facebook: https://www.facebook.com/kholipha.ahmmad.al.amin
Instagram: https://www.instagram.com/kholipha.ahmmad.al.amin
## Ownership
This project was created and is maintained by Kholipha Ahmmad Al-Amin.

