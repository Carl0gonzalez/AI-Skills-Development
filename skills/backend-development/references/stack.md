# Discover the stack rather than guessing

| Evidence | Typical checks (use the project's actual commands) |
|---|---|
| Maven `pom.xml` / Gradle | Existing wrapper, declared Java version, targeted unit/integration tests; distinguish compile from running tests. |
| Node `package.json` + lockfile | Match npm/pnpm/Yarn/Bun to the committed lockfile; read scripts for typecheck, lint, test and dev. Don't switch package managers casually. |
| Python `pyproject.toml` / requirements / lock | Existing virtual environment/runner (uv, pip, Poetry, etc.) and test config; isolate dependencies. |
| Go `go.mod` | Declared Go version, package tests and build; existing configuration. |
| Docker/Compose | Inspect service ports, mounts, secrets, network and database targets before starting. Do not start production dependencies. |

For database migrations test clean apply, upgrade from prior schema, repeat/rollback strategy and data constraints using an isolated DB. For integration testing use local stub/fixture or explicitly authorized test endpoints. If the exact build/runtime is unavailable report it, do not substitute a passing syntax check for a functional test.
