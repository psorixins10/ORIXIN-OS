# Releases

Versions follow [Semantic Versioning](https://semver.org/). Before 1.0, any
interface may change in a minor release. No release has been tagged yet.

1. Open a release issue listing what is included.
2. On a branch: set the version in `CMakeLists.txt`, and in each changelog rename
   `Unreleased` to the version and date.
3. Merge through the normal pull request.
4. Run `run_tests.py`, then boot on at least one physical machine and record it
   in the release issue.
5. Tag: `git tag -s v0.2.0 && git push origin v0.2.0`.
6. Publish the ISO from `tools/iso-builder` together with `LICENSE`, `NOTICE` and
   `boot/uefi-loader/licenses/`.
