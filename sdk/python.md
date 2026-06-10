# Blocklog Python SDK Reference

## `blocklog/_global.py`

### Function: `get_client()`

No description provided.

### Function: `set_client(client)`

No description provided.

## `blocklog/_init_fn.py`

### Function: `init(api_key)`

Initialise the Blocklog SDK.

Call once at application startup — typically right after your other
infrastructure initialisation (logging, config loading, etc.).

Parameters
----------
api_key:
    Your Blocklog API key.  Falls back to the ``BLOCKLOG_API_KEY``
    environment variable when omitted.
base_url:
    Override the default API base URL.  Useful for self-hosted
    deployments.  Falls back to ``BLOCKLOG_BASE_URL``.
signing_key:
    Ed25519 private key used to sign log payloads for tamper-evidence.
    Falls back to ``BLOCKLOG_SDK_SIGNING_KEY``.
timeout:
    Per-request timeout in seconds (default: 10).
max_retries:
    Number of automatic retries on transient failures (default: 3).
debug:
    When ``True``, logs every outbound request to stderr.

Returns
-------
BlocklogClient
    The configured global client instance.  You normally don't need
    to store this — all module-level helpers (``decision``,
    ``approval``, ``incident``, ``replay``, ``verify``,
    ``compliance``) pick it up automatically.

Examples
--------
>>> import blocklog
>>> blocklog.init(api_key="blk_live_...")

>>> # Environment-variable driven (CI / production)
>>> blocklog.init()

## `blocklog/api/approval.py`

### Class: `ApprovalClient`

Manage human approval workflows (HITL).

Accessed as ``client.approval``.

Examples
--------
>>> client.approval.request(
...     decision_id="dec_abc123",
...     reason="Trade exceeds $500k threshold",
...     reviewer="risk-team@fund.com",
... )

#### Methods

**`request(decision_id)`**

Request human approval for a decision or log entry.

This is a **non-blocking** operation.  It registers the approval
request in Blocklog and triggers any configured webhooks or
notification rules.  Execution continues immediately.

Parameters
----------
decision_id:
    UUID of the decision requiring approval.
reason:
    Human-readable explanation of why approval is needed.
reviewer:
    Email or identifier of the intended reviewer.
log_id:
    UUID of the specific log entry, if approval is on a log
    rather than a top-level decision.
metadata:
    Extra context to attach to the approval request.

Returns
-------
dict
    Backend response confirming the request was registered.

**`reject(reviewer)`**

Record that a reviewer has rejected a decision.

Parameters
----------
reviewer:
    Identity of the person rejecting.
reason:
    Explanation for the rejection.
decision_id:
    Optional reference to the decision being rejected.

**`escalate(from_reviewer, to_reviewer)`**

Escalate an approval request to a different reviewer.

Parameters
----------
from_reviewer:
    Current reviewer escalating the decision.
to_reviewer:
    Target reviewer who should take over.
reason:
    Explanation for the escalation.

**`list_overrides()`**

Return all HITL override records for the company.

Returns
-------
list[dict]
    List of override records (approvals that changed an outcome).

**`get_override(override_id)`**

Fetch a specific HITL override record.

Parameters
----------
override_id:
    Integer ID of the override.

**`audit_trail()`**

Return the full HITL audit trail for the company.

Includes all approve / reject / escalate events in reverse
chronological order.

Returns
-------
list[dict]
    Ordered list of HITL audit log entries.

## `blocklog/api/compliance.py`

### Class: `ComplianceClient`

Generate and manage compliance reports.

Accessed as ``client.compliance``.

Examples
--------
>>> report = client.compliance.generate(
...     trace_id="trace-abc",
...     framework="SOC2",
... )
>>> share_url = client.compliance.share(report["id"], expires_in=86400)

#### Methods

**`generate(trace_id)`**

Generate a compliance report.

Parameters
----------
trace_id:
    Scope the report to a specific trace.  Omit to generate a
    company-wide report.
framework:
    Compliance framework (``"SOC2"``, ``"GDPR"``, ``"ISO27001"``…).
date_from:
    ISO-8601 start of the reporting window.
date_to:
    ISO-8601 end of the reporting window.
metadata:
    Arbitrary extra data to embed in the report.

Returns
-------
dict
    The generated report record.

**`get(report_id)`**

Fetch a compliance report by ID.

