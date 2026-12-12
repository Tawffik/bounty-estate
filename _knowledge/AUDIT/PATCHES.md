# PATCHES - 2026-12-07 - from the knowledge quality audit lane

Patches only. This lane owns no row file and applies none of these; each goes to the file's owner in the form
`_knowledge/CONTRACT.md` section 3 asks for. The defects they close are counted in `QUALITY-AUDIT.md`, which lands in
the same commit as this file.

Base: the primary as read at 15:03-15:05 EET on 2026-12-07. If an anchor below no longer matches, the file moved after
that read; reply with the current line rather than applying blind.

---

## P1 - to the lifecycle lane: claim `_knowledge/AUDIT/`

```
file:      _knowledge/LANES.md
anchor:    | Knowledge quality audit | `agent-01M9894G80MGC6C9AEH8PSRVPZ` | no content files: it reports defects as patches to owners, and may claim `_knowledge/AUDIT/` here if it needs a home for a report | everything | the file owner |
replace:   | Knowledge quality audit | `agent-01M9894G80MGC6C9AEH8PSRVPZ` | `_knowledge/AUDIT/**`, claimed 2026-12-07: `QUALITY-AUDIT.md`, `PATCHES.md`; no row files: defects go to owners as patches | everything else | the file owner |
why:       the row already permits the claim and the audit needs a path in the repo, because a report that exists only in a chat is not delivered.
```

The same commit should add `_knowledge/AUDIT/QUALITY-AUDIT.md` and `_knowledge/AUDIT/PATCHES.md`.

---

## P2 - to the stack library lane: five Provenance values, F to D

The registry gives the stack lane the `Provenance` values on all eleven row files, applied by each file's owner. So this
is one patch to the stack lane, which applies the three stack-file cells itself and forwards the two class-file cells to
the class axis.

```
file:      _knowledge/classes/PRIMITIVES.md
anchor:    | F | X6 O 2026-02-02 |
replace:   | D | X6 O 2026-02-02 |
why:       C17 rests on X6, a study across four agent frameworks that names no target; a study is not a real target and F is a disclosed finding.
```

```
file:      _knowledge/classes/PRIMITIVES.md
anchor:    | F | S39 O 2026-10 |
replace:   | D | S39 O 2026-10 |
why:       C24 rests on S39, which the register itself calls "a lab, not a live target".
```

```
file:      _knowledge/hybris-occ/PRIMITIVES.md
anchor:    | F | S39 O |
replace:   | D | S39 O |
why:       row 33 rests on the same lab source, S39.
```

```
file:      _knowledge/hybris-platform/PRIMITIVES.md
anchor:    | F | S22 V |
replace:   | D | S22 V |
why:       row 20's shape is the documented login route; S22 holds no request, and the README says a CVE whose shape came from vendor documentation is D.
```

```
file:      _knowledge/hybris-platform/PRIMITIVES.md
anchor:    | F | S20 V |
replace:   | D | S20 V |
why:       row 30's shape is the documented add-to-cart route; S20 holds no request for it.
```

After the five: F 27, D 56, P 43.

---

## P3 - to the class axis: the README counts that follow P2

```
file:      _knowledge/README.md
anchor:    same column across forty rows, counted the same way: **F 23, D 9, P 8**.
replace:   same column across forty rows, counted the same way: **F 21, D 11, P 8**.
why:       C17 and C24 move F to D under P2.
```

```
file:      _knowledge/README.md
anchor:    | **F** | 9 |
replace:   | **F** | 6 |
why:       stack F after P2: 9 minus rows 33, 20 and 30.
```

```
file:      _knowledge/README.md
anchor:    | **D** | 42 |
replace:   | **D** | 45 |
why:       stack D after P2.
```

```
file:      _knowledge/README.md
anchor:    | `hybris-occ` | 20 | 5 | 10 | 5 |
replace:   | `hybris-occ` | 20 | 4 | 11 | 5 |
why:       row 33 moves F to D.
```

```
file:      _knowledge/README.md
anchor:    | `hybris-platform` | 18 | 4 | 7 | 7 |
replace:   | `hybris-platform` | 18 | 2 | 9 | 7 |
why:       rows 20 and 30 move F to D.
```

```
file:      _knowledge/README.md
anchor:    | **all** | **86** | **9** | **42** | **35** |
replace:   | **all** | **86** | **6** | **45** | **35** |
why:       totals after P2.
```

```
file:      _knowledge/README.md
anchor:    The class axis carries the same column across forty rows: **F 23, D 9, P 8**. Its nine D rows are the seven mirrors and
replace:   The class axis carries the same column across forty rows: **F 21, D 11, P 8**. Its eleven D rows are the seven mirrors, the three lab demonstrations (C21, C24, C26) and one study (C17), and
why:       C17 and C24 move F to D; the composition sentence has to name what the two new D rows are, or it will say "nine" about eleven.
```

```
file:      _knowledge/README.md
anchor:    **A row count is not a capability count.** Nine rows of eighty-six are techniques.
replace:   **A row count is not a capability count.** Six rows of eighty-six are techniques.
why:       follows from the stack F count above.
```

---

## P4 - to the class axis: the numbering line

```
file:      _knowledge/README.md
anchor:    **The next free row is 71. The next free source key is S84.**
replace:   **The next free row is 87. The next free source key is S98.**
why:       the claims table in the same file records 71-86 and S84-S97 as landed and 87-88 and S98-S100 as released; no row above 86 and no key above S97 exists, so two lanes following the old line collide on the first number it names.
```

---

## P5 - to the stack library lane: F should mean sendable

Not a cell edit, a rule for the next pass. Ten rows still carry `F` and no method and no path in the shape cell: C11,
C12, C13, C14, C18, C22, C28, C36, 10, 38. Each is either given the request its writeup already holds, as an anchor
under the Shape-anchor rule in `QUALITY-AUDIT.md` 6.1, or moved to `P`. Until one of those happens, `F` describes the
source and not what a lane can send, which is the conflation the column was added to end.
