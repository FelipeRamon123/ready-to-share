# Ready to Share

[English](README.md) | [Português (Brasil)](README.pt-BR.md) | **Español**

Una skill para convertir software, skills de agentes, plugins y plantillas personalizados en paquetes limpios y reproducibles. Elija una entrega privada mediante ZIP o la preparación para una publicación en GitHub. Comience comparando soluciones existentes: recomiende reutilizar una solución suficiente en lugar de crear duplicados. La skill se invoca intencionalmente para tareas de distribución.

## Instalación y uso

- **ChatGPT:** importe el ZIP del plugin OpenAI en la interfaz web (si la cuenta admite la carga); seleccione Ready to Share y pida explícitamente que prepare su solución.
- **Codex:** utilice la variante OpenAI skill o copie la carpeta de la skill a .agents/skills/ del proyecto o ~/.agents/skills/ del usuario. Invoque $ready-to-share.
- **Claude Code / Cursor:** utilice la variante adaptadora Claude/Cursor con frontmatter documentado de invocación manual; instálela como carpeta de skill según las instrucciones actuales del entorno.
- **Gemini CLI:** instale la carpeta neutra mediante `gemini skills install <local-skill-path>` o utilice una carpeta de skills compatible; compruebe /skills list; solicite explícitamente el uso de Ready to Share.
- **Databricks:** Genie Code → Customizations → Skills → cargue la carpeta neutra (ámbito personal); Genie Code CLI utiliza ~/.genie/skills/ o .agents/skills/; la carga en Genie One está en preview y solo admite texto, y el registro en Unity Catalog requiere una configuración autorizada del workspace. Invoque @skill en Genie Code o /skill en Genie One. No presuponga compatibilidad nativa en otros modos de chat.

Consulte la [matriz de entornos](references/portability.md) y la [política de invocación](references/activation-policy.md) para las rutas de instalación y los requisitos del entorno. Python 3.10+ solo es necesario para el análisis local opcional, las comprobaciones de integridad/evidencias y la generación de adaptadores. El núcleo no requiere dependencias externas de ejecución; utilice comprobaciones manuales cuando no haya terminal.

Ejemplo: "Prepare esta skill personalizada como un ZIP privado instalable, conservando la funcionalidad y eliminando mi configuración personal." O elija la preparación para GitHub sin publicar.

Para una operación aislada, invoque explícitamente Ready to Share y diga, por ejemplo: "Realice solo el benchmarking y deténgase." La skill selecciona la ruta correspondiente sin iniciar todo el proceso de distribución. Lo mismo se aplica a la generalización, auditoría, portabilidad, documentación o validación; siguen vigentes las comprobaciones de requisitos previos y autorización. Un resultado parcial no es una aprobación de distribución.

## Invocación explícita

Ready to Share está configurado para el uso deliberado, no para la activación automática ante solicitudes solo relacionadas.

- Variante ChatGPT/Codex: `agents/openai.yaml` contiene `policy.allow_implicit_invocation: false`. Seleccione o invoque explícitamente la skill (por ejemplo, `$ready-to-share` en Codex). Esto controla la selección automática en los entornos compatibles.
- Variante Claude Code/Cursor: el adaptador establece `disable-model-invocation: true` en el frontmatter de SKILL.md; utilice la forma de invocación explícita compatible con el entorno.
- Gemini CLI/Databricks y otros entornos: invoque la skill explícitamente; el bloqueo automático depende de la compatibilidad del entorno.

Esto controla la invocación de la skill, no la memoria del usuario. Consulte la [política de invocación](references/activation-policy.md).

## Idioma de distribución

El inglés es el idioma técnico de referencia. Tanto los paquetes ZIP como los de GitHub incluyen READMEs en inglés, portugués de Brasil y español con instrucciones equivalentes. El idioma de uso sigue al usuario y los idiomas compatibles con la aplicación; las traducciones del README no implican otros idiomas de interfaz. Consulte los [perfiles de distribución](references/release-profiles.md).

## Verificación local

```sh
python -B -m unittest discover -s tests -v
python scripts/scan_release.py /path/to/staged-release --profile zip
```

Utilice la [guía de integridad y detección de secretos](references/integrity-and-secrets.md) para comprobar los hashes del paquete y revisar los hallazgos de privacidad. El escáner es una ayuda para la revisión. Los [casos de comportamiento](evals/cases.yaml) y la [rúbrica](evals/rubric.md) permiten evaluar el flujo. Al utilizar una versión del código fuente, `python scripts/export_variants.py --output /path/to/new-output` genera variantes ZIP neutral, OpenAI-skill y Claude/Cursor desde este núcleo sin modificarlo.

## Licencia

[MIT](LICENSE). La licencia cubre la implementación y documentación originales de Ready to Share; los proyectos de terceros citados conservan sus propias licencias.

## Agradecimientos y trabajos relacionados

El flujo, las instrucciones y las herramientas locales se han escrito de forma independiente. Los siguientes proyectos han contribuido a la investigación y a las decisiones de diseño; no se incluyen código fuente, prompts ni recursos de estos proyectos, y ninguno es una dependencia obligatoria.

- [Skill Optimizer / Skill Generalizer](https://github.com/hqhq1025/skill-optimizer) (hqhq1025): el flujo relacionado más cercano; orientó la comparación de técnicas reutilizables con el contexto personal, la configuración y el empaquetado portátil.
- [Public-ready](https://github.com/evocaslab/public-ready) (Evocaslab): referencia para resultados explícitos de revisión y preparación de versiones aisladas.
- [Public-ready](https://github.com/jry21223/public-ready) (jry21223): referencia para auditar lo que ve el destinatario, incluidas interfaces inacabadas y textos engañosos.
- [Trail of Bits Open-Sourcing](https://github.com/trailofbits/skills/tree/main/plugins/open-sourcing/skills/open-sourcing), [Gitleaks](https://github.com/gitleaks/gitleaks) y [Vercel Skills](https://github.com/vercel-labs/skills): referencias consolidadas para la exposición de repositorios, la detección especializada de secretos y la instalación portátil/integridad.

Consulte la referencia de benchmarking para conocer la función y las limitaciones de cada alternativa. Estos proyectos no están afiliados a esta skill ni la respaldan.
