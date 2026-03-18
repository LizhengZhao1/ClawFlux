# Week 1 ToDo (OpenClaw-style Observable Subagent Runtime)

## Week Goal
- Build real-time subagent observability for Task/Agent panels.
- Deliver backend event streaming (SSE) + richer orchestration events + frontend live updates.
- Keep existing APIs compatible and avoid regressions.

## Definition of Done (End of Week)
- Task Detail updates task/subagent progression without manual refresh.
- Agents page shows live subagent status changes.
- At least one task type (`file_organization`) has stable end-to-end live flow.
- Stream unit/integration tests are added and passing.
- Manual validation steps are documented.

## Execution Rules (Daily)
- Keep each commit focused and reversible.
- Run `make test` after each major backend change.
- Run `npm run test` in `web/` after each major frontend change.
- If a commit changes event payload shape, update `docs/api-contracts.md` in the same commit.

## Day 1 - Event Contract Unification (6-8h)

### Commit 1: Add event types and payload conventions (2h)
- Files:
  - `app/events/models.py`
- Tasks:
  - add/normalize events: `node_started`, `node_completed`, `tool_call_started`, `tool_call_completed`, `tool_call_failed`, `approval_requested`
  - define required payload keys and optional keys in code comments or typed structure

### Commit 2: Update API contract docs (1h)
- Files:
  - `docs/api-contracts.md`
- Tasks:
  - add Event Stream section
  - document payload examples for each event type

### Commit 3: Add/adjust unit tests for event model constraints (2-3h)
- Files:
  - `tests/unit/` (new test file if needed)

### Day 1 Exit Criteria
- Event enum and payload shape are explicit.
- Docs are synchronized with code.

## Day 2 - Event Bus Subscription Capability (6-8h)

### Commit 1: Add subscribe/unsubscribe API to event bus (2-3h)
- Files:
  - `app/events/bus.py`
- Tasks:
  - implement per-task subscribers
  - keep existing query/list behavior unchanged

### Commit 2: Add streaming-oriented tests (2h)
- Files:
  - `tests/unit/test_event_bus_stream.py` (new)
- Tasks:
  - verify publish order
  - verify no cross-task event leakage
  - verify subscriber cleanup behavior

### Commit 3: Small refactor in event service if needed (1-2h)
- Files:
  - `app/services/event_service.py`

### Day 2 Exit Criteria
- Subscribers receive new events in order.
- Unsubscribed handlers stop receiving events.

## Day 3 - SSE API Endpoint (6-8h)

### Commit 1: Implement SSE route (3h)
- Files:
  - `app/api/routes/events_stream.py` (new)
  - `app/main.py`
- Tasks:
  - add `GET /tasks/{task_id}/events/stream`
  - validate task existence
  - stream in SSE format (`event:` + `data:`)

### Commit 2: Add heartbeat and disconnect handling (1-2h)
- Files:
  - `app/api/routes/events_stream.py`

### Commit 3: Integration tests for stream endpoint (2h)
- Files:
  - `tests/integration/test_task_stream_api.py` (new)

### Day 3 Exit Criteria
- `curl` or browser can keep stream open and receive events.
- Disconnect does not crash backend or leave broken state.

## Day 4 - Orchestrator Instrumentation (7-9h)

### Commit 1: Add node-level events in orchestrator (2-3h)
- Files:
  - `app/workflows/langgraph_orchestrator.py`
- Tasks:
  - emit `node_started` before node logic
  - emit `node_completed` after node logic

### Commit 2: Add tool-level events around tool calls (2-3h)
- Files:
  - `app/workflows/langgraph_orchestrator.py`
- Tasks:
  - emit `tool_call_started`/`tool_call_completed`/`tool_call_failed`
  - include status and concise output summary in payload

### Commit 3: Emit approval-requested events and error path status updates (2h)
- Files:
  - `app/workflows/langgraph_orchestrator.py`
  - `app/services/subagent_service.py` (only if needed)

### Day 4 Exit Criteria
- One created task produces readable event flow from plan to approval/completion.
- Tool call outcomes are visible in stream payload.

## Day 5 - Frontend Live Updates (Task Detail First) (6-8h)

### Commit 1: Add SSE client wrapper (2h)
- Files:
  - `web/src/api/events.ts` (new, preferred)
  - or `web/src/api/tasks.ts`

### Commit 2: Subscribe Task Detail to stream (2-3h)
- Files:
  - `web/src/pages/TaskDetailPage.tsx`
- Tasks:
  - connect by `task_id`
  - apply incoming events to local UI state

### Commit 3: Add reconnect and cleanup logic (1-2h)
- Files:
  - `web/src/pages/TaskDetailPage.tsx`

### Day 5 Exit Criteria
- Task Detail updates without manual refresh.
- Stream reconnect works after temporary disconnect.

## Day 6 - Frontend Live Updates (Agents Page) (6-8h)

### Commit 1: Wire stream events into Agents page (2-3h)
- Files:
  - `web/src/pages/AgentsPage.tsx`
- Tasks:
  - merge by `subagent_run_id`
  - update status, action, latest tool info, updated time

### Commit 2: Add lightweight throttling/debouncing (1-2h)
- Files:
  - `web/src/pages/AgentsPage.tsx`

### Commit 3: Add UI smoke checks/tests (2h)
- Files:
  - `web/src/` tests (new or existing test files)

### Day 6 Exit Criteria
- Agents page reflects live transitions.
- UI remains responsive under bursty event streams.

## Day 7 - Integration, Regression, and Docs (6-8h)

### Commit 1: End-to-end validation and fixes (2-3h)
- Flow:
  - create task -> planner/scanner events -> approval pending -> submit approval

### Commit 2: Test hardening (2h)
- Files:
  - `tests/integration/test_task_stream_api.py`
  - related regression tests as needed

### Commit 3: Manual validation docs update (1-2h)
- Files:
  - `docs/manual-validation.md`
- Tasks:
  - add stream verification steps
  - include expected event sequence examples

### Day 7 Exit Criteria
- Stream tests pass.
- Existing tests still pass.
- Manual validation doc is enough for a teammate to reproduce.

## Suggested Command Checklist
- Backend:
  - `make test`
  - `make lint`
- Frontend:
  - `cd web && npm run test`
  - `cd web && npm run build`

## Risks to Monitor Daily
- Event storm causing frontend performance issues.
- SSE subscriber leaks after disconnect.
- Event payload drift between backend and frontend.
- Silent failures that do not produce failure events.

## Stretch (Only If Week Goal Is Already Stable)
- Add `last_event_id` resume support for SSE reconnect.
- Add richer tool metrics (`duration_ms`, `error_code`).
- Add compact event inspector panel in Task Detail.
