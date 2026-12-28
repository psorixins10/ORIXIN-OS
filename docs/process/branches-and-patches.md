# Branches and patches

`main` always builds and boots. Nobody commits to it directly. Branches are
short-lived and deleted after merging.

## Names

| Kind | Branch | Commit subject |
| --- | --- | --- |
| Feature | `feat/<issue>-short-name` | `feat(component): ...` |
| Bug fix | `fix/<issue>-short-name` | `fix(component): ...` |
| Restructure without behavior change | `refactor/<issue>-short-name` | `refactor(component): ...` |
| Documentation | `docs/<issue>-short-name` | `docs(component): ...` |
| Tests, tooling, housekeeping | `test/...`, `chore/...` | `test(...)`, `chore(...)` |

## Branch workflow (pull request)

```sh
git switch main && git pull
git switch -c fix/42-serial-timeout

# edit, build, test
git add -p
git commit -s -m "fix(serial): bound the transmit wait"

git fetch origin && git rebase origin/main
python3 tools/quality/src/run_tests.py
python3 tools/quality/src/check_contribution.py --base origin/main
git push -u origin fix/42-serial-timeout
```

Open a pull request. Push review fixes to the same branch. A maintainer uses
**Squash and merge**, keeping the `Signed-off-by` line, then the branch is deleted.
Without write access, push to your own fork instead.

## Patch workflow (no GitHub account or fork)

Contributor:

```sh
git switch -c fix/42-serial-timeout origin/main
git commit -s                      # sign-off travels with the patch
git format-patch origin/main -o outgoing/ --cover-letter
```

Attach the files to the issue, or send them to a maintainer (see
[MAINTAINERS](../../MAINTAINERS.md)). A new revision uses `-v2`, `-v3`, and says
what changed.

Maintainer:

```sh
git switch -c patch/42-serial-timeout origin/main
git am path/to/outgoing/*.patch    # git am --abort if it does not apply
git push -u origin patch/42-serial-timeout
```

Then open a pull request, so a patch passes the same CI and review as any other
change. A patch is never applied straight to `main`.

## Undoing a bad merge

```sh
git switch -c fix/revert-42 origin/main
git revert -s <commit>
```

Send the revert through a pull request. Debug afterwards, on another branch.