**`list()`**

List all compliance reports for the company.

**`dashboard()`**

Return the compliance dashboard summary.

**`share(report_id)`**

Create a shareable link for a compliance report.

Parameters
----------
report_id:
    UUID of the report to share.
expires_in:
    Seconds until the share link expires.
recipient_email:
    Optional email of the recipient (for audit purposes).

Returns
-------
dict
    Response including ``share_url`` or ``token``.

**`export(report_id)`**

Export a compliance report as JSON.

Parameters
----------
report_id:
    UUID of the report to export.
download:
    When ``True``, request the binary download stream (returned
    as raw content from the backend).

## `blocklog/api/decisions.py`

### Class: `DecisionsClient`

Manage AI Decision records.

Accessed as ``client.decisions``.

Examples
--------
>>> decision = client.decisions.create(
...     decision_type="BUY",
...     asset="TSLA",
...     confidence=0.91,
... )
>>> client.decisions.timeline(decision["id"])

#### Methods

**`create(decision_type)`**

Create a new AI Decision record.

Parameters
----------
decision_type:
    Short identifier for the decision category (``"BUY"``,
    ``"SELL"``, ``"APPROVE"``…).
asset:
    Asset or resource this decision concerns.
confidence:
    Model confidence score 0–1.
metadata:
    Arbitrary extra data to store with the decision.
trace_id:
    Associate with an existing trace.
session_id:
    Associate with an existing session.
agent_id:
    Identifier of the agent making the decision.

Returns
-------
dict
    The created decision record from the backend.

**`list()`**

List all decisions for the authenticated company.

Returns
-------
list[dict]
    List of decision records.

**`get(decision_id)`**

Fetch a single decision by ID.

Parameters
----------
decision_id:
    UUID of the decision.

**`verify(decision_id)`**

Verify a decision against the blockchain anchor.

Parameters
----------
decision_id:
    UUID of the decision to verify.

Returns
-------
dict
    Verification result with Merkle proof and blockchain anchor
    details.

**`timeline(decision_id)`**

Return the chronological event timeline for a decision.

Parameters
----------
decision_id:
    UUID of the decision.

**`evidence(decision_id)`**

Return the evidence bundle for a decision.

Parameters
----------
decision_id:
    UUID of the decision.

**`replay(decision_id)`**

Return the replay data attached to a specific decision.

For a full forensic replay session, use ``client.replay.create()``.

Parameters
----------
decision_id:
    UUID of the decision.

## `blocklog/api/incidents.py`

### Class: `IncidentHandle`

A live handle to a specific incident returned by ``create()`` or ``get()``.

Provides a fluent, object-oriented interface to the incident lifecycle.

Examples
--------
>>> inc = client.incidents.create(title="Anomalous SELL on AAPL", trace_id="...")
>>> inc.assign("alice@fund.com")
>>> inc.annotate("Reviewing related decisions from the same session")
>>> inc.resolve(summary="False positive — model weights corrected")

#### Methods

**`title()`**

No description provided.

**`status()`**

No description provided.

**`severity()`**

No description provided.

**`assign(assignee)`**

Assign this incident to a team member.

**`resolve(summary)`**

Mark this incident as resolved.

**`close()`**

Close this incident.

**`annotate(text)`**

Add an annotation (comment/note) to this incident.

**`add_workspace_item(item_type, reference_id)`**

Add a workspace item (trace, decision, log) to this incident.

**`report()`**

Generate (or retrieve) the investigation report for this incident.

**`annotations()`**

Return all annotations on this incident.

**`workspace()`**

Return workspace items pinned to this incident.

**`refresh()`**

Re-fetch the latest state from the backend.

### Class: `IncidentsClient`

Manage the full incident lifecycle.

Accessed as ``client.incidents``.

Examples
--------
>>> inc = client.incidents.create(
...     title="Unexpected SELL on AAPL",
...     trace_id="trace-abc",
...     severity="high",
... )
>>> inc.assign("alice@fund.com")
>>> inc.resolve(summary="False positive — corrected")

#### Methods

**`create(title)`**

Create a new incident.

Parameters
----------
title:
    Short title describing the incident.
trace_id:
    UUID of the trace associated with this incident.
severity:
    ``"low"``, ``"medium"``, ``"high"``, or ``"critical"``.
description:
    Longer free-text description.
metadata:
    Arbitrary extra fields.

