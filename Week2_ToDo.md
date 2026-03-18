# Week 2 ToDo (Stability, Control, and Recovery)

## Week Goal
- Upgrade Week 1 real-time observability into a stable and recoverable runtime.
- Replace critical in-memory paths with persistence for core lifecycle objects.
- Complete action semantics (`pause/resume/retry/stop/reject`) and result acceptance flow.
- Turn key local tools from placeholder behavior into minimally useful execution.

## Definition of Done (End of Week)
- Core runtime data survives service restart (task/run/subagent/events/checkpoints).
- Action operations produce predictable state transitions and consistent events.
- `repo_diagnosis` uses real tool outputs (not only stubs) for at least one useful flow.
- Result Center supports real acceptance actions (not only view/rollback).
- Integration tests cover restart recovery + action control + approval flow.

## Execution Rules (Daily)
- Keep each commit focused and reversible.
- Run `make test` after each major backend change.
- Run `npm run test` in `web/` after each major frontend change.
- If state/enum/schema changes, update:
  - `app/domain/enums.py`
  - `docs/architecture.md`
  - `docs/api-contracts.md`
- If rollback semantics change, update:
  - `docs/adr/002-rollback-strategy.md`

## Day 8 - Persistence Foundation (7-9h)

### Commit 1: Introduce SQLAlchemy models/repositories for core entities (3h)
- Files:
  - `app/repositories/` (new SQL repositories)
  - `app/db/base.py`
  - `app/db/session.py`
- Tasks:
  - add DB-backed repository implementations for `Task`, `Run`, `SubAgentRun`, `Checkpoint`, `Artifact`, `Action`
  - keep in-memory repos available for fallback/testing

### Commit 2: Wire dependency injection to support DB repo mode (2h)
- Files:
  - `app/api/dependencies.py`
  - `app/core/config.py`
- Tasks:
  - add config switch for repository backend
  - default to DB for local runtime, keep in-memory option for tests

### Commit 3: Repository unit tests for CRUD/list behavior (2-3h)
- Files:
  - `tests/unit/` (new repository tests)

### Day 8 Exit Criteria
- DB-backed repositories can create/read/update/list core entities.
- Existing API tests still run with configured backend.

## Day 9 - Recovery and Restart Behavior (6-8h)

### Commit 1: Restore timeline/detail from DB-backed data (2-3h)
- Files:
  - `app/services/task_query_service.py`
  - `app/services/workflow_service.py`
- Tasks:
  - ensure task detail/timeline comes from persisted records after restart

### Commit 2: Runtime state recovery strategy (2h)
- Files:
  - `app/runtime/repository.py`
  - `app/runtime/state.py`
- Tasks:
  - define recovery behavior for in-progress states
  - ensure waiting states remain consistent after restart

### Commit 3: Integration test for restart persistence (2h)
- Files:
  - `tests/integration/` (new recovery test)

### Day 9 Exit Criteria
- After restart, `GET /tasks/{task_id}/detail` still has timeline/subagent/checkpoint data.
- Waiting-for-approval/input states remain recoverable.

## Day 10 - Action Semantics Completion (7-9h)

### Commit 1: Define explicit action-state transition table (2h)
- Files:
  - `app/services/action_service.py`
  - `app/domain/enums.py` (if needed)
- Tasks:
  - codify transitions for `pause/resume/retry/stop/reject/approve/provide_input`

### Commit 2: Emit consistent events for all actions (2-3h)
- Files:
  - `app/services/action_service.py`
  - `app/services/event_service.py`
  - `app/events/models.py` (if new action event types are needed)

### Commit 3: Contract + architecture docs sync (1-2h)
- Files:
  - `docs/api-contracts.md`
  - `docs/architecture.md`

### Day 10 Exit Criteria
- Every supported action produces deterministic state and event outcomes.
- API/docs are aligned with runtime behavior.

## Day 11 - Local Tooling Minimum Viable Execution (6-8h)

