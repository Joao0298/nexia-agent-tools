# Registro de candidatos

## Metodologia
Identifique origem e versão; registre evidências primárias de licença; avalie manutenção, dependências, permissões, rede, dados e isolamento. Não aprove com base apenas em material promocional.

## Candidatos

**Verificação das fontes primárias: 2026-12-28.** URLs apontam para os repositórios oficiais no GitHub; licenças e finalidades foram conferidas nos arquivos e descrições primários disponíveis nessa data. Os vereditos abaixo delimitam o uso NexIA e não dispensam o checklist de segurança.

| Nome | URL | Licença | Finalidade | Risco | Uso NexIA | Veredito |
|---|---|---|---|---|---|---|
| SlopMonster | https://github.com/ItsssssJack/SlopMonster | MIT | Checker Python de padrões recorrentes de escrita associada a IA em textos em inglês; pontua cinco categorias e pode verificar arquivos Markdown/HTML. | O checker local é simples, mas o fluxo opcional de reescrita chama CLIs de modelos autenticadas e pode transmitir o rascunho a provedores externos; o score também não é avaliação semântica. | Usar somente o checker, isolado em sandbox; não habilitar o fluxo externo de reescrita sem avaliação separada. | Usar como checker, somente em sandbox. |
| Presenton | https://github.com/presenton/presenton | Apache-2.0 | Gerador de apresentações e API: cria decks editáveis a partir de prompts, documentos ou modelos e exporta PPTX/PDF/PNG; oferece execução self-hosted e integração com provedores de modelos. | Superfície de dependências e rede do serviço/container, processamento de documentos e possível envio de conteúdo/chaves ao provedor de IA selecionado. | Avaliar apenas em ambiente isolado, com documentos sintéticos e configuração de rede/provedor controlada. | Testar em sandbox. |
| shader-effects-inc/shaders | https://github.com/shader-effects-inc/shaders | MIT (engine, componentes e bindings deste repositório) | Engine/renderizador WebGPU e biblioteca de componentes visuais/efeitos para integrar em projetos web; o README distingue o app desktop e recursos Pro do pacote MIT. | Dependência de WebGPU, cadeia de pacotes e integrações com agentes/MCP; recursos do app desktop/Pro não devem ser presumidos cobertos pela licença MIT do engine. | Fazer prova visual isolada; manter implementação alternativa/fallback sem WebGPU ou sem o pacote. | Testar para visual, com fallback. |
| lemomo-ai/lemo-opuscar | https://github.com/lemomo-ai/lemo-opuscar | Mista: código MIT; documentação/estilos CC BY-NC 4.0; assets e materiais de terceiros conservam suas próprias licenças. | Ferramenta criativa para produzir filmes/peças audiovisuais com estilos renderizados por código, direção de agente, desenho, trilha e mixagem. | Licenças variam por arquivo e versão; amostras, bibliotecas, fontes, HDRIs e outros assets podem ter termos próprios e restrições comerciais. | Explorar somente em teste criativo; antes de qualquer uso, validar a licença do arquivo/estilo e a origem/licença de cada asset incorporado. | Testar uso criativo, validando licença e origem dos assets antes de qualquer uso. |
| vercel-labs/agent-desktop | https://github.com/vercel-labs/agent-desktop | Apache-2.0 | CLI/biblioteca de computer use que lê a árvore de acessibilidade de apps desktop e permite a agentes interagir com elementos da interface. | Controle efetivo do desktop e permissões de acessibilidade; snapshots, clipboard, telas e comandos podem expor dados privados ou acionar operações reais. | Somente sandbox descartável, sem contas/dados reais, com permissões mínimas e confirmação humana antes de cada ação relevante. | Sandbox com gate humano. |
| tashfeenahmed/freellmapi | https://github.com/tashfeenahmed/freellmapi | MIT (código do repositório) | CLI/proxy que agrega endpoints de provedores de LLM sob uma interface compatível com OpenAI, com roteamento e failover. O próprio projeto declara uso para experimentação pessoal. | Termos e limites dos provedores, tratamento/roteamento de prompts e chaves, disponibilidade variável e risco de exposição de credenciais. | Apenas protótipo pessoal com chaves próprias; não encaminhar dados de clientes nem integrar em serviço de produção. | Somente protótipo, com chaves próprias, sem uso para cliente nem produção. |
| morluto/rea | https://github.com/morluto/rea | MIT (código de autoria do projeto; materiais de terceiros mantêm seus termos) | Ferramenta para pesquisa, educação, interoperabilidade, preservação e análise de software que o usuário possui ou está autorizado a examinar. | Uso sem autorização pode violar direitos e termos; integrações com ferramentas comerciais exigem licenças e autorizações próprias, não concedidas pelo REA. | Não adotar como ferramenta geral; qualquer exceção exige autorização escrita aplicável ao alvo e às ferramentas envolvidas. | Evitar uso geral; somente com autorização escrita. |

## Checklist
- [ ] Origem, mantenedor e proveniência
- [ ] Versão/commit e data
- [ ] Texto da licença e compatibilidade
- [ ] Manutenção e dependências
- [ ] Permissões mínimas
- [ ] Rede justificada e limitada
- [ ] Dados e telemetria
- [ ] Ausência de segredos
- [ ] Sandbox implementado e evidenciado
- [ ] Aprovação humana explícita

PENDENTE = falta evidência; APROVADO = todos os gates passaram; REJEITADO = incompatibilidade ou risco impeditivo. Não preencha com candidatos fictícios.