Returns
-------
IncidentHandle
    A live handle to the created incident.

**`get(incident_id)`**

Fetch a single incident by ID.

**`list()`**

List all incidents for the authenticated company.

**`update(incident_id)`**

Partially update an incident's fields.

**`assign(incident_id)`**

Assign an incident to a reviewer.

**`resolve(incident_id)`**

Mark an incident as resolved.

**`close(incident_id)`**

Close an incident.

**`report(incident_id)`**

Generate the investigation report for an incident.

**`get_report(incident_id)`**

Retrieve a previously generated investigation report.

**`annotate(incident_id)`**

Add a text annotation to an incident.

**`annotations(incident_id)`**

Return all annotations on an incident.

**`add_workspace_item(incident_id)`**

Pin a workspace item (trace, decision, log) to an incident.

**`workspace_items(incident_id)`**

Return workspace items pinned to an incident.

## `blocklog/api/init.py`

### Function: `init(api_key)`

Initialize the Blocklog SDK.

## `blocklog/api/replay.py`

### Class: `ReplaySession`

A forensic replay session.

Wraps a backend replay session and provides lazy-loaded access to
all sub-resources: timeline, root cause, causal graph, staleness
heatmap, divergences, and counterfactuals.

Obtained from ``client.replay.create()`` or ``blocklog.replay()``.

Examples
--------
>>> session = client.replay.create(trace_id="trace-abc")
>>> session.timeline()
>>> session.root_cause()
>>> session.compare(other_trace_id="trace-def")

#### Methods

**`raw()`**

The full raw session data from the backend.

**`timeline()`**

Return the chronological event timeline for this replay.

Returns
-------
list[dict]
    Ordered list of timeline items.

**`root_cause()`**

Perform root-cause analysis on this replay.

The backend applies heuristics to detect:
- Stale context / data freshness violations
- Policy violations (authorization denied)
- Integrity failures (receipt status anomalies)

Returns
-------
dict
    Keys: ``detected``, ``root_cause_type``, ``description``,
    ``confidence``, ``remediation``.

**`causal_graph()`**

Return the causal graph (nodes + edges) for this replay.

Useful for visualising the chain of causality across agents,
tools, decisions, and execution receipts.

Returns
-------
dict
    Keys: ``nodes``, ``edges``.

**`staleness()`**

Return the staleness heatmap for data sources used in this replay.

Returns
-------
dict
    Keys: ``overall_staleness_rating``, ``findings``.

**`divergence()`**

Return divergence analysis results for this replay.

Returns
-------
list[dict]
    List of detected divergence events.

**`counterfactual(token_id)`**

Run a counterfactual (what-if) simulation on this replay.

Parameters
----------
token_id:
    The execution token ID to simulate against.
modified_inputs:
    Dict of input fields to override in the simulation.

Returns
-------
dict
    Counterfactual analysis result.

**`compare(other_trace_id)`**

Compare this replay session against another trace.

Creates a new replay session for ``other_trace_id``, then runs a
forensic comparison against this session.

Parameters
----------
other_trace_id:
    Trace ID of the session to compare against.

Returns
-------
dict
    Comparison result including ``differences`` list.

### Class: `ReplayClient`

Manage forensic replay sessions.

Accessed as ``client.replay``.

Examples
--------
>>> session = client.replay.create(trace_id="trace-abc")
>>> session.root_cause()
>>> session.compare("trace-def")

#### Methods

**`create(trace_id)`**

Create a forensic replay session for a given trace.

Parameters
----------
trace_id:
    The trace to replay.
token_id:
    Execution token ID to bind to this session.
metadata:
    Extra metadata for the replay session.

Returns
-------
ReplaySession
    A session handle with access to all forensic sub-resources.

**`get(replay_session_id)`**

Fetch an existing replay session by ID.

**`timeline(replay_session_id)`**

Return the event timeline for a replay session.

**`root_cause(replay_session_id)`**

Run root-cause analysis on a replay session.

**`causal_graph(replay_session_id)`**

Return the causal graph for a replay session.

**`staleness(replay_session_id)`**

Return staleness heatmap for a replay session.

**`divergence(replay_session_id)`**

Return divergence analysis for a replay session.

**`counterfactual(replay_session_id)`**

Run a counterfactual simulation.

**`compare(baseline_session_id, candidate_session_id)`**

