# Architecture Decision Records

This directory contains Architecture Decision Records (ADRs) for the Agentic E-Commerce project.

## What is an ADR?

An ADR is a document that captures an important architectural decision made along with its context and consequences.

## When to Write an ADR

Create an ADR when making decisions about:

- Technology choices (libraries, frameworks, services)
- Architectural patterns and structures
- Data storage and management strategies
- Integration approaches with external systems
- Significant refactoring or redesign decisions
- Trade-offs between competing solutions

## How to Create a New ADR

1. Copy `000-template.md` to a new file with the next number:
   ```bash
   cp docs/adr/000-template.md docs/adr/001-my-decision.md
   ```

2. Fill in all sections of the template

3. Update the status as the decision evolves:
   - **Proposed:** Under discussion
   - **Accepted:** Decision approved and being implemented
   - **Rejected:** Decision was considered but not adopted
   - **Deprecated:** Decision is no longer valid
   - **Superseded by ADR-XXX:** Replaced by a newer decision

## ADR Index

- [000-template.md](000-template.md) - ADR Template
<!-- Add new ADRs here in chronological order -->

## Naming Convention

Format: `NNN-short-descriptive-title.md`

Examples:
- `001-use-scraperapi-for-scraping.md`
- `002-langgraph-for-agent-orchestration.md`
- `003-multi-llm-provider-support.md`