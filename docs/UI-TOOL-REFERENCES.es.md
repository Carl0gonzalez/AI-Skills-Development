# Herramientas de interfaz: índice informativo de consulta

[Español](UI-TOOL-REFERENCES.es.md) | [English](UI-TOOL-REFERENCES.md)

**Última revisión inicial: 2027-01-01.** Este índice sirve para investigación humana. No es una lista aprobada, catálogo de dependencias, instrucción de una skill, guía de instalación ni certificación de seguridad. Este pack no requiere ni instala ninguna herramienta de la lista. Consulta el documento solo cuando las capacidades y componentes existentes no satisfagan una necesidad concreta.

Las entradas enlazan a fuentes primarias. La actividad del repositorio, la licencia y el alcance de la revisión son observaciones de la fecha indicada y pueden cambiar. No se ejecutaron pruebas de integración ni de producción. Se omitieron herramientas con dudas materiales de seguridad o procedencia. Una revisión limitada no implica aprobación previa; tampoco debe inferirse que las herramientas omitidas sean seguras.

## Candidatas para investigación inicial

Estas tres cuentan con repositorio de origen comprobado y revisión inicial de manifiestos e integridad de paquetes distribuidos. Las versiones inspeccionadas no presentaron avisos conocidos en las consultas iniciales a OSV. Eso no demuestra seguridad ni compatibilidad con un proyecto concreto.

| Herramienta y fuente oficial | Uso solo si se necesita | Licencia / versión examinada | Actividad del origen al revisar |
|---|---|---|---|
| [Motion](https://motion.dev/) · [código](https://github.com/motiondivision/motion) | Transiciones y gestos avanzados que superen las opciones nativas | MIT / 15.1.0 | [2026-12-31](https://github.com/motiondivision/motion/commit/50300ac431f071ce3cc063a16f4712bcbac0e99f) |
| [dnd kit](https://dndkit.com/) · [código](https://github.com/clauderic/dnd-kit) | Arrastre con alternativas accesibles | MIT / React 0.5.4 y core 6.3.1 (generaciones de API distintas) | [2026-12-18](https://github.com/clauderic/dnd-kit/commit/5fb553acf8c1b76812db82f595290903ebd56508) |
| [Bézier Easing](https://github.com/gre/bezier-easing) | Curvas programáticas solo si no bastan CSS o mecanismos nativos | MIT / 3.2.0 | [2026-12-19](https://github.com/gre/bezier-easing/commit/687cbdfebba7edb2428c4760e035a6944a03f4d9) |

## Fuentes adicionales (pendientes de revisión específica)

En estas colecciones se inspeccionaron únicamente muestras públicas, manifiestos asociados o licencias. No está aprobada la colección completa, ni sus vías de instalación, registros o servicios MCP.

| Herramienta y fuente oficial | Posible uso acotado | Licencia / precaución | Actividad del origen al revisar |
|---|---|---|---|
| [Magic UI](https://magicui.design/) · [código](https://github.com/magicuidesign/magicui) | Componentes visuales o indicadores individuales | Repositorio MIT; revisar el componente y todas sus dependencias | [2027-01-01](https://github.com/magicuidesign/magicui/commit/d9bc8c7603c04a8e7a19fdb2573cd33185eec7e8) |
| [Cult UI](https://www.cult-ui.com/) · [código](https://github.com/nolly-studio/cult-ui) | Patrones individuales de interfaz | Repositorio MIT; resolver las referencias del registro anidadas | [2026-10-29](https://github.com/nolly-studio/cult-ui/commit/d71b1428b811c2779d46ea41b7ef8c9f9c9991c2) |
| [React Bits](https://reactbits.dev/) · [código](https://github.com/DavidHDev/react-bits) | Un efecto de presentación específico | [MIT + Commons Clause](https://github.com/DavidHDev/react-bits/blob/4c1952cc331503abf366deb89df63eaca81f74d3/LICENSE.md); restricciones de redistribución | [2027-01-01](https://github.com/DavidHDev/react-bits/commit/4c1952cc331503abf366deb89df63eaca81f74d3) |
| [Aceternity UI](https://ui.aceternity.com/) | Un componente de presentación elegido | Recursos gratuitos y comerciales con términos distintos; no se confirmó un repositorio público completo | Sitio oficial y [documentación del registro](https://ui.aceternity.com/docs/cli); actividad del repositorio sin verificar |
| [Animate UI](https://animate-ui.com/) · [código](https://github.com/imskyleen/animate-ui) | Una interacción compatible específica | [MIT + Commons Clause](https://github.com/imskyleen/animate-ui/blob/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb/LICENSE.md); revisar componente e instalador | [2026-12-21](https://github.com/imskyleen/animate-ui/commit/43ac1f4d356eb0c2fd162a45d0b4e735a948a5fb) |
| [affectUI](https://www.affectui.com/) · [código](https://github.com/flohoeller/affectui) | Representación visual del estado real de una tarea o agente | Repositorio MIT; solo componente de código, sin conectar MCP externo | [2026-12-31](https://github.com/flohoeller/affectui/commit/5f44064aa6432b45fbe486bc8f8229504fbeec54) |
| [Libraries.dev](https://libraries.dev/) · [código](https://github.com/Jakubantalik/Libraries.dev) | Un efecto exclusivamente visual | MIT para los paquetes de código revisados; modelos y recursos comerciales tienen términos distintos y quedan fuera del índice | [2026-12-24](https://github.com/Jakubantalik/Libraries.dev/commit/3ea7a872c6d1e4ce0176c52925307891dde8d855) |

## Antes de adoptar un recurso externo

Aplica las [reglas de interacciones](../skills/frontend-development/references/interaction-patterns.md). Registra la necesidad no resuelta, stack real, origen y versión elegida, licencia, integridad/procedencia, árbol real de dependencias y avisos de vulnerabilidades, revisión de código/instalador y accesos a datos, pruebas de rendimiento/accesibilidad y autorización. Reevalúa al cambiar de versión; no instales desde una URL, uses un registro remoto, actives una skill externa ni conectes un MCP solamente porque aparece una entrada aquí. En esta documentación no se distribuye código ni recursos de terceros.