### Commit 1: Implement read-only repo inspection tools (2-3h)
- Files:
  - `app/tools/local.py`
  - `app/tools/models.py`
- Tasks:
  - implement usable behavior for `read_repo` and `search_code`
  - return structured output (summary + raw snippets)

### Commit 2: Improve `run_tests` dry-run and guarded execution path (2h)
- Files:
  - `app/tools/local.py`
  - `app/services/hitl_service.py` (if approval integration changes)
- Tasks:
  - support non-destructive test command execution path
  - preserve approval gate for risky operations

### Commit 3: Add tool-focused tests (2h)
- Files:
  - `tests/unit/test_local_tools.py` (new or extend existing)

### Day 11 Exit Criteria
- `repo_diagnosis` can consume real tool output.
- Tool errors are surfaced in structured result + events.

## Day 12 - Result Acceptance Flow (6-8h)

### Commit 1: Add backend acceptance APIs (`accept/reject/refine`) (2-3h)
- Files:
  - `app/api/routes/results.py`
  - `app/services/result_service.py`
  - `app/schemas/` (new request/response if needed)
- Tasks:
  - implement result decision actions and artifact status transition

### Commit 2: Wire frontend buttons to real APIs (2h)
- Files:
  - `web/src/api/results.ts`
  - `web/src/pages/ArtifactDetailPage.tsx`
  - `web/src/pages/ResultsPage.tsx`

### Commit 3: Integration tests for acceptance flow (2h)
- Files:
  - `tests/integration/` (new result acceptance tests)

### Day 12 Exit Criteria
- Result Center supports real acceptance operations, not disabled placeholders.
- Decision history is queryable and reflected in UI state.

## Day 13 - Stream + UI Hardening (6-8h)

### Commit 1: Add stream backpressure/throttle strategy (2h)
- Files:
  - backend stream route files
  - `web/src/pages/TaskDetailPage.tsx`
  - `web/src/pages/AgentsPage.tsx`
- Tasks:
  - reduce UI churn under bursty event traffic

### Commit 2: Add SSE reconnect robustness (`last_event_id` optional) (2-3h)
- Files:
  - stream API route
  - frontend SSE client wrapper

### Commit 3: Add focused front-end tests for live updates (2h)
- Files:
  - `web/src/` test files

### Day 13 Exit Criteria
- Stream remains usable during high event volume.
- Reconnect does not duplicate or lose critical state updates (within defined limits).

## Day 14 - Full Regression, Docs, and Release Readiness (7-9h)

### Commit 1: End-to-end scenario validation and bug fixes (2-3h)
- Flows:
  - create task -> live run -> approval -> resume -> result decision
  - restart service -> recover task detail and timeline

### Commit 2: Test suite hardening and cleanup (2-3h)
- Files:
  - `tests/integration/`
  - `tests/unit/`

### Commit 3: Documentation finalization for Week 2 (2h)
- Files:
  - `docs/manual-validation.md`
  - `docs/api-contracts.md`
  - `docs/architecture.md`
  - `docs/adr/002-rollback-strategy.md` (if rollback behavior changed)

### Day 14 Exit Criteria
- `make test` and `make lint` pass.
- Week 2 DoD is demonstrably satisfied.
- Team can reproduce full flow from docs.

## Suggested Command Checklist
- Backend:
  - `make test`
  - `make lint`
- Frontend:
  - `cd web && npm run test`
  - `cd web && npm run build`

## Risks to Monitor Daily
- Mixed repository backends causing inconsistent read/write behavior.
- Action-state drift between backend logic and frontend assumptions.
- Tool execution safety regressions when moving from stubs to real commands.
- Stream reconnect edge cases creating duplicated UI state updates.

## Stretch (Only If Week Goal Is Already Stable)
- Add DB migration/versioning workflow and rollback scripts.
- Add task replay timeline view in web UI.
- Add runtime metrics dashboard (event throughput, reconnect count, action latency).
