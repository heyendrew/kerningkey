# Revisão crítica da entrega

Nada é "concluído" sem passar por aqui. A revisão é feita na conversa principal; para auditoria independente use o subagente `ui-auditor`.

## 1. Critérios (nota 0–10 cada, com 1 linha de evidência)
Sofisticação visual · Originalidade · Composição · Alinhamento · Hierarquia · Tipografia · Consistência · Microdetalhes · Qualidade das animações · Fluidez · Responsividade · Performance · Experiência do usuário.
Meta: nenhum critério abaixo de 7; se estiver, corrigir antes de entregar (ou dizer claramente por que não).

## 2. Detectores de problema (marcar o que encontrar)
**Cara de template**: hero genérico (título centrado + subtítulo + 2 botões + mockup flutuando); grade de 3 cards iguais com ícone; seções todas com o mesmo padding; foto de banco; depoimento em carrossel sem rosto.
**Excesso**: cards demais; gradiente sem função; sombra em tudo; borda + sombra + raio juntos; ícone decorativo sem significado; animação em todo elemento; parallax sem motivo.
**Inconsistência**: mais de 2 famílias tipográficas; mais de 5 tamanhos de texto fora da escala; espaçamentos fora da escala (ex.: 37 px); raios variados; cores fora dos tokens; alinhamentos "quase" (off por 1–4 px).
**Hierarquia**: nenhuma coisa claramente mais importante; dois CTAs principais competindo; tipografia que só funciona com cor.
**Desconexão**: seção que parece de outro site; transição seca entre fundos sem intenção.
**Ritmo**: repetição do mesmo padrão em 3+ seções sem justificativa.

## 2b. Passe de alinhamento e ritmo (unslop, escopo reduzido)
Origem: `knowledge/unslop/` (Damir Sokolovsky, CC BY 4.0). Passar os grupos *Spacing* e *Components/Layout* de `knowledge/unslop/references/signs.md` e `tokens.md` e listar cada desvio com onde está. O que a identidade do projeto decide (caixa alta, pílula, peso, movimento) não é defeito. Fechar com o **teste do template**: se eu trocasse o nome do produto por outro, a tela ainda serviria? Se sim, a direção está fraca.

## 3. Verificações mensuráveis (fazer, não presumir)
- [ ] Abrir em 1440, 1024, 768, 390: sem rolagem horizontal, sem texto cortado, sem sobreposição.
- [ ] Medir alinhamentos (bordas esquerdas de títulos/textos/botões coincidem; usar `probe-layout.js`).
- [ ] Conferir escala de espaçamento e tipografia contra os tokens.
- [ ] Contraste AA (4.5:1 texto normal, 3:1 grande). Há verificador em `~/.claude/plugins/cache/replica-skill/replica-skill/1.0.0/replica-design/contrast.py`.
- [ ] Foco visível por teclado; alvos de toque ≥ 44 px no mobile (HIG: 44 pt; ~12 px entre elementos com fundo, ~24 px entre os sem fundo).
- [ ] `prefers-reduced-motion` desliga/reduz as animações.
- [ ] Sem CLS ao carregar fontes/imagens (dimensões reservadas); LCP é a imagem/título certo.
- [ ] Peso de JS/CSS adicionado por animações e bibliotecas anotado.
- [ ] **Sem palavra órfã** (PRINCIPIOS 2b): rodar `prompts/probes/probe-orfas.js` em 1440 e 390; peças em HTML pelo `tools/medir_slides.py`; o resto no olho.
- [ ] Textos reais (nada de lorem); dado extremo testado (`knowledge/motion/break-ui`).

## 4. Preferências e histórico
Conferir `~/.kerningkey/preferencias.md` e a seção "Gosto" da identidade antes de entregar.

## 5. Saída da revisão
Tabela de notas, lista de problemas por gravidade (bloqueia / melhora / detalhe), o que foi corrigido na hora, o que ficou pendente e por quê.
