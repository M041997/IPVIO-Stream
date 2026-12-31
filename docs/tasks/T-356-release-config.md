# T-356 Check release configuration before publishing

The fork failed release job 157606382694 after the test job succeeded.
Run the read-only helper in .claude/scripts/check-release-config.py as described in docs/RELEASE.md.
It checks the five required repository secret names. It cannot validate values, inherited grants
or certificate compatibility. No workflow, signing or publishing behavior changes.

Local checks covered all names present, each missing name, invalid repository input and CLI failure.
The actual signing configuration and a signed upgrade remain unverified.
