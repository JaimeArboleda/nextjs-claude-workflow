# Claude Development Guide

## Required Reading at Session Start

**Always read first:**
- `@.claude/workflow.md` - Development process (iterations, commands)
- `@.claude/documentation-rules.md` - How to document
- `@docs/overview.md` - Project architecture and tech decisions

## Project Rules

### ALWAYS:
- Write tests for significant changes
- Validate user inputs
- Handle loading and error states in components
- Ensure mobile responsiveness
- On database changes, ask user if a new migration is needed or if the initial schema can be updated in place

### NEVER:
- Commit secrets or API keys
- Use TypeScript `any` type

### WHEN IN DOUBT:
- Product requirements: `docs/overview.md` and current iteration plan
- Architecture: `docs/overview.md`
- APIs: `docs/apis/`
- Database: `docs/database.md`
- **If ambiguous, ask before implementing**

## Code Conventions

### Naming
- Components: `PascalCase.tsx`
- Functions: `camelCase()`
- Constants: `UPPER_SNAKE_CASE`
- Files: `kebab-case.ts`

### TypeScript
- Use `type` for objects, `interface` for extensible contracts
- Avoid `any`, use `unknown` if truly unknown
- Define explicit return types

### Testing
- Co-locate: `component.tsx` -> `component.test.tsx`
- Descriptive names: `it('should update state when user submits form')`

## Design Principles

1. **Mobile-first** - Design for mobile, scale up
2. **Accessible** - WCAG 2.1 AA minimum
3. **Performance** - Lighthouse > 90
