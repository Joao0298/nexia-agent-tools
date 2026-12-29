# NexIA Agent Tools

Biblioteca original para descoberta, triagem e governança de ferramentas de agentes.

## Princípios
- Originalidade e proveniência verificável.
- Licença verificada em fonte primária; nunca presumida.
- Sandbox com permissões mínimas antes de qualquer experimento.
- Aprovação humana explícita, identificada e registrada.
- Fail-closed: evidência ausente ou ambígua bloqueia.

## Estrutura
- skills/atlas/SKILL.md — procedimento Atlas.
- docs/candidate-registry.md — registro de candidatos.
- docs/gates.md — gates obrigatórios.
- src/nexia_agent_tools/ — validação local, sem execução externa.
- templates/ — modelos próprios.
- tests/ — testes unitários próprios.

## Uso
Python 3.11+, somente biblioteca padrão. O pacote valida metadados e decisões; não instala, baixa, invoca ou executa ferramentas candidatas.

Os wrappers são descritores e validadores: não executam código de terceiros. Não há subprocess, rede, eval ou exec no pacote. Aprovação registrada não substitui revisão jurídica, operacional ou de segurança.

## Estado inicial
Nenhum candidato externo está aprovado. Consulte o registro antes de qualquer avaliação.

## NexIA Atlas OS

- [Site publicado](https://nexia-atlas-os.bolt.host/)
- [Catálogo](https://nexia-atlas-os.bolt.host/#catalogo)
- [Estrutura e método](https://nexia-atlas-os.bolt.host/#estrutura-e-metodo)



