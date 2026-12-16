# Como usar o KerningKey

Chame `/kern` e diga o que quer, em português normal. Exemplos:

| Você quer | Escreva |
|---|---|
| Uma landing page | `/kern landing page para uma clínica de fisioterapia` |
| Um carrossel | `/kern carrossel de 7 slides sobre rotina de sono, pra esse cliente` |
| Um story ou post | `/kern story anunciando a turma de janeiro` |
| Material impresso | `/kern flyer A5 com sangria para a gráfica` |
| Estudar um site | `/kern analise essa referência https://...` |
| Achar algo já estudado | `/kern quais referências têm a melhor tipografia?` |
| Misturar referências | `/kern combine o hero dessa com a tipografia daquela` |
| Uma segunda opinião | `/kern critique esta página` |
| Tirar a cara de IA | `/kern essa tela está com cara de feita por IA` |

## O que acontece por dentro
1. Ele descobre de qual projeto é e qual a identidade. Se não existe, define com você.
2. Escreve a direção de arte em 5 linhas e espera o seu ok.
3. Produz, renderiza e olha o resultado.
4. Revisa contra os princípios. Em carrossel, quem aprova é outro agente, não quem fez.

## Onde fica o que é seu
Tudo em `~/.kerningkey/`: `preferencias.md`, `identidades/`, `references/`, `components/`, `techniques/`. Atualizar o plugin não mexe nessa pasta.

## Manutenção
- Depois de gravar uma ficha ou componente à mão: `python3 -I query.py reindex` (o hook do plugin também faz isso sozinho).
- Técnica nova sua vai em `~/.kerningkey/techniques/`.