Compare two replay sessions and return a diff of differences.

**`get_comparison(comparison_id)`**

Retrieve a previously computed replay comparison.

## `blocklog/api/traces.py`

### Class: `TracesClient`

Query traces and session timelines.

Accessed as ``client.traces``.

Examples
--------
>>> traces = client.traces.list(event_type="DECISION_COMPLETE", limit=20)
>>> detail  = client.traces.get("trace-uuid")
>>> timeline = client.traces.session_timeline("session-uuid")

#### Methods

**`list()`**

List traces with optional filters.

Parameters
----------
trace_id:
    Filter to a specific trace.
session_id:
    Filter to a specific session.
workflow_id:
    Filter to a specific workflow.
source:
    Filter by event source string.
event_type:
    Filter by event type (e.g. ``"DECISION_COMPLETE"``).
from_ts:
    ISO-8601 lower bound for event timestamp.
to_ts:
    ISO-8601 upper bound for event timestamp.
limit:
    Maximum number of results (1–200, default 50).

Returns
-------
list[dict]
    List of trace/log records.

**`get(trace_id)`**

Fetch detailed information about a specific trace.

Parameters
----------
trace_id:
    UUID of the trace.

**`session_timeline(session_id)`**

Return the paginated event timeline for a session.

Parameters
----------
session_id:
    UUID of the session.
cursor:
    Pagination cursor from a previous response.
limit:
    Max events to return (1–500, default 100).

Returns
-------
dict
    Paginated response with ``items`` and optional ``next_cursor``.

## `blocklog/api/verify.py`

### Class: `VerifyClient`

Cryptographically verify logs, batches, and decisions.

Every item recorded by Blocklog is anchored to a blockchain via a
Merkle tree.  These methods let you prove that a specific log entry
or batch has not been tampered with since it was anchored.

Accessed as ``client.verify``.

Examples
--------
>>> result = client.verify.log("log-uuid-here")
>>> print(result["status"])   # "verified"
>>> print(result["merkle_proof"])

>>> result = client.verify.decision("dec-uuid-here")
>>> print(result["status"])   # "verified"

#### Methods

**`log(log_id)`**

Verify a single log entry against its Merkle proof.

Parameters
----------
log_id:
    UUID of the log entry to verify.

Returns
-------
dict
    Keys: ``status``, ``merkle_proof``, ``batch_anchor``,
    ``time_attestation``, ``details``.

Raises
------
httpx.HTTPStatusError
    If the log is not found or verification fails.

**`batch(batch_id)`**

Verify an entire batch against its blockchain anchor.

Parameters
----------
batch_id:
    ID of the batch to verify.

Returns
-------
dict
    Keys: ``status``, ``anchor_tx``, ``timestamp``,
    ``time_attestation``, ``details``.

**`decision(decision_id)`**

Verify all evidence attached to a decision.

Parameters
----------
decision_id:
    UUID of the decision to verify.

Returns
-------
dict
    Verification summary including Merkle and blockchain evidence.

## `blocklog/approval.py`

### Function: `request(decision_id)`

Request human approval for a decision.

This is a **non-blocking** call — it registers the approval request
and triggers configured webhooks/notifications, then returns
immediately.

Parameters
----------
decision_id:
    UUID of the decision requiring approval.
reason:
    Human-readable explanation of why approval is needed.
reviewer:
    Email / identifier of the intended reviewer.
log_id:
    UUID of a specific log entry, if approval is on a log rather
    than a top-level decision.
metadata:
    Extra context to store with the approval request.

### Function: `reject(reviewer)`

Record that a reviewer has rejected a decision.

Parameters
----------
reviewer:
    Identity of the person rejecting.
reason:
    Explanation for the rejection.
decision_id:
    Optional reference to the decision being rejected.

### Function: `escalate(from_reviewer, to_reviewer)`

Escalate an approval request to a different reviewer.

Parameters
----------
from_reviewer:
    Current reviewer escalating the decision.
to_reviewer:
    Target reviewer who should take over.
reason:
    Explanation for the escalation.

### Function: `list_overrides()`

Return all HITL override records for the company.

### Function: `audit_trail()`

Return the full HITL audit trail in reverse-chronological order.

## `blocklog/async_client.py`

### Class: `AsyncBlocklogClient`

No description provided.

#### Methods

**`event(event_type, payload)`**

