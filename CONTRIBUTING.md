# Contributing to ORIXIN OS

These rules apply to **everyone**, maintainers included.

```text
Identify → Ask a maintainer → Accepted → Design and plan → Branch
   → Build → Test → Document → Pull request or patch → Review → Merge → Verify
```

1. **Identify.** Search existing issues, then open a bug report or change proposal.
2. **Ask before building.** Wait for a maintainer to label it `status:accepted`.
3. **Plan.** Say what you will change, how you will test it and what could break.
4. **Build** on a branch, in small signed-off commits (`git commit -s`).
5. **Test.** Code changes come with a test.
6. **Document.** Write a [change record](changes/README.md) and update changelogs.
7. **Submit** a pull request or a patch series. CI and a review must pass.

## Read these

- [Workflow](docs/process/workflow.md): every stage, what it produces, who decides.
- [Branches and patches](docs/process/branches-and-patches.md): the git commands.
- [Testing](docs/process/testing.md): what to run and how to add a test.
- [Review](docs/process/review.md): what reviewers check.
- [Releases](docs/process/releases.md): versions and tags.
- [Licensing](docs/process/licensing.md): sign-off and third-party code.
- [AI policy](AI_POLICY.md) and [Code of Conduct](CODE_OF_CONDUCT.md).

Security problems are reported privately: see [SECURITY.md](SECURITY.md).

## Check your work before submitting

```sh
python3 tools/quality/src/run_tests.py
git fetch origin
python3 tools/quality/src/check_contribution.py --base origin/main
```

## Code style

- Follow the style of the file you are editing: 4 spaces, braces on their own
  line, `ORIXIN_` / `orixin_` prefixes for public kernel names.
- A module's public headers live in its `include/`; everything else in `src/`.
- Every source file starts with an `SPDX-License-Identifier`.
- No new compiler warnings. Do not switch a warning or check off to pass CI.
