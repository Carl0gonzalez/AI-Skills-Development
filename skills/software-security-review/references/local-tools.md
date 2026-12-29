# Local tools

The scanner uses Gitleaks and Semgrep if installed on PATH (also checks `~/.local/bin`). It reads the local checkout and optionally local Git refs. It uses default Gitleaks rules, locally authored Semgrep rules with telemetry and version checks disabled, and private temporary reports that are deleted. It prints rule, path and line only, not source snippets or secret values.

From the repository root:
```bash
python3 skills/software-security-review/scripts/local_review.py /path/to/checkout
python3 skills/software-security-review/scripts/local_review.py /path/to/checkout --history
```

The worktree scan is not diff-only. History is limited to refs available locally, including remote-tracking refs that have already been fetched. It does not contact GitHub. Exit 0 = no candidate findings in scanned scope; 1 = review required; 2 = incomplete/tool error. Files may be omitted by ignore rules, size and timeout limits. Review dependencies, authorization, business rules and other languages manually; these focused Java, Python, JS/TS patterns are not a comprehensive ruleset.

Verified tools: [Gitleaks](https://github.com/gitleaks/gitleaks) 8.30.1, [Semgrep](https://semgrep.dev/docs/cli-reference) 1.190.0. Install from official releases or an isolated Python environment; review license, version and source, verify publisher checksums, and never trust a target's custom scanner config without inspection. The pack installer does not download these tools.

Deep review: Codex Security desktop supports local scans through **This computer → New scan**, with checkout and mode confirmed in the UI. No cloud repository/monitoring is enabled by this pack. [CodeQL](https://docs.github.com/en/code-security/concepts/code-scanning/codeql/codeql-cli) can analyze eligible public or appropriately licensed private repositories using the correct language extractor and build. A Java-only installation does not analyze all languages. Keep the analysis database and SARIF private. No reports are uploaded.

When reviewing a change, compare relevant findings against a clean baseline rather than assuming every existing warning is new. Fix or document confirmed high-risk issues before publishing. Do not silently add ignore rules.
