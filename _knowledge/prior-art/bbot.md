# BBOT

**Repo:** https://github.com/blacklanternsecurity/bbot
**Read at:** commit `806554d`, committed 2026-11-18, read 2026-12-07.
**Language:** Python (655 files). 11,506 stars.
**What it is:** a recursive internet scanner: modules emit events, a scan manager routes them to other modules, and scope is carried on every event as a distance from the seed.

**How this was read:** `bbot/scanner/manager.py` (the routing, dedup and egress paths), `bbot/scanner/scanner.py` (scope and word cloud accessors, 1,584 lines), `bbot/core/event/base.py` (event model), `bbot/core/modules.py` (module dependency declarations), `bbot/scanner/target.py` (`in_scope`), `bbot/scanner/dispatcher.py` and `preset/` by listing. The module catalogue and the cloud/agent surfaces were not read.

## 1. What it does well

- **Discovery is an event graph, and the graph is the work plan.** A `BaseEvent` carries `data`, `host`, `url`, `port`, `netloc`, plus `discovery_context` and `scope_distance`. Modules declare `watched_events` and depend on events and on other modules (`core/modules.py`), so the next thing to run is derived from what was just found. Nothing enumerates a fixed pipeline: a new host produces DNS events, which produce HTTP events, which produce URL and technology events, each of which wakes the modules that watch it.
- **Scope is a property of the event, not a filter at the edge.** `scope_distance_modifier` per module decides how far outside the seed a module will still accept events, `target.in_scope` answers for a host, and the egress module (`ScanEgress`) is the one place where `abort_if` and `on_success_callback` run, deliberately with `scope_distance_modifier = None` so it sees everything and decides last. Out-of-scope data can still be used as context while being barred from action, which is exactly the distinction our `OUT-OF-SCOPE.md` files draw by hand.
- **Dedup is scoped to the emitter, on purpose.** `is_incoming_duplicate` hashes with `event.module._outgoing_dedup_hash(event)`, so the same host from two different modules is not a duplicate, and each module can opt out with `suppress_dupes`. Global dedup would have thrown away the second module's finding; per-module dedup keeps provenance and still stops a module from repeating itself.
- **The scanner yields under memory pressure.** `get_incoming_event` sleeps 0 to 5 seconds as memory crosses 90 to 95 percent. A recursive scan that ignores its own resource use is a scan that dies halfway and leaves a partial record that reads like a complete one.
- **Module priority is weighted, not ordered.** Modules are shuffled with weights derived from their priority, so a slow high-priority module cannot starve the rest, and two runs against the same target do not follow an identical order.

## 2. What we take

1. **Two dedup scopes: per-source for recon, global for findings.** Our recon files dedupe across every source at once, which loses which tool found a host; our findings dedupe not at all. Lands in `scripts/zt_fetch.py` (per-source sets) and `scripts/zt_dupe.py` (one global key for findings).
2. **`discovery_context` on every asset row: which source and which seed produced it.** Lands in the asset record under `programmes/<slug>/assets.md` and in `_shared/FETCH-STATE.json`, so a host can always be traced back to the tool that found it.
3. **`scope_distance` on every discovered asset.** A host one hop from a seed and a host six hops out are not the same work, and the distance is free to compute at discovery time. Lands as a column in the asset record and a tie-breaker in `scripts/ahead.py`.
4. **Yielding under pressure in the fetch loop.** The loop delays itself as memory climbs instead of being killed by the runner. Lands in the loop under `scripts/` and its entry in `.github/workflows/harness.yml`.

## 3. What we reject, and why

- **The recursive internet scanner as our recon model.** Thousands of modules against every seed is a volume game for a target list of thousands. Our six roots produced 2,431 assets of which 223 were in scope (TRIAGE.md); the problem is not that we found too few names.
- **Name guessing.** The scan carries a word cloud (`scanner.py:1125`) for guessing further names from what it has seen. For an estate whose failure is unanalysed surface, generating more surface is negative work.
- **Per-run state with no per-item verdicts.** bbot answers "what did we discover"; it does not answer "which classes were tried on this host and how each closed". That is the record we are missing, and it is why bbot is a recon component here, never the harness.
- **The module catalogue and the cloud offering.** We need three or four sources with provenance, not a catalogue; and the cloud scanner moves target data to a third party, which our rules on target data forbid.
