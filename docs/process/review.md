# Review

A reviewer checks, in this order:

1. Is there an accepted issue, and does the change stay within it?
2. Can the author explain it? Ask about any line that is unclear.
3. What happens on failure: bad input, timeouts, out of memory, missing hardware?
4. Are interrupt safety, memory ownership and integer overflow considered?
5. Do the tests fail without the change?
6. Is the change record honest about gaps?
7. Are licenses, headers and changelogs in order?

Comments say whether they block the merge. Prefix optional ones with `nit:`.

GitHub does not let authors approve their own pull request. While there is one
maintainer, they review their own diff at least a day after writing it, and set
required approvals to 0. With a second maintainer, require 1 approval.
