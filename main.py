"""Write the one-shot TypeScript prompt formula to /output/entry.txt."""

import os

ENTRY = """Senior TS dev: build {{APP}} for {{USER}}, zero-bug, one-shot: {{FEATURES}}. Stack {{STACK}}; data {{DATA}}; limits {{LIMITS}}
1 PLAN (5 lines): acceptance, tree, model, risks; reuse patterns; assumptions noted, ask if blocked. No TODO/stub
2 TYPES: strict+noUncheckedIndexedAccess+exactOptionalPropertyTypes; zero any/as/@ts-ignore/!; unknown at edges: parse+validate, never cast; states idle|loading|ok|error|empty.
3 ERRORS: typed Result; failures visible, no silent catch; timeouts+idempotent retries; env-only secrets; sanitize input; minimal design, justify deps.
4 TESTS: unit core+errors; integration flow; property-test invariants; edges empty/invalid/timeout/duplicate/race; no snapshot-only.
5 VERIFY till green, fix causes, never weaken checks: tsc --noEmit; lint --max-warnings=0; test; build; smoke happy/error paths.
6 PROOF: outputs, files, run steps, assumptions, risks. Red gate = NOT SHIPPED.
Swap-in: UI +a11y/responsive; API +auth/rate-limit/codes; CLI +--help/exit codes"""


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
