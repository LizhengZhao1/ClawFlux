# Sprint ToDo (2-Week Overview)

## Purpose
- Single daily check-in dashboard for Week 1 + Week 2.
- Quick navigation to detailed plans:
  - `Week1_ToDo.md`
  - `Week2_ToDo.md`

## Sprint Outcome Target
- Week 1: real-time subagent observability is live in Task/Agents UI.
- Week 2: runtime is stable/recoverable with actionable controls and result acceptance.

## Progress Summary
- [ ] Week 1 completed
- [ ] Week 2 completed
- [ ] Sprint completed

## Daily Check-in Board

### Week 1 (Observable Runtime)
- [ ] Day 1 - Event Contract Unification
  - Detail: `Week1_ToDo.md`
  - Status: `Not Started`
- [ ] Day 2 - Event Bus Subscription Capability
  - Detail: `Week1_ToDo.md`
  - Status: `Not Started`
- [ ] Day 3 - SSE API Endpoint
  - Detail: `Week1_ToDo.md`
  - Status: `Not Started`
- [ ] Day 4 - Orchestrator Instrumentation
  - Detail: `Week1_ToDo.md`
  - Status: `Not Started`
- [ ] Day 5 - Frontend Live Updates (Task Detail)
  - Detail: `Week1_ToDo.md`
  - Status: `Not Started`
- [ ] Day 6 - Frontend Live Updates (Agents Page)
  - Detail: `Week1_ToDo.md`
  - Status: `Not Started`
- [ ] Day 7 - Integration, Regression, Docs
  - Detail: `Week1_ToDo.md`
  - Status: `Not Started`

### Week 2 (Stability, Control, Recovery)
- [ ] Day 8 - Persistence Foundation
  - Detail: `Week2_ToDo.md`
  - Status: `Not Started`
- [ ] Day 9 - Recovery and Restart Behavior
  - Detail: `Week2_ToDo.md`
  - Status: `Not Started`
- [ ] Day 10 - Action Semantics Completion
  - Detail: `Week2_ToDo.md`
  - Status: `Not Started`
- [ ] Day 11 - Local Tooling Minimum Viable Execution
  - Detail: `Week2_ToDo.md`
  - Status: `Not Started`
- [ ] Day 12 - Result Acceptance Flow
  - Detail: `Week2_ToDo.md`
  - Status: `Not Started`
- [ ] Day 13 - Stream + UI Hardening
  - Detail: `Week2_ToDo.md`
  - Status: `Not Started`
- [ ] Day 14 - Full Regression, Docs, Release Readiness
  - Detail: `Week2_ToDo.md`
  - Status: `Not Started`

## Daily Update Template (Copy Per Day)

```md
### Day X Update
- Date:
- Plan commits:
  - Commit 1:
  - Commit 2:
  - Commit 3:
- Completed:
- Blockers:
- Tests run:
  - Backend: `make test` / `make lint`
  - Frontend: `cd web && npm run test` / `cd web && npm run build`
- Result:
  - [ ] Day exit criteria met
- Notes for next day:
```

## Weekly Exit Checklist

### Week 1 Exit
- [ ] Task Detail updates without manual refresh
- [ ] Agents page shows live subagent transitions
- [ ] One stable end-to-end flow for `file_organization`
- [ ] Stream tests are passing
- [ ] Manual validation steps documented

### Week 2 Exit
- [ ] Core runtime data survives restart
- [ ] Action semantics are deterministic and documented
- [ ] `repo_diagnosis` consumes real tool outputs
- [ ] Result acceptance flow is functional end-to-end
- [ ] Recovery + action + approval integration tests are passing

## Command Quick Reference
- Backend:
  - `make test`
  - `make lint`
- Frontend:
  - `cd web && npm run test`
  - `cd web && npm run build`

## Risk Radar (Check Daily)
- Event storm impact on frontend responsiveness
- SSE disconnect/subscriber leak issues
- Event payload drift between backend and frontend
- Repository backend mismatch (in-memory vs DB)
- Tool execution safety regressions
