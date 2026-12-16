# Workflow: Frankenstein (combinação inteligente de referências)

Combinar **princípios** de várias referências numa composição nova e coerente. Nunca colar seções de sites diferentes.

## Entrada
Projeto + direção de arte já definida (ver `creative-direction` em `prompts/`). Sem direção, não há critério para escolher: volte ao `/design` passo 3.

## Passos

1. **Recuperar candidatos** sem reanalisar: `python3 -I query.py top <critério> -n 6 [--tag ...] [--sector ...]` para cada elemento que o projeto precisa (hero → composition; tipografia → typography; entrada de elementos → animation…). Complementar com `search`. Abrir só as fichas dos finalistas.
2. **Mapa por seção**: uma linha por elemento, com **o princípio**, não o visual:

   | Elemento | Referência | O que aproveitar (princípio) | Classe Elementor |
   |---|---|---|---|
   | Hero | A | proporção texto/imagem 5:7, título em 3 linhas com contraste de peso | CSS |
   | Header | B | menu que encolhe e perde a borda ao rolar | JS leve |
   | Tipografia | C | escala 1.333, serifa só em números | nativa |
   | Animação | D | entrada com blur→nítido, 600 ms, stagger 60 ms | CSS/JS |

3. **Teste de compatibilidade** (todos devem passar, senão cortar a referência):
   - **Estética**: paleta, densidade e "temperatura" cabem juntas? (ex.: brutalista + luxo suave raramente cabem)
   - **Hierarquia**: só um nível de ênfase máxima por tela; as referências não podem disputar o foco.
   - **Ritmo**: alternância de densidade/escuro-claro entre seções faz sentido como sequência.
   - **Continuidade**: o mesmo raio, mesma escala de espaço, mesmo easing em todo o projeto. **Um sistema, várias fontes de ideia.**
   - **Responsividade**: o princípio sobrevive em 390 px?
   - **Viabilidade**: classe Elementor aceitável para o prazo do projeto?
   - **Performance**: soma das animações cabe no orçamento (`implementation-guides/performance/animation-budget.md`).
4. **Máximo 3 fontes de ideia por página** (uma dominante, duas de apoio). Mais que isso vira colagem.
5. **Unificar em tokens**: cores, escala tipográfica, espaçamentos, raios, easings/durações definidos UMA vez e usados em todas as seções.
6. **Apresentar** ao usuário: tabela do passo 2, tokens, o que foi deliberadamente descartado e por quê.
7. **Registrar**: se a combinação funcionou, salvar em `~/.kerningkey/techniques/` a "receita" (quais princípios, quais tokens) para reuso.

## Anti-padrões
- Copiar a estrutura de HTML ou o texto de uma referência.
- Misturar três linguagens de animação diferentes.
- Usar uma referência só porque tem nota alta, sem checar se serve ao projeto.
- Hero de um site + resto de outro sem transição visual entre eles.
