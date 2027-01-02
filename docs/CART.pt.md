# 🔌 Instalar em cada cartucho — Manual

[← Voltar ao início](../README.pt.md) · [English](CART.md) · **Português** · [Español](CART.es.md)

A [página](https://cyberrep.github.io/n64drive/) faz tudo isto por você: veja o [manual da página](SITE.pt.md). Este texto é para quem prefere fazer à mão, com o zip do seu cartucho, da [página de versões](../../../releases).

---

## 1. Faça uma cópia do cartão

1. Ponha o SD no computador e crie nele uma pasta vazia.
2. Copie para ela **tudo** o que há no cartão, também os arquivos ocultos.
3. Confira se os **saves** e o **menu original** estão na cópia.

Para voltar atrás, copie tudo de volta.

## 2. Experimente, sem trocar nada

1. Do zip, abra a pasta `1-experimentar` e copie o que há nela para a raiz do cartão: o `n64drive.z64` e a pasta `.n64`.
2. No N64, abra o `n64drive.z64` pelo menu que já está no cartucho, como um jogo.
3. Vá em *Opções → EverDrive → Testar o cartucho e o cartão*.
4. Abra um jogo cujo save não faça falta.

> Neste passo, o RESET pode voltar para o menu antigo. O save só é guardado quando o N64DRIVE abrir de novo, sem desligar antes.

## 3. Troque o menu

Só faça isto se o passo 2 funcionou.

1. Se jogou algo, aperte RESET e espere o menu antigo voltar antes de desligar.
2. No computador, guarde o menu original com outro nome. Por exemplo, `OS64.v64` vira `OS64.v64.antigo`.
3. Copie o que há na pasta `2-trocar-o-menu` do zip para a raiz do cartão. O arquivo vai para este lugar:

| Cartucho | Arquivo no cartão |
|---|---|
| **ED64 Plus** | `ED64P/OS64P.V64` |
| **EverDrive 64 V1, V2, V2.5, V3, X5 e X7** | `ED64/OS64.v64` |
| **EverDrive 64 PRO** | `ed64/menu.n64` |
| **SummerCart64** | `sc64menu.n64`, na raiz |
| **64drive** | `menu.bin`, na raiz |

Só quer esse arquivo? Está em [`boot/menus/`](../boot/menus), numa pasta por cartucho. É sempre o mesmo menu, só com o nome que cada cartucho procura. Se o seu cartão não tem essa pasta, confira o modelo do cartucho. Num cartão novo é normal: a pasta vem junto.

> 🧪 **64drive:** vá direto ao passo 3. Guarde o `menu.bin` original e copie o nosso.

**Para voltar ao menu original:** apague o arquivo novo e devolva o nome do antigo.

---

## 🧪 DreamDrive64 (beta)

Nele o menu vai **dentro do firmware da placa**. O `n64drive.z64` não é usado, e os passos 2 e 3 não valem.

> ⚠️ **Este firmware ainda não rodou num DreamDrive64 de verdade.** Se der errado, o cartucho pode não ligar até você gravar o firmware original de volta pelo USB. Guarde o original antes.

1. Baixe o arquivo da região do seu console, em [`firmware/dreamdrive64/`](../firmware/dreamdrive64): **NTSC** (Américas e Japão) ou **PAL** (Europa e Austrália). Com o errado, o console não abre nada.
2. Com o cartucho **fora do console**, segure o botão **Boot** da placa e ligue o cabo USB no computador. Aparece uma unidade chamada `RPI-RP2`.
3. Guarde o firmware original com o [picotool](https://github.com/raspberrypi/picotool): `picotool save -a original.uf2`. Depois, repita o passo 2. Se preferir, use o que os autores da placa publicam em [Releases](https://github.com/khill25/Dreamdrive64/releases).
4. Copie o `.uf2` do N64DRIVE para a unidade `RPI-RP2`. Quando termina, ela some sozinha.
5. Tire o cabo, ponha o cartão SD e ligue o console.

**Para voltar ao firmware original:** repita os passos 2 e 4 com o arquivo original.

| Deve funcionar | Ainda não funciona |
|---|---|
| Jogos `.z64`, `.v64` e `.n64` | Correções (patches) e trapaças |
| Saves de EEPROM | Saves de FlashRAM e de SRAM 128K |
| Capas, opções, favoritos, recentes e estatísticas | Menu dentro do jogo, relógio e voltar ao menu pelo RESET |

> ⚠️ **Não confie ainda nos saves de SRAM de 32K.** Eles são gravados, mas num simulador da placa a SRAM falhou na velocidade normal dos jogos. Copie os seus saves antes.

Os saves do firmware original também servem: copie `ddr_firmware/n64/eeprom/Jogo.z64.eep` para `.n64/saves/Jogo.eep`.

---

> 🎮 **Pôs jogos novos no cartão pelo computador?** No console, escolha *Opções → EverDrive → Ler o cartão de novo*. O menu guarda a lista de jogos e abre com ela. Prefere que ele leia sempre? Mude *Ler ao ligar* para **Sim**.

---

## 💾 Como o save funciona em cada um

| Cartucho | Quando o save vai para o cartão |
|---|---|
| **ED64 Plus, V1, V2, V2.5 e X5** | Quando você aperta **RESET** e o menu volta. **Nunca desligue direto depois de salvar.** |
| **V3 e X7** | Quando você aperta RESET ou, se desligar direto, quando **liga de novo**: a bateria do cartucho segura o save até lá. |
| **SummerCart64** | Sozinho, cerca de 1 segundo depois de o jogo salvar. |
| **EverDrive 64 PRO** | A própria placa guarda. |
| **64drive** | A própria placa guarda. Precisa do firmware 2.05, e o cabo USB tem de ficar fora: com ele ligado ao computador, a placa não guarda o save. |
| **DreamDrive64** | EEPROM: sozinho, 1 segundo depois de o jogo salvar, mas nunca nos primeiros 30 segundos. Se salvar no começo do jogo, **deixe o console ligado por pelo menos 40 segundos**. SRAM: não confie ainda. |

- Os saves ficam em `.n64/saves/`, com a versão anterior guardada ao lado.
- No menu, "SAVE GUARDADO" confirma que deu certo.
- **V3 e X7:** na primeira vez, teste com um save que não faça falta: salve, desligue, ligue e veja se aparece "SAVE GUARDADO". Se a bateria estiver gasta, o menu avisa e mantém o save que já estava no cartão. Aí use o RESET.
- **X5 e X7:** o menu testa a placa ao ligar e só guarda os tipos de save que ela provou. Veja em *Opções → EverDrive → Teste do save*. Se aparecer "Não" em tudo, não jogue nada que precise salvar.

---

## ❓ Problemas comuns

| O que acontece | O que fazer |
|---|---|
| A TV não mostra a imagem, ou ela treme | Aperte **L, R e Z juntos**: troca a resolução. |
| Um jogo fica em tela preta | *Opções do jogo* (START na ficha): desligue *Menu e trapaças*. Se for um jogo modificado, tente *Chip (CIC)* e *Limpar a memória*. |
| Um jogo não abre | A tela mostra o motivo e um código. Tire uma foto dela e mande nos [pedidos](../../../issues), com o modelo do cartucho. |
| O jogo não salva | *Opções do jogo → Tipo de save*. |
| A imagem é cortada nas beiras | *Opções → Aparência → Ligação*, ou *Console N64 → Ajuste de imagem*. |
| O menu avisa que um arquivo está com defeito | Copie os saves para o computador, verifique o cartão nele e copie de novo o arquivo que o aviso mostra. |
| A tela parou | Anote o jogo e o que você fez antes, e mande com o `.n64/logs/n64diag.txt` (*Opções → EverDrive → Gravar o diagnóstico no cartão*). |
