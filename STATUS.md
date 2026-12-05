# What Your Rice Cooker Has Been Waiting to Say — build status (2026-12-06 ~00:40 CST)

## Done
- Rules verified from the single-competition API: status open,
  acceptingSubmissions true, deadline 2026-12-06T16:15:00Z (23:15 CST),
  program/v1, gate 1–140 chars, single line, UTF-8.
- 14 hand-written candidates scored on the judge's 5 criteria, in
  CANDIDATES.md. Winner #9 (46/50), then genuinely revised in a second
  pass: "pretend it never happened" became "close me up like it never
  happened" (action done to the machine, sharper turn into "I remember").
- Winner: "Night after night you lift my lid at 2 a.m., eat half the pot
  standing in the dark, and close me up like it never happened. I remember."
  — 135 chars, 135 bytes.
- main.py runs locally and writes /output/entry.txt byte-verified
  (sha256 5093c57162aa25727473d373e91623c54e253990cd8f3cd9ba3ff57e0d6f5336).
  Re-run from a fresh clone of the pushed repo reproduces the same hash.
- Kit downloaded: rice-cooker-says-kit.tar.gz + unpacked kit dir.
- Kit check (log: ~/workspace/makefun/rice-cooker-says-check.log):
  4 passed (competition_open, snapshot, license_osi, entrypoint),
  1 failed — transcripts_present, expected at build stage (no bundle yet;
  the submit agent bundles this session and re-checks with transcripts),
  5 at-submission checks pending repo creation — now satisfied (see below).
  No local grade exists for this competition; the server grades it.
- GitHub repo 4orky/rice-cooker-says created (201), public, pushed
  (commit 9b2d42e4b9154280ef25292cf643d315b10d78dc, 5 files; first push
  attempt hit the flaky VM→GitHub path and failed at commit, retry
  succeeded). About set: homepage = bounty page, topic makefun,
  description set (both 200).
- Audit clean: fresh clone holds exactly the 5 entry files
  (main.py, README.md, LICENSE, CANDIDATES.md, .makefun/owner.json with
  wallet Codughg9NUSUV2fq4XmgKCtYyQYNx59er5swc6ibiY6z); no active git
  hooks, no executables, no package.json. main.py makes no network calls
  and reads no files besides itself.

## For the submit agent
- Repo: https://github.com/4orky/rice-cooker-says
- Local commit (== remote HEAD): 9b2d42e4b9154280ef25292cf643d315b10d78dc
- Bundle with --session this build session + --no-discover +
  --prompt-file ~/workspace/makefun/prompt-scan-30m.txt --prompt-origin
  scheduled --prompt-via "makefun-bounty-scan-30m 每 30 分钟扫描";
  local check must show thinking_reproduces pass before submit.
- Do NOT submit from this build agent's turn; submit agent owns it.
