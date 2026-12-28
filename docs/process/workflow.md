# Workflow

| # | Stage | Output | Gate to the next stage |
| --- | --- | --- | --- |
| 1 | Identify | Issue (bug report or change proposal) | Problem is stated and not a duplicate |
| 2 | Triage | Label and a maintainer's answer | `status:accepted` |
| 3 | Design | RFC, only when required | RFC merged |
| 4 | Plan | Plan comment on the issue | Maintainer agrees |
| 5 | Branch | Branch from current `main` | — |
| 6 | Build | Signed-off commits | Builds without new warnings |
| 7 | Test | Tests and their real results | `run_tests.py` passes |
| 8 | Document | Change record, changelogs, READMEs | Contribution check passes |
| 9 | Review | Pull request or patch series | CI `gate` green, comments resolved |
| 10 | Merge | One squashed commit on `main` | — |
| 11 | Verify | CI on `main`; hardware check if relevant | Revert first if broken |

## 1–2. Identify and triage

Triage labels: `status:needs-triage`, `status:needs-info`, `status:accepted`,
`status:declined`. A declined issue gets a reason. **Do not start work on an
unaccepted issue**: that is how effort gets wasted.

A typo or broken link needs no issue. Say "trivial, no issue" in the change record.

## 3. Design (RFC)

Write an [RFC](../rfcs/README.md) first when the change:

- alters the boot protocol, a public header or another cross-module interface;
- adds or removes a component;
- changes the build system, licensing or this process;
- adds a third-party dependency.

## 4. Plan

A few lines on the issue: approach, components touched, how you will test it,
what could break, and how to undo it.

## 6. Build

One logical change per branch. Aim for under 400 changed lines, and split larger
work into steps that each build and boot.

## Definition of done

- [ ] Accepted issue linked (or marked trivial)
- [ ] Builds, and all tests pass
- [ ] New behavior is covered by a test, or the change record says why it cannot be
- [ ] Failure cases are handled, not only the success path
- [ ] Component and root changelogs updated
- [ ] Change record states limitations and what was not tested
- [ ] AI assistance disclosed
- [ ] The author can explain every line

## Roles

- **Contributor:** owns the change until it is merged, and fixes what it breaks.
- **Reviewer:** checks it against [review.md](review.md).
- **Maintainer:** accepts issues, merges and releases. See
  [MAINTAINERS](../../MAINTAINERS.md).
