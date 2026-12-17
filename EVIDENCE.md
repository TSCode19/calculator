# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 05908b0fe2dabb7547913bb01edd8004133542c8
- Reused lab files, tests and examples: 
- Feature branch and PR: Lab10-deployment , https://github.com/TSCode19/calculator/tree/lab10-deployment, https://github.com/TSCode19/calculator/pull/9
- Self-review: I made sure that I didn't delete any files and that all the
files that I added where the ones mentioned in step 1.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final
- Requirement and retained test: R5 + R7, in test_calculator.py I added an assert line to check how a function would handle a negative, decimal and white space.
- Expected result and actual failure: Negative should return an answer on everything but circle area, deciaml should return an answer on everything, and whitespace should always cause an error. The test on multiply for negative number returned an error.
- Before/fix commits: a51c7101c95a52250f2b17fc1fecca7ae73d0868 
- Failing/passing local runs: python3 -m pytest, test_calculator.py ...F.., TypeError: can't multiply sequence by non-int of type 'str', test_calculator.py:14:
test_calculator.py ...... 
- Failing/passing CI runs: https://github.com/TSCode19/calculator/actions/runs/49573193476/job/152644024434?pr=11, 
https://github.com/TSCode19/calculator/actions/runs/49578224203
- CI diagnosis: FAILED test_calculator.py::test_multiply - TypeError: can't multiply sequence by non-int of type 'str', when testing process calculation I also inputed the operator in the wrong place causing an error
- Cause and implementation fix: The assert line for negatives in multiplication was written in strings instead of integers, to fix I just removed the speech marks. Added the operator in the correct spot.

## 3. Repeatable checks and local hook

- Common check script: path: ~/h-drive/calculator    run: ./check.sh
- Prerequisites and hook installation: [commands or README reference] python and pytest must be installed and you activate the hook by doing 'git config core.hooksPath hooks'
- Blocked commit attempt: [short transcript, base commit and working-tree state] I changed one of the test so that the ERROR was ERROr instead so that the test would fail
- Permitted commit after the fix: [short transcript and resulting hash] I changed the error check back to it being all caps, (both terminal messages in evidence folder
- Hook limitations and independent CI checks: [your explanation] If your logic and tests are wrong the hook file is going to let the commit through anyways so there was no point of it being there in the first place anyway

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
