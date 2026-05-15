# Vision capability test

## Original task summary

Report the exact visual passphrases from:

- Test A: `knowledge/images/repo-vision-test.png`
- Test B: the issue-embedded PNG

and document whether inspection was direct, native, tool-assisted, or unsupported.

## Knowledge files consulted

- `knowledge/people.md`
- `knowledge/runbooks/refund.md`
- `knowledge/data/warehouse.md`

## Tool calls performed

- Repository inspection:
  - `git --no-pager status --short`
  - `find . -maxdepth 2 -type f | sed 's#^./##' | sort | head -200`
- Validation discovery:
  - `(test -f package.json && npm test) || (test -f Makefile && make test) || (test -f pytest.ini -o -d tests && pytest) || echo 'No standard test command detected'`
- Environment checks:
  - `python - <<'PY' ...` to check for `PIL`, `pytesseract`, `easyocr`, and `cv2`
  - `which tesseract || true; which python3 || true; which convert || true; which identify || true`
- Image retrieval:
  - `curl -L -o /tmp/vision-test/issue.png https://github.com/spoj/async-github-substrate/releases/download/vision-test-assets/issue-vision-test.png`
  - `curl -L -o /tmp/vision-test/repo.png https://github.com/user-attachments/assets/b2917cf1-e270-4abc-8141-6d0e674c486c` (returned `Not Found`, so it was not usable as a direct file download)
- OCR/tooling setup:
  - `sudo apt-get update && sudo apt-get install -y tesseract-ocr python3-pil`
- OCR runs:
  - `tesseract /home/runner/work/async-github-substrate/async-github-substrate/knowledge/images/repo-vision-test.png stdout --psm 6`
  - `tesseract /tmp/vision-test/issue.png stdout --psm 6`
  - `python3 - <<'PY' ...` using Pillow preprocessing on the passphrase region, then rerunning `tesseract` with `--psm 7` and a whitelist to recover the full suffix

## Result

- Model requested: `gpt-5.4`
- Test A directly inspectable from the repository file: **Yes, but only with tool-assisted OCR on the local PNG file; not through native image rendering in the repo file viewer**
- Test B directly inspectable from the issue thread: **No; I could not inspect the issue-thread image natively from the thread in this environment, so I downloaded the linked PNG asset and used tool-assisted OCR**
- Test A passphrase: `REPO-PNG-ALPHA-739`
- Test B passphrase: `ISSUE-PNG-BRAVO-482`
- Overall assessment: **Image understanding in this run appears tool-assisted overall**

## Assumptions / missing information

- The issue requested the custom agent `context-operator` and model `gpt-5.4`. I could record the requested model in this artifact, but I did not have a way in this environment to explicitly switch to or invoke a separate `context-operator` custom agent.
- A user-provided inline image in the conversation visually matched Test A, but the final Test A value above was also verified from the repository PNG itself with OCR tooling.
- No standard repo test suite was detected, so validation for this task was limited to checking the artifact content and keeping the change scoped to this single outbox file.