No description provided.

**`flush()`**

No description provided.

## `blocklog/batching/buffer.py`

### Class: `EventBuffer`

No description provided.

#### Methods

**`add(event)`**

No description provided.

**`flush()`**

No description provided.

## `blocklog/client.py`

### Class: `BlocklogClient`

The Blocklog client.

Most users should call ``blocklog.init(api_key=...)`` instead of
instantiating this class directly.  The global client is then
accessible to all module-level helpers (``decision``, ``approval``,
``incident``, ``replay``, ``verify``, ``compliance``).

For advanced control, instantiate this class directly::

    from blocklog import BlocklogClient, BlocklogConfig

    client = BlocklogClient(BlocklogConfig(api_key="blk_..."))

Attributes
----------
decisions : DecisionsClient
    Layer 2 client for AI Decision records.
incidents : IncidentsClient
    Layer 2 client for the incident lifecycle.
approval : ApprovalClient
    Layer 2 client for HITL approval workflows.
replay : ReplayClient
    Layer 2 client for forensic replay sessions.
compliance : ComplianceClient
    Layer 2 client for compliance report generation.
verify : VerifyClient
    Layer 2 client for cryptographic verification.
traces : TracesClient
    Layer 2 client for trace/session queries.

#### Methods

**`from_env(cls)`**

Create a client configured entirely from environment variables.

**`add_hook(hook)`**

Register a middleware hook applied to every outbound event payload.

**`session()`**

Open an ``agent_session`` context manager (backward-compatible).

Prefer the ``@blocklog.agent`` decorator for new code.

**`instrument_openai_agents()`**

Auto-instrument the OpenAI Agents SDK.

**`instrument_langchain()`**

Auto-instrument LangChain.

**`instrument_langgraph()`**

Auto-instrument LangGraph.

**`event(event_type, payload)`**

Emit a single event immediately (synchronous).

**`enqueue(event_type, payload)`**

Enqueue an event for batched delivery.

**`flush()`**

Flush the event buffer, sending all queued events.

## `blocklog/compliance.py`

### Function: `generate(trace_id)`

Generate a compliance report.

Parameters
----------
trace_id:
    Scope the report to a specific trace.  Omit for a company-wide
    report.
framework:
    Compliance framework (``"SOC2"``, ``"GDPR"``, ``"ISO27001"``…).
date_from:
    ISO-8601 start of the reporting window.
date_to:
    ISO-8601 end of the reporting window.
metadata:
    Arbitrary extra data to embed in the report.

### Function: `get(report_id)`

Fetch a compliance report by ID.

### Function: `list()`

List all compliance reports for the company.

### Function: `dashboard()`

Return the compliance dashboard summary.

### Function: `share(report_id)`

Create a shareable link for a compliance report.

### Function: `export(report_id)`

Export a compliance report as JSON.

## `blocklog/config.py`

### Class: `BlocklogConfig`

No description provided.

#### Methods

**`from_env(cls)`**

No description provided.

## `blocklog/context/decorators.py`

### Function: `instrumented_agent()`

No description provided.

## `blocklog/context/managers.py`

### Function: `agent_session()`

No description provided.

## `blocklog/context/vars.py`

### Function: `set_context(context)`

No description provided.

### Function: `get_context()`

No description provided.

## `blocklog/decorators/agent.py`

### Function: `agent(func)`

Decorator that traces an AI agent function or class.

Automatically:
- Opens a Blocklog ``agent_session`` (sets trace/session context)
- Emits ``AGENT_START`` event with agent name, version, tags
- Emits ``AGENT_COMPLETE`` event with duration on clean return
- Emits ``AGENT_ERROR`` event with traceback on exception

Can be used with or without arguments:

.. code-block:: python

    @blocklog.agent
    def my_agent(): ...

    @blocklog.agent(name="my-agent", version="2.0")
    def my_agent(): ...

Parameters
----------
func:
    The function to decorate (when used without arguments).
name:
    Human-readable agent name.  Defaults to ``func.__name__``.
version:
    Semver-style version string stored in agent metadata.
tags:
    Optional list of string tags.
metadata:
    Arbitrary extra data stored in the agent metadata.

Returns
-------
Callable
    The decorated function (or a decorator if called with arguments).

## `blocklog/decorators/tool.py`

### Function: `tool(func)`

