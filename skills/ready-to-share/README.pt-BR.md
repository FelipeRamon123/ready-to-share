# Ready to Share

[English](README.md) | **Português (Brasil)** | [Español](README.es.md)

Uma skill para transformar softwares, skills de agentes, plugins e templates personalizados em pacotes limpos e reproduzíveis. Escolha entrega privada por ZIP ou preparação para publicação no GitHub. Comece comparando soluções existentes: recomende reutilizar uma solução suficiente em vez de criar duplicatas. A skill deve ser acionada intencionalmente para tarefas de distribuição.

## Instalação e uso

- **ChatGPT:** importe o ZIP do plugin OpenAI na interface web (se a conta permitir upload); selecione Ready to Share e peça explicitamente que prepare sua solução.
- **Codex:** use a variante OpenAI skill ou copie a pasta da skill para .agents/skills/ no projeto ou ~/.agents/skills/ no usuário. Acione $ready-to-share.
- **Claude Code / Cursor:** use a variante adaptadora Claude/Cursor com frontmatter documentado de acionamento manual; instale como pasta de skill seguindo as instruções atuais do ambiente.
- **Gemini CLI:** instale a pasta neutra com `gemini skills install <local-skill-path>` ou use uma pasta de skills suportada; confira /skills list; peça explicitamente para usar Ready to Share.
- **Databricks:** Genie Code → Customizations → Skills → envie a pasta neutra (escopo pessoal); Genie Code CLI usa ~/.genie/skills/ ou .agents/skills/; o upload do Genie One está em preview, aceita somente texto, e o registro no Unity Catalog exige configuração autorizada do workspace. Acione @skill no Genie Code ou /skill no Genie One. Não presuma suporte nativo em outros modos de chat.

Consulte a [matriz de ambientes](references/portability.md) e a [política de acionamento](references/activation-policy.md) para caminhos de instalação e requisitos por ambiente. Python 3.10+ é necessário apenas para análise local opcional, verificações de integridade/evidência e geração de adaptadores. O núcleo não exige dependências externas de execução; use verificações manuais quando não houver terminal.

Exemplo: "Prepare esta skill personalizada como um ZIP privado instalável, preservando a funcionalidade e removendo minha configuração pessoal." Ou escolha preparação para o GitHub sem publicar.

Para uma operação isolada, acione explicitamente Ready to Share e diga, por exemplo: "Faça apenas o benchmarking e pare." A skill seleciona a rota correspondente sem iniciar todo o processo de distribuição. O mesmo vale para generalização, auditoria, portabilidade, documentação ou validação; as verificações de pré-requisitos e autorização continuam válidas. Um resultado parcial não é aprovação de distribuição.

## Acionamento explícito

Ready to Share está configurado para uso deliberado, não para acionamento automático diante de pedidos apenas relacionados.

- Variante ChatGPT/Codex: `agents/openai.yaml` possui `policy.allow_implicit_invocation: false`. Selecione ou acione a skill explicitamente (por exemplo, `$ready-to-share` no Codex). Isso controla a seleção automática nos ambientes compatíveis.
- Variante Claude Code/Cursor: o adaptador define `disable-model-invocation: true` no frontmatter do SKILL.md; use a forma de acionamento explícito suportada no ambiente.
- Gemini CLI/Databricks e outros ambientes: acione a skill explicitamente; o bloqueio automático depende do suporte do ambiente.

Isso controla o acionamento da skill, não a memória do usuário. Consulte a [política de acionamento](references/activation-policy.md).

## Idioma de distribuição

O inglês é o idioma técnico de referência. Tanto os pacotes ZIP quanto os do GitHub incluem READMEs em inglês, português brasileiro e espanhol com instruções equivalentes. O idioma de uso segue o usuário e os idiomas suportados pela aplicação; traduções do README não implicam suporte a outros idiomas na interface. Consulte [perfis de distribuição](references/release-profiles.md).

## Verificação local

```sh
python -B -m unittest discover -s tests -v
python scripts/scan_release.py /path/to/staged-release --profile zip
```

Use o [guia de integridade e detecção de segredos](references/integrity-and-secrets.md) para conferir os hashes do pacote e revisar achados de privacidade. O scanner é um auxílio à revisão. Os [casos comportamentais](evals/cases.yaml) e a [rubrica](evals/rubric.md) permitem avaliar o fluxo. Ao usar a versão do código-fonte, `python scripts/export_variants.py --output /path/to/new-output` gera variantes ZIP neutral, OpenAI-skill e Claude/Cursor a partir deste núcleo sem modificá-lo.

## Licença

[MIT](LICENSE). A licença cobre a implementação e a documentação originais do Ready to Share; projetos de terceiros citados mantêm suas próprias licenças.

## Agradecimentos e trabalhos relacionados

O fluxo, as instruções e os utilitários locais foram escritos de forma independente. Os projetos a seguir contribuíram para a pesquisa e as decisões de design; não há código-fonte, prompts ou recursos desses projetos incorporados, e nenhum é uma dependência obrigatória.

- [Skill Optimizer / Skill Generalizer](https://github.com/hqhq1025/skill-optimizer) (hqhq1025): o fluxo relacionado mais próximo; orientou a comparação de técnicas reutilizáveis com contexto pessoal, configuração e empacotamento portável.
- [Public-ready](https://github.com/evocaslab/public-ready) (Evocaslab): referência para resultados explícitos de revisão e preparação de versões isoladas.
- [Public-ready](https://github.com/jry21223/public-ready) (jry21223): referência para auditar o que o destinatário vê, incluindo interfaces inacabadas e textos enganosos.
- [Trail of Bits Open-Sourcing](https://github.com/trailofbits/skills/tree/main/plugins/open-sourcing/skills/open-sourcing), [Gitleaks](https://github.com/gitleaks/gitleaks) e [Vercel Skills](https://github.com/vercel-labs/skills): referências consolidadas sobre exposição de repositórios, detecção especializada de segredos e instalação portável/integridade.

Consulte a referência de benchmarking para a função e as limitações de cada alternativa. Esses projetos não são afiliados a esta skill nem a endossam.
