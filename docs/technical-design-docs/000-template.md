# [Feature/System Name] - Technical Design Doc

**Author(s):** [Your Name]
**Date:** YYYY-MM-DD
**Status:** [Draft | In Review | Approved | Implemented]
**Related ADRs:** [ADR-XXX, ADR-YYY]

## Summary

A brief (2-3 sentence) overview of what this design doc covers. What problem does it solve? What are we building?

## Goals

What are we trying to achieve?

- Goal 1
- Goal 2
- Goal 3

## Non-Goals

What are we explicitly NOT doing in this design?

- Non-goal 1
- Non-goal 2

## Background

### Current State

What is the current situation? What exists today?

### Problem Statement

What problem are we solving? Why is this important?

### Context

Any relevant context, constraints, or requirements that inform this design.

## Proposed Solution

### High-Level Overview

A narrative description of the proposed solution. How does it work at a high level?

### Architecture

Describe the system architecture. Include diagrams if helpful.

```
[Component A] --> [Component B] --> [Component C]
     |                  |
     v                  v
[Storage]          [External API]
```

#### Components

**Component A**
- Responsibility:
- Interfaces:
- Dependencies:

**Component B**
- Responsibility:
- Interfaces:
- Dependencies:

### Data Model

What data structures, schemas, or models are needed?

```python
class Example:
    field1: str
    field2: int
```

### API Design

#### Public Interfaces

```python
def function_name(param: Type) -> ReturnType:
    """What does this do?"""
    pass
```

#### Internal Interfaces

If applicable, describe internal APIs or interfaces between components.

### State Management

How is state handled? What flows through the system?

### Error Handling

How are errors detected, handled, and surfaced?

## Implementation Plan

### Phase 1: [Name]
- Task 1
- Task 2

### Phase 2: [Name]
- Task 1
- Task 2

### Milestones

- [ ] Milestone 1 - Description
- [ ] Milestone 2 - Description
- [ ] Milestone 3 - Description

## Testing Strategy

### Unit Tests
What needs unit test coverage?

### Integration Tests
What integration points need testing?

### End-to-End Tests
What user flows or scenarios need E2E coverage?

### Performance Tests
If applicable, how will performance be validated?

## Alternatives Considered

### Alternative 1: [Name]

**Description:**
Brief description of this alternative.

**Pros:**
- Pro 1
- Pro 2

**Cons:**
- Con 1
- Con 2

**Why not chosen:**
Explanation of why this wasn't selected.

### Alternative 2: [Name]

**Description:**
Brief description of this alternative.

**Pros:**
- Pro 1
- Pro 2

**Cons:**
- Con 1
- Con 2

**Why not chosen:**
Explanation of why this wasn't selected.

## Risks and Mitigations

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|------------|
| Example risk | High | Medium | How we'll address it |

## Security Considerations

- What security implications does this design have?
- What threats need to be considered?
- What security measures are included?

## Performance Considerations

- What are the performance requirements?
- What are the expected load patterns?
- How does this scale?
- Are there any performance bottlenecks?

## Monitoring and Observability

- What metrics should be tracked?
- What logs are needed?
- What alerts should be configured?

## Rollout Plan

### Deployment Strategy

How will this be deployed? (Canary, feature flags, etc.)

### Rollback Plan

How do we roll back if something goes wrong?

### Migration Path

If replacing existing functionality, how do we migrate?

## Open Questions

- [ ] Question 1?
- [ ] Question 2?
- [ ] Question 3?

## Future Work

What are potential future enhancements or related work that is out of scope now but worth noting?

## References

- Link to related docs
- External resources
- Prior art or inspiration
- Related tickets or issues