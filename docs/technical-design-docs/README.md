# Technical Design Documents

This directory contains technical design documents for the Agentic E-Commerce project.

## What is a Technical Design Doc?

A technical design doc is a detailed planning document created **before implementing** a feature or system. It helps:

- Clarify requirements and constraints
- Explore design alternatives
- Get feedback before writing code
- Align stakeholders on approach
- Document implementation plans

## When to Write a Design Doc

Create a design doc for:

- **New features** with multiple components or complex interactions
- **Major refactoring** that affects system architecture
- **Integration work** with external systems or services
- **Performance optimization** requiring significant changes
- **Data model changes** that impact multiple parts of the system
- Any work that would benefit from upfront planning and review

## How to Create a New Design Doc

1. Copy the template to a new file with the next number:
   ```bash
   cp docs/technical-design-docs/000-template.md docs/technical-design-docs/001-my-feature.md
   ```

2. Fill in all relevant sections (remove sections that don't apply)

3. Update the status as work progresses:
   - **Draft:** Initial proposal, gathering feedback
   - **In Review:** Under review by team/stakeholders
   - **Approved:** Design approved, ready for implementation
   - **Implemented:** Feature has been built (link to PR/commit)

4. Add your design doc to the index below

## Design Doc vs ADR

| Design Doc | ADR |
|------------|-----|
| Written **before** implementation | Written **after** decision |
| Plans "what" and "how" | Records "why" |
| Implementation-focused | Decision-focused |
| Updated during development | Immutable once accepted |
| Archived after implementation | Permanent historical record |

## Document Index

- [000-template.md](000-template.md) - Technical Design Doc Template
<!-- Add new design docs here in chronological order -->

## Naming Convention

Format: `NNN-short-descriptive-title.md`

Examples:
- `001-price-history-tracking.md`
- `002-user-notification-system.md`
- `003-caching-strategy.md`
- `004-multi-retailer-search.md`

## Tips for Good Design Docs

- **Start with the problem:** Clearly articulate what you're solving and why
- **Consider alternatives:** Document options you evaluated and why you chose your approach
- **Be specific:** Include code examples, diagrams, and concrete details
- **Anticipate questions:** Address security, performance, testing, and operations
- **Keep it updated:** Revise as the design evolves during review
- **Link to context:** Reference related ADRs, issues, or other docs