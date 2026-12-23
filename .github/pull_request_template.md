## 🔗 Linked issue
<!-- Primero el contexto. "Closes #12" cierra el Issue al fusionar en main.
     Si el PR no lo termina, usad "Refs #12". Sin Issue: "N/A" y el motivo. -->
Closes #

## 📝 Summary
<!-- Qué problema resuelve y por qué, en 2-3 frases y en inglés:
     es el idioma de trabajo de los equipos internacionales. -->

## 🔄 Type of change
<!-- Debe coincidir con el prefijo Conventional Commits del título. -->
- [ ] `fix` — bug fix
- [ ] `feat` — new feature
- [ ] `refactor` — internal change, same behaviour
- [ ] `perf` — performance improvement
- [ ] `test` — tests added or changed
- [ ] `docs` — documentation only
- [ ] `build` / `ci` — dependencies, pipeline or configuration
- [ ] ⚠️ `BREAKING CHANGE` — breaks compatibility (explain the migration)

## 📋 What changed
<!-- Los cambios técnicos importantes, uno por línea. -->
-

## 🚦 Quality gates (PLAN-ACS §7)
<!-- Marcad lo que se cumple. Si un gate falla y pedís una excepción, enlazad el Issue de break-glass. -->
- [ ] G0 · `pre-commit run --all-files` passes locally.
- [ ] G1 · Build, Ruff, import-linter, tests, Semgrep and Trivy are green.
- [ ] G2 · SonarQube Cloud quality gate «Sonar way» passed on new code.
- [ ] G3 · Review requested from the assigned code owner.

## 🏛️ Architecture impact
- [ ] No architecture contract changed, or the ADR that justifies it is linked: ADR-

## 🛡️ Security & supply-chain impact
<!-- Obligatorio. Si una casilla no aplica, marcadla y escribid "N/A". -->
- [ ] No new dependencies, or each one is justified below (name, exact version, licence, why).
- [ ] All required checks are green (SAST, SCA, secrets) and no new code-scanning alerts.
- [ ] No secrets, tokens or personal data in the code, the commits or the logs.
- [ ] If dependencies changed, the SBOM will be regenerated in the next release.

**Findings addressed** <!-- Una fila por hallazgo. Borrad la tabla si no corrige ninguno. -->

| ID | Detected by | Rule / CVE | File:line | Category (SAST/SCA/Secret) | Severity | Resolution |
|----|-------------|------------|-----------|----------------------------|----------|------------|
|    |             |            |           |                            |          |            |

**Accepted risks** <!-- Enlace al VEX de lo que NO se corrige y quién asume el riesgo. -->

**Credentials to rotate** <!-- Toda credencial que estuvo en el historial está comprometida. -->

## 🏗️ Design decisions
<!-- Lo que el revisor no puede deducir leyendo el diff. -->
- **Approach and why:**
- **Alternatives discarded:**

## 👀 How to review
<!-- Orden de lectura recomendado y en qué debe fijarse el revisor. -->
1.

## 🧪 Testing & evidence
- [ ] Characterization tests still pass (behaviour preserved), or the change in behaviour is intended and explained above.
- [ ] Tested locally: the service starts and the affected endpoints behave as expected.
- [ ] `pre-commit run --all-files` passes.
- [ ] Evidence attached (terminal output, screenshots or reports in `docs/evidencias/`).

## ⚠️ Risks & rollback
<!-- Qué puede salir mal y cómo se deshace. -->

## ✅ Author checklist
- [ ] I self-reviewed the diff on GitHub before requesting review.
- [ ] Small PR (ideally < 400 changed lines) about a single topic.
- [ ] The PR title follows Conventional Commits.
- [ ] Comments explain *why*, not *what*.
- [ ] If an AI assistant was used, I reviewed and understand every line I submit.
