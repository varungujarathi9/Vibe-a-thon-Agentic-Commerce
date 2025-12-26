# Documentation

This directory contains all technical documentation for the Agentic E-Commerce project.

## Documentation Structure

```
docs/
├── README.md                      # This file
├── design-doc.md                  # Original project goals and milestones
├── technical-design-docs/         # Technical design documents (BEFORE implementation)
│   ├── README.md
│   └── 000-template.md
└── adr/                           # Architecture Decision Records (AFTER decisions)
    ├── README.md
    └── 000-template.md
```

## Documentation Types

### Technical Design Documents (`/technical-design-docs`)

**Purpose:** Plan features and systems **before implementation**

**When to use:**
- Designing new features or major changes
- Planning refactoring work
- Proposing architectural changes
- Before starting complex multi-component work

**Template:** `technical-design-docs/000-template.md`

**Read more:** [technical-design-docs/README.md](technical-design-docs/README.md)

### Architecture Decision Records (`/adr`)

**Purpose:** Document architectural decisions **after they're made**

**When to use:**
- After choosing between technology options
- When making architectural trade-offs
- When establishing patterns or conventions
- To record the "why" behind key decisions

**Template:** `adr/000-template.md`

**Read more:** [adr/README.md](adr/README.md)

## Quick Reference

| What | Where | When | Template |
|------|-------|------|----------|
| **Design Docs** | `/technical-design-docs/NNN-feature.md` | Before building | `technical-design-docs/000-template.md` |
| **ADRs** | `/adr/NNN-decision.md` | After deciding | `adr/000-template.md` |

## Key Differences

| Design Doc | ADR |
|------------|-----|
| Written **before** implementation | Written **after** decision |
| Plans the "what" and "how" | Records the "why" |
| Implementation details and milestones | Decision rationale and trade-offs |
| Updated during development | Immutable once accepted |
| Archived when feature is complete | Permanent historical record |

## Examples

### Design Doc Example
You want to add price history tracking:
1. Copy `technical-design-docs/000-template.md` → `001-price-history-tracking.md`
2. Fill in: goals, architecture, data model, implementation plan
3. Get review and approval
4. Implement the feature

### ADR Example
You decided to use ScraperAPI instead of Playwright:
1. Copy `adr/000-template.md` → `001-use-scraperapi.md`
2. Document: context, decision, alternatives considered, consequences
3. Mark as "Accepted"
4. Use as reference for why this choice was made

## Contributing Documentation

1. Use the appropriate template
2. Follow the naming convention: `NNN-short-title.md`
3. Update the index in the respective README
4. Keep documentation up-to-date as decisions evolve