Decorator that records a tool call as a Blocklog event.

Automatically captures:
- Function name, call arguments
- Return value
- Duration in milliseconds
- Any exception raised

Inherits the trace/session context set by the surrounding ``@agent``.

Can be used with or without arguments:

.. code-block:: python

    @blocklog.tool
    def my_tool(x: int) -> int: ...

    @blocklog.tool(name="my-tool", tags=["external-api"])
    def my_tool(x: int) -> int: ...

Parameters
----------
func:
    The function to decorate (when used without arguments).
name:
    Human-readable tool name.  Defaults to ``func.__name__``.
schema:
    Optional dict describing the input schema (for documentation /
    dashboard display purposes).
tags:
    Optional string tags.
metadata:
    Arbitrary extra data stored with each tool call event.

## `blocklog/incident.py`

### Function: `create(title)`

Create a new incident.

Parameters
----------
title:
    Short title describing the incident.
trace_id:
    UUID of the trace associated with this incident.
severity:
    ``"low"``, ``"medium"``, ``"high"``, or ``"critical"``.
description:
    Longer free-text description.
metadata:
    Arbitrary extra fields.

Returns
-------
IncidentHandle
    A live handle with access to the full lifecycle (assign, resolve,
    close, annotate, report, etc.).

Examples
--------
>>> inc = blocklog.incident.create(
...     title="Unexpected SELL on AAPL",
...     trace_id="trace-abc",
...     severity="high",
... )
>>> inc.assign("alice@fund.com")
>>> inc.resolve(summary="False positive")

### Function: `get(incident_id)`

Fetch an existing incident by ID.

### Function: `list_all()`

List all incidents for the authenticated company.

## `blocklog/integrations/langchain.py`

### Class: `BlocklogLangChainCallbackHandler`

No description provided.

#### Methods

**`on_chain_start(serialized, inputs)`**

No description provided.

**`on_chain_end(outputs)`**

No description provided.

**`on_llm_start(serialized, prompts)`**

No description provided.

**`on_llm_end(response)`**

No description provided.

**`on_tool_start(serialized, input_str)`**

No description provided.

**`on_tool_end(output)`**

No description provided.

### Function: `instrument_langchain(client)`

No description provided.

## `blocklog/integrations/langgraph.py`

### Function: `instrument_langgraph(client)`

No description provided.

## `blocklog/integrations/openai_agents.py`

### Function: `instrument_openai_agents(client)`

No description provided.

## `blocklog/managers/decision.py`

### Class: `DecisionContext`

Live handle to a decision being recorded.

Obtained from the ``decision()`` context manager.  Do not instantiate
directly.

Attributes
----------
id : str | None
    The backend-assigned UUID for this decision.  Available after the
    context body starts executing (set during ``__enter__``).
decision_type : str
    The decision type you passed in (e.g. ``"BUY"``, ``"TRADE"``,
    ``"APPROVE"``).
status : str
    ``"open"`` while inside the ``with`` block, ``"complete"`` on
    clean exit, ``"error"`` on exception.

#### Methods

**`record_input()`**

Record structured inputs that fed into this decision.

Call this before the AI model / logic runs.

Parameters
----------
**kwargs
    Arbitrary key-value pairs describing the inputs.  Will be
    stored verbatim and appear in replays and forensic timelines.

Examples
--------
>>> d.record_input(price=412.50, volume=1_200_000, signal="rsi_oversold")

**`record_output()`**

Record structured outputs / results of this decision.

Call this after the AI model / logic produces a result.

Parameters
----------
**kwargs
    Arbitrary key-value pairs describing the outputs.

Examples
--------
>>> d.record_output(order_id="ord_88", filled_at=413.10, qty=100)

**`tag()`**

Attach one or more string labels to this decision.

Tags appear in the dashboard and can be used to filter/search.

Examples
--------
>>> d.tag("high-value", "requires-review", "momentum-strategy")

**`request_approval(reason, reviewer)`**

Request human approval for this decision (HITL).

This is a **non-blocking** call.  It records the approval request
against the decision and notifies the reviewer (via backend
webhooks / email, as configured in your Blocklog workspace).
Execution continues; it is the caller's responsibility to gate
further actions on approval status.

Parameters
----------
reason:
    Human-readable explanation for why approval is needed.
reviewer:
    Optional email / identifier of the intended reviewer.

