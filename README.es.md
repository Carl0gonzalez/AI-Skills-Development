# Skills de IA para desarrollo de software

[Español](README.es.md) | [English](README.md)

Pack agnóstico del stack: arquitectura, backend, frontend, calidad y seguridad. El framework real y las instrucciones del proyecto prevalecen. Las particularidades de iDempiere permanecen en [AI-Skills-Idempiere](https://github.com/Carl0gonzalez/AI-Skills-Idempiere).

| Skill | Uso |
|---|---|
| [software-architecture](skills/software-architecture/SKILL.md) | Diseño de componentes, contratos y datos |
| [backend-development](skills/backend-development/SKILL.md) | APIs, servicios, trabajos, integraciones, persistencia |
| [frontend-development](skills/frontend-development/SKILL.md) | Interfaz, accesibilidad y responsividad |
| [software-quality-gate](skills/software-quality-gate/SKILL.md) | Regresión, pruebas unitarias, integración y E2E |
| [software-security-review](skills/software-security-review/SKILL.md) | Revisión defensiva, permisos, secretos y controles locales |
| [web-release-gate](skills/web-release-gate/SKILL.md) | Revisión final sólo antes de publicar una web; evidencia, bloqueos y veredicto |

## Instalación local

En la raíz del checkout, con Python 3.11+:

```bash
python3 install.py
python3 install.py --apply
```

Abre un chat nuevo de Codex. Puedes invocar `$software-architecture` o la skill pertinente. La instalación no modifica configuración global ni sobrescribe personalizaciones; puedes desinstalar los enlaces que creó con `python3 install.py --uninstall --apply`. Fusiona la [plantilla AGENTS.md](AGENTS.template.md) sólo si lo necesitas.

Recomendados en el marketplace: Build Web Apps (desarrollo frontend) y Superpowers (metodología de diseño, TDD y revisión). Visualización web, Expo y Test Android Apps se activan cuando el proyecto lo requiere. Ver [comandos y alcance de los plugins](README.md#marketplace-complements).

Reutiliza el flujo general y agentes existentes si están disponibles; no ejecutes el harness completo para cambios pequeños ni dupliques planificación. El [control de seguridad](skills/software-security-review/references/local-tools.md) usa herramientas locales y no modifica Jenkins, no configura monitorización remota ni publica hallazgos.

**Publicación web:** utiliza `$web-release-gate` sólo si se planea publicar una web o se solicita su revisión final. No se activa durante el desarrollo ni autoriza el despliegue.

Valida con `python3 -m unittest discover -s tests -v`. Las pruebas usan directorios temporales y datos sintéticos. Resultados de escaneo son candidatos, no una certificación de seguridad.
