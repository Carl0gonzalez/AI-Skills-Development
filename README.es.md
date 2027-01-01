# Skills de IA para desarrollo de software

![AI Skills for Development: siete skills agnósticas para arquitectura, desarrollo, diseño de interfaces, calidad y seguridad](docs/assets/ai-skills-development-banner.svg)

[Español](README.es.md) | [English](README.md)

Pack de siete skills agnósticas del stack: arquitectura, backend, frontend, sistemas de diseño, calidad y seguridad. El framework real y las instrucciones del proyecto prevalecen. Las particularidades de iDempiere permanecen en [AI-Skills-Idempiere](https://github.com/Carl0gonzalez/AI-Skills-Idempiere).

| Skill | Uso |
|---|---|
| [software-architecture](skills/software-architecture/SKILL.md) | Diseño de componentes, contratos y datos |
| [backend-development](skills/backend-development/SKILL.md) | APIs, servicios, trabajos, integraciones, persistencia |
| [frontend-development](skills/frontend-development/SKILL.md) | Interfaz, accesibilidad, responsividad y retroalimentación de interacciones |
| [ui-design-system](skills/ui-design-system/SKILL.md) | Identidad visual, tokens, patrones adaptables y reglas compartidas de diseño |
| [software-quality-gate](skills/software-quality-gate/SKILL.md) | Regresión, pruebas unitarias, integración y E2E |
| [software-security-review](skills/software-security-review/SKILL.md) | Revisión defensiva, permisos, secretos y controles locales |
| [web-release-gate](skills/web-release-gate/SKILL.md) | Revisión final sólo antes de publicar una web; evidencia, bloqueos y veredicto |

## Instalación local

En la raíz del checkout, con Python 3.11+:

```bash
python3 install.py
python3 install.py --apply
```

Para actualizar, haz pull de este repositorio y vuelve a ejecutar la vista previa y la aplicación; se conservan los enlaces existentes que coinciden. Abre un chat nuevo de Codex. Puedes invocar `$software-architecture` o la skill pertinente. La instalación no modifica configuración global ni sobrescribe personalizaciones; puedes desinstalar los enlaces que creó con `python3 install.py --uninstall --apply`. Fusiona la [plantilla AGENTS.md](AGENTS.template.md) sólo si lo necesitas.

## Complementos del marketplace

| Plugin | Uso |
|---|---|
| Build Web Apps | Frontend, componentes, pruebas en navegador y bases de datos/pagos cuando corresponda |
| Superpowers | Diseño previo, planificación, TDD, depuración y revisión |
| Build Web Data Visualization | Dashboards, mapas y gráficos interactivos (opcional según el proyecto) |
| Expo + Test Android Apps | Desarrollo móvil y pruebas en emulador (opcionales; requieren el entorno adecuado) |

Desde el equipo local, instala sólo los que necesites:

```bash
codex plugin add build-web-apps@openai-curated
codex plugin add superpowers@openai-curated
# Opcional para aplicaciones con mapas, gráficos o dashboards:
codex plugin add build-web-data-visualization@openai-curated
codex plugin list
```

Consulta [enlaces y alcance de los plugins](README.md#marketplace-complements). El instalador de las skills no activa estos plugins automáticamente.

## Elegir el flujo

| Tarea | Skills sugeridas |
|---|---|
| API o servicio | `backend-development` y `software-quality-gate`; arquitectura/seguridad para cambios críticos |
| UI web | `frontend-development` y verificación; Build Web Apps o QA en navegador si están disponibles |
| Diseño visual nuevo o cambios transversales | `ui-design-system`, implementación y calidad; conservar las reglas existentes |
| Móvil, herramientas o automatización | Skills pertinentes, pruebas; Expo/Android si corresponde |
| Código o datos sensibles | `software-security-review` y regresión local; sin CI ni publicación automática |
| Publicación de una web | `web-release-gate` únicamente en la revisión final |
| Plataforma iDempiere | [AI-Skills-Idempiere](https://github.com/Carl0gonzalez/AI-Skills-Idempiere) y la versión real; skills generales sólo para responsabilidades distintas |


Reutiliza el flujo general y agentes existentes si están disponibles; no ejecutes el harness completo para cambios pequeños ni dupliques planificación. El [control de seguridad](skills/software-security-review/references/local-tools.md) usa herramientas locales y no modifica Jenkins, no configura monitorización remota ni publica hallazgos.

**Diseño de interfaces:** usa `$ui-design-system` al establecer o modificar significativamente las reglas visuales compartidas, no para cambios rutinarios de UI. Reutiliza la documentación del proyecto o adapta la [plantilla DESIGN.md](skills/ui-design-system/references/DESIGN.template.md) y selecciona las [referencias oficiales](skills/ui-design-system/references/design-systems.md) que correspondan. La [guía de interacciones](skills/frontend-development/references/interaction-patterns.md) cubre animación accesible y adaptable, sin catálogo de bibliotecas recomendadas. Reutiliza los recursos del proyecto; evalúa alternativas externas solo ante una necesidad concreta, comprobando seguridad de la cadena de suministro y licencia antes de adoptarlas. Valida el renderizado real, accesibilidad y rendimiento. No se incluye código ni recursos gráficos de terceros. Hay un [índice informativo de consulta](docs/UI-TOOL-REFERENCES.es.md) separado para investigación humana; no es una lista de recomendaciones ni de instalación.

**Publicación web:** utiliza `$web-release-gate` sólo si se planea publicar una web o se solicita su revisión final. Los [26 controles](skills/web-release-gate/references/checklist.md) incluyen privacidad, SEO público, accesibilidad, responsividad, rendimiento, seguridad, recorridos críticos y recuperación. Distingue páginas públicas, privadas y mixtas; registra PASS, FAIL, PENDING o N/A con evidencia y usa el [formato de informe](skills/web-release-gate/references/report.md). Bloqueos impiden GO; ni la revisión ni el resultado autorizan un despliegue automático.

Valida con `python3 -m unittest discover -s tests -v`. Las pruebas del instalador cubren vista previa, actualización de cinco o seis a siete skills, repetición, conflictos y desinstalación; los escaneos usan directorios temporales y datos sintéticos. Gitleaks y Semgrep deben estar instalados para ejecutar sus pruebas; omitirlas no equivale a aprobarlas. Resultados de escaneo son candidatos, no una certificación de seguridad.

## Licencia

Este proyecto se distribuye bajo la [licencia MIT](LICENSE). Las atribuciones originales y los avisos de terceros se conservan en [NOTICE.md](NOTICE.md). Las herramientas externas y los plugins del marketplace mantienen sus propias licencias.