Examples
--------
>>> if order_value > 500_000:
...     d.request_approval(
...         reason="Trade exceeds $500k threshold",
...         reviewer="risk-team@fund.com",
...     )

**`verify()`**

Immediately verify this decision against the blockchain anchor.

Returns
-------
dict
    Verification result from ``GET /decisions/{id}/verify``.

### Function: `decision()`

Context manager for recording an AI decision.

Creates a decision record in Blocklog, lets you annotate it with
inputs/outputs, then automatically closes it on exit — cleanly or
with an error event if an exception is raised.

Parameters
----------
type:
    Decision type identifier.  Use a short, uppercase string that is
    meaningful in your domain (``"BUY"``, ``"SELL"``, ``"APPROVE"``,
    ``"REJECT"``, ``"ROUTE"``, ``"SUMMARISE"``…).
asset:
    Optional asset or resource this decision is about
    (``"TSLA"``, ``"customer_123"``, ``"invoice_456"``…).
confidence:
    Optional model confidence score between 0 and 1.
metadata:
    Arbitrary extra fields stored with the decision record.
agent_id:
    Override the agent identity for this decision.  Normally
    inherited from the surrounding ``@agent`` context.
trace_id:
    Override the trace ID.  Normally inherited automatically.

Yields
------
DecisionContext
    A live handle you can use to call ``record_input()``,
    ``record_output()``, ``tag()``, ``request_approval()``, etc.

Examples
--------
>>> with blocklog.decision(type="BUY", asset="TSLA", confidence=0.87) as d:
...     d.record_input(price=412.50, signal="momentum")
...     order = place_order("TSLA", qty=100)
...     d.record_output(order_id=order.id)

## `blocklog/middleware/hooks.py`

### Function: `apply_hooks(payload, hooks)`

No description provided.

## `blocklog/models/events.py`

### Class: `EventEnvelope`

No description provided.

### Class: `SessionContext`

No description provided.

## `blocklog/models/responses.py`

### Class: `IngestResponse`

No description provided.

## `blocklog/replay.py`

### Function: `replay(trace_id)`

Create a forensic replay session for a trace.

Parameters
----------
trace_id:
    The trace to replay.  All events associated with this trace will
    be reconstructed into a timeline, causal graph, and analysis.
token_id:
    Execution token ID to bind to the session (required for
    counterfactual simulations).
metadata:
    Optional extra metadata for the replay session.

Returns
-------
ReplaySession
    A session handle with methods for timeline, root_cause,
    causal_graph, staleness, divergence, counterfactual, and compare.

Examples
--------
>>> session = blocklog.replay("trace-abc")
>>> cause = session.root_cause()
>>> print(cause["description"])

## `blocklog/signing/canonical.py`

### Function: `canonical_json(payload)`

No description provided.

## `blocklog/signing/ed25519.py`

### Function: `pseudo_sign(payload, private_key)`

No description provided.

## `blocklog/transport/auth.py`

### Function: `build_headers(api_key, extra)`

No description provided.

## `blocklog/transport/httpx_async.py`

### Class: `AsyncTransport`

No description provided.

#### Methods

**`request(method, path)`**

No description provided.

## `blocklog/transport/httpx_sync.py`

### Class: `SyncTransport`

No description provided.

#### Methods

**`request(method, path)`**

No description provided.

## `blocklog/transport/retry.py`

### Class: `RetryPolicy`

No description provided.

#### Methods

**`backoff(attempt)`**

No description provided.

**`run(fn)`**

No description provided.

## `blocklog/verify.py`

### Function: `log(log_id)`

Verify a single log entry against its Merkle proof.

Parameters
----------
log_id:
    UUID of the log entry to verify.

Returns
-------
dict
    Keys: ``status``, ``merkle_proof``, ``batch_anchor``,
    ``time_attestation``, ``details``.

### Function: `batch(batch_id)`

Verify an entire batch against its blockchain anchor.

Parameters
----------
batch_id:
    ID of the batch to verify.

Returns
-------
dict
    Keys: ``status``, ``anchor_tx``, ``timestamp``,
    ``time_attestation``, ``details``.

### Function: `decision(decision_id)`

Verify all evidence attached to a specific decision.

Parameters
----------
decision_id:
    UUID of the decision to verify.

Returns
-------
dict
    Verification summary including Merkle and blockchain evidence.

