# Factory review (HITL)

Este repositório tem um caller **só `workflow_dispatch`**. O loop 4R/3F
automático **não** está ligado: não há runner próprio com `codex login`.

Não usar o runner `factory-review-1` nem o App token do
`heliowap/intrador-platform` (PHI).

## Para ligar o loop

1. `heliowap/CI_pipeline` → Settings → Actions → Access: repositórios do user.
2. Runner **deste** repo (ou GitHub-hosted **depois** de `codex login` num
   runner que vocês controlam). Variável `CODEX_HOME`. Não copiar `auth.json`.
3. GitHub App **deste owner** (`FACTORY_APP_ID` / `FACTORY_APP_SLUG` /
   `FACTORY_APP_PRIVATE_KEY`). Não reutilizar o PEM do Intrador.
4. Descomentar `pull_request_target` no caller (YAML da **base**; nunca
   `pull_request`).
5. [Codex settings](https://chatgpt.com/codex/settings) → este repo →
   Code review off (`@codex` não desliga por YAML).

Playbook: `heliowap/CI_pipeline` README §6.
