fetched 2026-12-09 from https://github.com/cure53/DOMPurify/blob/main/README.md

DOMPurify, the project README. Two sentences: the taxonomy the sanitiser names for the tricks it defends against,
and its own statement that it cannot undo a mutation that already fired before sanitising. The second is the rule
the mutation half of the parser family rests on: the tree is what matters, and a sanitised string can be
re-parsed into a different tree. Copied from the fetched page without editing; the page carries no publication
date of its own, so the date on this capture is the fetch date.

```
mutation XSS, namespace confusion, DOM clobbering, rawtext breakouts, and more

DOMPurify cannot undo engine mutations that already fired _before_ `sanitize()` was called (a patch applied on connection, a `selectedcontent` re-clone, and so on).
```
