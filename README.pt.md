# 🎮 N64DRIVE — Menu para EverDrive 64 e SummerCart64

[English](README.md) · **Português** · [Español](README.es.md)

Um menu novo para o cartucho do seu **Nintendo 64**, por **Rodrigo Tadeu "CyberRep"**, do mesmo jeito do menu do [3DO ODE](https://github.com/cyberrep/3doode). Está em **6 idiomas** (Português, Español, English, Français, Italiano, Deutsch), roda em **NTSC e PAL**, com ou sem **Expansion Pak**, e o mesmo arquivo serve em todos os cartuchos da lista abaixo.

> 🌐 **Comece por aqui — prepare o seu cartão SD pelo navegador, sem instalar nada:** **[https://cyberrep.github.io/n64drive/](https://cyberrep.github.io/n64drive/)** (Chrome ou Edge no computador). 📖 [Manual da página](docs/SITE.pt.md)

> 🧪 **Experimente sem trocar nada.** O `n64drive.z64` abre pelo menu que já está no seu cartucho, como se fosse um jogo. Gostou? Aí você troca o menu. [Como instalar em cada cartucho](docs/CART.pt.md).

> 🎮 **Menu dentro do jogo e trapaças.** Segure três botões e uma telinha abre por cima do jogo: continuar, ligar trapaças, resetar ou voltar ao menu. [Como funciona](#️-menu-dentro-do-jogo).

**Versão atual:** menu **1.3** · [histórico de versões](CHANGELOG.pt.md)

> [!CAUTION]
> ### ⚠️ Faça uma cópia do cartão antes
> Copie o cartão SD inteiro para o computador, principalmente os **saves** e o **menu original**. Leva poucos minutos e só precisa ser feito uma vez. Para voltar ao menu de antes, é só devolver o arquivo dele.

---

## 🔌 Em quais cartuchos funciona

| Cartucho | Menu 1.3 |
|---|---|
| **ED64 Plus** (o vermelho) | ✅ Compatível |
| **EverDrive 64 V1, V2, V2.5 e V3** | ✅ Compatível |
| **EverDrive 64 X5 e X7** | ✅ Compatível |
| **EverDrive 64 PRO** | ✅ Compatível |
| **SummerCart64** | ✅ Compatível |
| **64drive** HW1 e HW2, com firmware 2.05 | 🧪 Novo: falta testar numa placa de verdade |
| **DreamDrive64**, com o nosso firmware | 🧪 Novo: falta testar numa placa de verdade. [Como instalar](docs/CART.pt.md#-dreamdrive64-beta) |

> 💾 **X5 e X7:** o menu testa o save da placa ao ligar. Se ela não passar no teste, ele avisa antes de abrir o jogo.

O menu descobre sozinho qual é o cartucho e **só mostra o que ele tem**.

---

## ✨ Destaques

| | |
|---|---|
| 🖼️ **6 modos de exibição** | Lista, Capas, Carrossel, Carrossel FX, Vitrine e Faixa. |
| 📺 **Feito para a sua TV** | Você diz como o N64 está ligado (TV de tubo, LCD no cabo AV ou RGB com escalador) e o menu acerta resolução, borda e cores. 480i ou 240p em qualquer console. |
| 🎮 **Menu dentro do jogo** | Continuar, trapaças, resetar e voltar ao menu, sem sair do jogo. |
| 🃏 **Trapaças** | Um pacote pronto, com até 100 por jogo, e a tela para criar as suas, com códigos do GameShark. |
| 🩹 **Traduções e jogos modificados** | Correções `.ips`, `.aps`, `.bps`, `.ups` e `.xdelta` aplicadas na hora de abrir. Escolha entre as que estão na pasta do jogo, ou grave o jogo já corrigido num arquivo novo. O original não muda. |
| 💾 **Saves** | Gerenciador de saves e do Controller Pak, com a versão anterior guardada. |
| ⭐ **Favoritos, Recentes e Estatísticas** | Ranking dos mais jogados e contador de partidas. |
| 🔎 **Filtro e ordenação** | Filtra por gênero e país; ordena por nome, ano, gênero, produtora ou mais jogados. |
| 🎬 **Prévia em vídeo, com som** | Na lista, na ficha e em tela cheia. Os vídeos são seus: o [conversor de PC](docs/MANUAL.pt.md) converte. |
| 🎵 **Som** | Efeitos sonoros, 10 músicas de fundo, as suas próprias músicas e volume em barra. |
| ⏰ **Data e hora** | Nos cartuchos com relógio. Sem relógio, nada aparece. |
| 📚 **Cartões grandes** | Testado com 20 mil jogos com Expansion Pak; cerca de 15 mil sem ele. |
| 🧭 **Assistente de configuração** | Na primeira vez, pergunta o principal: idioma, a sua TV, como ver os jogos, som e fundo. |
| 🌍 **6 idiomas** | Trocados na hora. |

---

## 📸 Telas

<table>
<tr>
<td align="center"><b>Menu principal</b><br><img src="github/01-menu-principal.png" width="380"></td>
<td align="center"><b>Descrição do jogo</b><br><img src="github/08-descricao.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Lista</b><br><img src="github/02-lista.png" width="380"></td>
<td align="center"><b>Capas</b><br><img src="github/03-capas.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Carrossel</b><br><img src="github/04-carrossel.png" width="380"></td>
<td align="center"><b>Carrossel FX</b><br><img src="github/05-carrossel-fx.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Vitrine</b><br><img src="github/06-vitrine.png" width="380"></td>
<td align="center"><b>Faixa</b><br><img src="github/07-faixa.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Opções</b><br><img src="github/09-opcoes.png" width="380"></td>
<td align="center"><b>Filtro</b><br><img src="github/10-filtro.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Estatísticas</b><br><img src="github/11-estatisticas.png" width="380"></td>
<td align="center"><b>Informações do console</b><br><img src="github/13-info-console.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Menu dentro do jogo</b><br><img src="github/60-menu-no-jogo.png" width="380"></td>
<td align="center"><b>Trapaças</b><br><img src="github/61-trapacas.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Opções do jogo</b><br><img src="github/62-opcoes-do-jogo.png" width="380"></td>
<td align="center"><b>Gerenciador de armazenamento</b><br><img src="github/12-gerenciador.png" width="380"></td>
</tr>
<tr>
<td align="center"><b>Assistente de configuração</b><br><img src="github/49-assistente.png" width="380"></td>
<td align="center"><b>Testar o cartucho e o cartão</b><br><img src="github/50-diagnostico.png" width="380"></td>
</tr>
</table>

---

## 🚀 Como começar

1. **Copie o cartão SD inteiro para o computador.**
2. Abra **[a página](https://cyberrep.github.io/n64drive/)** no Chrome ou no Edge, escolha o seu cartucho e o cartão. Ela copia o menu, as capas, as telas e os dados dos seus jogos. 📖 [Passo a passo](docs/SITE.pt.md)
3. No N64, abra o **`n64drive.z64`** pelo menu atual, como um jogo.
4. Funcionou? Volte à página e escolha **trocar o menu**. Ela guarda uma cópia do menu antigo ao lado.

Prefere fazer à mão? Baixe o zip do seu cartucho na [página de versões](../../releases) e siga o [manual de cada cartucho](docs/CART.pt.md).

> 💾 **ED64 Plus e EverDrive V1, V2, V2.5 e X5: aperte RESET antes de desligar.** Depois de salvar no jogo, aperte RESET e espere o menu voltar. É nessa hora que o save vai para o cartão. Se desligar direto, o save daquela partida se perde; o de antes continua guardado.
>
> **V3 e X7:** pode desligar depois de salvar. A bateria do cartucho segura o save, e ele vai para o cartão quando você liga de novo: o menu mostra "SAVE GUARDADO". Na primeira vez, confira esse aviso com um save que não faça falta. Se o menu disser que a bateria não segurou, use o RESET.

---

## 📺 A sua TV: a opção Ligação

O mesmo N64 pede ajustes diferentes numa TV de tubo e numa TV fina. Em *Opções → Aparência → TELA: EXTRAS DO N64 → Ligação* você diz como ele está ligado, e o menu acerta o resto:

| Ligação | Resolução | Borda da tela | Cores |
|---|---|---|---|
| **TV de tubo** | Normal (240p) | Média | Suaves (cabo AV) |
| **LCD no cabo AV** | Alta (480i) | Pequena | Suaves (cabo AV) |
| **RGB com escalador** | Alta (480i) | Nenhuma | Vivas |
| **Outra** | você escolhe | você escolhe | você escolhe |

<p align="center"><img src="github/63-ligacao.png" width="420" alt="A opção Ligação"></p>

- As duas resoluções funcionam **com e sem Expansion Pak**. Sem ele, em 480i, o menu guarda menos capas na memória.
- **A TV não mostrou a imagem?** Aperte **L, R e Z juntos**: a resolução troca na hora e fica gravada.
- *Opções → Console N64 → Ajuste de imagem* move a imagem e muda a borda.

---

## 🎞️ Menu dentro do jogo

Uma telinha com **Continuar**, **Trapaças**, **Resetar jogo** e **Voltar ao menu**.

1. Ligue em *Opções → EverDrive → DURANTE O JOGO → Menu* e escolha a combinação: **L + R + C** cima, baixo, esquerda ou direita. Vem desligado.
2. No jogo, segure os três botões por um instante, só eles, no controle 1.

Para voltar direto, sem a telinha, escolha em *Voltar ao menu*: **L + R + Z + C baixo** ou **L + R + A + B**, por 1 segundo.

- **Nem todo jogo aceita.** A ficha do jogo mostra na linha **IGM** se ele aceita; quando não aceita, ele abre normalmente, sem a telinha.
- Se um jogo travar com a telinha, desligue só para ele em *Opções do jogo → Menu e trapaças*.
- No **EverDrive 64 PRO**, a volta ao menu é pelo botão RESET.

---

## 🃏 Trapaças

O pacote `cheats.pak` traz trapaças da coleção do [Libretro](https://github.com/libretro/libretro-database), até 100 por jogo. O menu acha o jogo pelo código que está dentro dele: o nome do arquivo não importa.

- **Ligar**: na ficha do jogo, **START** → *Trapaças*. Ou na telinha, com o jogo rodando.
- **Criar as suas**: na lista de trapaças, **Z**. Escreva o nome e os códigos do GameShark; START grava.
- **Trazer de fora**: um arquivo `.cht` do RetroArch com o nome do jogo, em `.n64/cheats/`, vale no lugar do pacote.

---

## 🩹 Opções do jogo

**START** na ficha abre o que vale só para aquele jogo:

| Opção | Para quê |
|---|---|
| **Trapaças** | A lista do jogo. |
| **Tipo de save** | Se o jogo não salva, escolha o certo. |
| **TV do jogo** | NTSC, PAL ou PAL-M. |
| **Menu e trapaças** | Desligue se o jogo travar com eles. |
| **Correção** | Usa ou não uma correção. **A** abre a lista das que estão na pasta do jogo. |
| **FlashRAM como SRAM** | Só no V1 a V3 e no ED64 Plus, em jogos com save FlashRAM. Automático liga só no WWF No Mercy. |
| **Chip (CIC)** e **Limpar a memória** | Para jogo que fica em tela preta. O normal é deixar no automático. |

### Correções: escolher e gravar

Ponha a correção (`.ips`, `.aps`, `.bps`, `.ups` ou `.xdelta`) na mesma pasta do jogo, com qualquer nome. Na opção **Correção**, aperte **A** para ver a lista:

| Botão | O que faz |
|---|---|
| **A** | Escolhe a correção. A escolha fica guardada. |
| **START** | Joga com ela. O arquivo do jogo não muda. |
| **Z** | Grava o jogo já corrigido num `.z64` novo, na mesma pasta. |

- Sem escolher nada, o menu usa a correção que tem o mesmo nome do jogo, se houver.
- Gravar um jogo grande pode levar alguns minutos. Não desligue antes do fim. Depois, **desligue e ligue o console**: o jogo novo aparece na lista.
- O jogo original e a correção não mudam. Depois de testar o jogo novo, você pode apagar a correção.
- O jogo novo começa com um **save próprio**, sem o progresso do original.
- Há uma pasta pronta com correções da comunidade, com os autores, em [`patches/`](patches). Marque a opção na [página](https://cyberrep.github.io/n64drive/), que põe cada uma no lugar certo do cartão: o menu reconhece o jogo e usa a correção sozinho.

> O `.xdelta` precisa ser feito sem compressão extra (`xdelta3 -S none`). Com `.bps` e `.xdelta`, o jogo original e o corrigido, juntos, têm de caber em 64 MB.

---

## 📺 O menu

### Menu principal

Cinco caixas: **Favoritos**, **Jogos**, **Estatísticas**, **Recentes** e **Opções**, e embaixo o painel do **Último jogo**. No topo, o espaço do **cartão SD** e do **Controller Pak**. Embaixo, um controle desenhado para cada entrada, aceso se há controle nela. Nos cartuchos com relógio, também a data e a hora.

### 🖼️ Os 6 modos de exibição

Escolha em *Opções → Aparência → JOGOS → Exibição*.

| Modo | Como é |
|---|---|
| **Lista** | Nomes à esquerda; à direita a capa, a tela ou o vídeo do jogo. |
| **Capas** | Grade de capas. |
| **Carrossel** | Capa grande no centro e as vizinhas menores dos lados. |
| **Carrossel FX** | O carrossel em perspectiva, com reflexo no chão. |
| **Vitrine** | Um jogo por vez: a capa grande, a ficha e a descrição. |
| **Faixa** | A tela do jogo e a descrição em cima; embaixo, uma fileira de capas. |

Jogo sem capa mostra um cartucho desenhado, com o nome.

### Botões

| Onde | Botões |
|---|---|
| **Menu principal** | Direcional escolhe · **A** abre · **START** joga o último jogo |
| **Jogos** | **A** ficha · **START** joga · **B** volta · **C** favorita · **Z** filtro |
| **Lista** | ◄ ► pulam de letra · **L / R** passam uma página |
| **Carrosséis** | ▲ ▼ pulam de letra |
| **Capas, Vitrine e Faixa** | **L / R** pulam de letra |
| **Ficha do jogo** | **A** joga · **START** opções do jogo · **B** volta · **C** favorita · **Z** vídeo · ◄ ► outro jogo · **L / R** página da descrição |
| **Recentes e Estatísticas** | Iguais a Jogos, com **Z** para limpar a lista |
| **Filtro** | **A** marca · **C** limpa · **B** aplica e volta |
| **Opções** | ▲ ▼ anda · ◄ ► ou **A** muda · **B** volta |
| **Qualquer tela** | **L + R + Z** troca a resolução |

### Descrição do jogo

Em *Aparência → MÍDIAS → Descrição* você escolhe o que aparece: 10 combinações de capa, tela e vídeo. Em *Aparência → DESCRIÇÃO*, cada dado da ficha pode ser mostrado ou escondido.

<p align="center"><img src="github/21-descricao-arrumacoes.png" width="820" alt="As arrumações da descrição"></p>

---

## ⚙ Opções — o menu inteiro

Clique em cada seção para abrir. Tudo é gravado sozinho no cartão (`.n64/config/n64config.ode`).

<details>
<summary><b>🎨 Aparência</b></summary>

**Menu principal**

| Opção | Valores | O que faz |
|---|---|---|
| Favoritos · Recentes · Estatísticas · Último jogado | Menu e Jogos · Menu Principal · Jogos · Desligado | Onde cada um aparece. |
| Hora · Data | Mostrar · Esconder | Só aparecem com relógio no cartucho. |
| Espaço do cartão · Espaço do Pak · Controles | Mostrar · Esconder | O que a tela principal mostra. |
| Tela ao ligar | Menu principal · Jogos · Favoritos · Recentes · Último jogo | Onde o console começa. *Último jogo* abre o jogo sozinho; segure um botão para ficar no menu. |

**Jogos**

| Opção | Valores | O que faz |
|---|---|---|
| Exibição | Lista · Capas · Carrossel · Carrossel FX · Vitrine · Faixa | O modo de ver os jogos. |
| Mostrar jogos | Lista · Pastas | Tudo junto ou pelas pastas do cartão. |
| Ordenar por | Nome · Ano · Gênero · Produtora · Mais jogados | A ordem da lista. |
| Lembrar a posição | Ligado · Desligado | Abre Jogos no último jogo jogado. |
| Nome dos jogos | Título · Arquivo | O título ou o nome do arquivo. |
| Artigo na frente | Ligado · Desligado | "The Legend of Zelda" em vez de "Legend of Zelda, The". |
| Velocidade do nome | Muito lenta a Muito rápida | Rolagem dos nomes longos. |
| Letras | MAIÚSCULAS · minúsculas · Primeira maiúscula · Como no nome | Como os textos são escritos. |

**Mídias**

| Opção | Valores | O que faz |
|---|---|---|
| Lista | Desligado · Capa · Tela · Vídeo | O que aparece ao lado da lista. |
| Descrição | 10 combinações de capa, tela e vídeo | O que a ficha mostra. |
| Formato das capas | Original · Ambilight · Fundo preto · Esticada | Veja [Formato das capas](#formato-das-capas). |
| Transparência das faixas | 0% a 100% | A faixa em cima das capas. |

**Descrição** — mostra ou esconde: Desenvolvedora, Produtora, Gênero, Ano, País, Vezes jogado, Última vez (com relógio), Jogadores, Código e save.

**Tela**

| Opção | Valores | O que faz |
|---|---|---|
| Tema | N64 | O tema de cores. |
| Fundo | Padrão · Fibra de carbono · Aço escovado · Colmeia · Listras · Grade · Chapa · Vinheta · Pontos | O fundo de todas as telas. |
| Protetor de tela | Desligado · 1 · 3 · 5 · 10 minutos | O logo e o console passeando pela tela. |
| Ligação · Resolução · Borda da tela · Cores | veja [A sua TV](#-a-sua-tv-a-opção-ligação) | A imagem para a sua TV. |

</details>

<details>
<summary><b>🎵 Áudio</b></summary>

| Opção | Valores | O que faz |
|---|---|---|
| Efeitos sonoros | Ligado · Desligado | Sons de andar, voltar, favoritar. |
| Música de fundo | Desligada · uma das músicas do cartão · Aleatória | Vêm 10: Arcade, Aurora, Caravana, Deserto, Horizonte, Nebulosa, Neon Drive, Órbita, Pixel Rush e Templo. Cabem até 30, com as suas. |
| Volume da música | Barra de 0 a 10 | Muda na hora. |

</details>

<details>
<summary><b>💾 Armazenamento e Saves</b></summary>

| Item | O que faz |
|---|---|
| **Gerenciador de armazenamento** | Três abas: Controller Pak, Cartão e Jogos. Copia, restaura e apaga notas e saves, e volta para a versão anterior de um save. **L / R** troca de aba. |
| **Fazer backup do Controller Pak** | Copia o pak inteiro para `.n64/saves/`. |
| **Restaurar backup do Pak** | Devolve o último backup. |
| **Diagnóstico do Controller Pak** | Espaço livre e estado do pak. |
| **Formatar o Controller Pak** | Guarda antes uma cópia no cartão. |

</details>

<details>
<summary><b>🔌 EverDrive</b></summary>

| Item | O que faz |
|---|---|
| **Informações do cartucho** · **Recursos** | O modelo da placa e o que ela tem. |
| **Informações do cartão** | Formato, tamanho, espaço livre, jogos, capas e telas. |
| **Ler o cartão de novo** | Relê a lista de jogos. Use quando puser ou tirar jogos do cartão sem a página. |
| **Ler ao ligar** | Sim · Só se houver novos · **Não** (padrão). Em Não, o console usa a lista guardada. *Só se houver novos* olha só a raiz do cartão. |
| **Data e hora** | Só com relógio no cartucho. |
| **Testar o cartucho e o cartão** | Diz o que está bom e o que merece atenção. |
| **Gravar o diagnóstico no cartão** | Cria `.n64/logs/n64diag.txt`, para mandar num pedido de ajuda. |
| **Jogos de outros consoles** | Mostrar · Esconder. [Veja](#jogos-de-outros-consoles). |
| **Corrigir jogo modificado** | Ligado · Desligado. Refaz a conta de verificação de um jogo modificado, que sem isso fica em tela preta. |
| **Menu** · **Voltar ao menu** | O [menu dentro do jogo](#️-menu-dentro-do-jogo). |
| **Registro no cartão** | Sempre · **Só com erro** (padrão) · Nunca. Anota em `.n64/logs/n64log.txt` o que aconteceu ao abrir o jogo. |
| **Cópia rápida do jogo** | Só no V1 a V3 e no ED64 Plus. Vem desligada. Se algum jogo travar com ela ligada, desligue. |
| **RESET reabre o jogo** | Só no SummerCart64 e no 64drive. |
| **Teste do save** | Só no X5 e no X7. |
| **Relógio nos jogos** · **Dados da placa** | Só no EverDrive 64 PRO. |

</details>

<details>
<summary><b>🕹️ Console N64</b></summary>

| Item | O que faz |
|---|---|
| **Informações do console** | Região, processador e velocidade medida, chips, memória e o que está ligado em cada entrada de controle. |
| **Ajuste de imagem** | Padrão de teste; move a imagem e muda a borda. |
| **Teste de controle** | Cada botão acende no desenho do controle. |
| **Memória RAM** · **Memória do RSP** · **Registradores dos chips** | Gravados em `.n64/roms/`. |

</details>

<details>
<summary><b>🌐 Geral</b></summary>

| Item | O que faz |
|---|---|
| **Idioma** | Português · Español · English · Français · Italiano · Deutsch. |
| **Sobre** | Versão do menu e agradecimentos. |
| **Fazer backup das configurações** · **Restaurar o backup** | As opções, os favoritos, os recentes e as estatísticas. |
| **Restaurar os padrões** | Volta só as opções ao padrão. |
| **Assistente de configuração** | Abre de novo o assistente da primeira vez. |
| **Limpar os favoritos** · **os recentes** · **as estatísticas** | Perguntam antes. |

</details>

---

## 🎬 Mídias: capas, telas, vídeo e música

A [página](https://cyberrep.github.io/n64drive/) busca as **capas**, as **telas** e os **dados** dos seus jogos no [Libretro](https://github.com/libretro-thumbnails/Nintendo_-_Nintendo_64) e grava no formato do menu. **Este repositório não guarda capas nem telas.** As **descrições**, em português, inglês e espanhol, vêm da pasta [`gamelist/`](gamelist). Outras músicas são suas: a página converte. Vídeos também são seus, e quem converte é o [conversor de PC](docs/MANUAL.pt.md).

| Pasta | Formato | Tamanho |
|---|---|---|
| `.n64/covers/` | `large.pak` e `small.pak`, ou um `.tex` por jogo | até 280 × 208 e 140 × 104 |
| `.n64/screenshots/` | `large.pak` e `medium.pak`, ou um `.tex` por jogo | até 280 × 208 e 140 × 104 |
| `.n64/videos/` | Cinepak (`.cvd`) e o som (`.adp`) | até 320 × 240, 15 quadros por segundo |
| `.n64/music/` | `.adp` | 32000 Hz |

**Trocar uma capa à mão:** ponha a imagem em `.n64/covers/large/`, em `.bmp`, com o nome do arquivo do jogo. Ela vale mais que o pacote.

### Formato das capas

Em *Opções → Aparência → MÍDIAS → Formato das capas*:

| Formato | Como fica |
|---|---|
| **Original** | A capa na proporção dela. |
| **Ambilight** (padrão) | A capa no meio e um brilho nas cores dela preenchendo a sobra. |
| **Fundo preto** | A capa no meio e a sobra preta. |
| **Esticada** | A capa esticada para a caixa inteira. |

<p align="center"><img src="github/22-formato-das-capas.png" width="820" alt="Os quatro formatos das capas"></p>

### Jogos de outros consoles

O menu lista jogos de outros consoles **se você puser no cartão um emulador de N64 para eles**, em `.n64/emu/`. **Emuladores e jogos não são fornecidos.** Esta parte foi pouco testada. Nesses jogos não há trapaças nem menu dentro do jogo.

---

## 📂 Como fica o cartão SD

```
n64drive.z64             o menu, para abrir como um jogo
Jogo (USA).z64           os seus jogos (.z64, .v64 ou .n64), na raiz ou em pastas
.n64/                    tudo do menu fica aqui
├── config/              opções, favoritos, recentes, estatísticas e dados dos jogos
├── covers/              capas
├── screenshots/         telas
├── videos/              prévias em vídeo
├── music/               músicas de fundo
├── cheats/              trapaças
├── saves/               saves dos jogos e backups do Controller Pak
├── emu/                 emuladores (você põe, se quiser)
├── roms/                os dados extraídos do console
├── logs/                registro e diagnóstico, para mandar num pedido de ajuda
└── temp/                arquivos de passagem
```

O menu só grava dentro da pasta `.n64`. A única exceção é o jogo corrigido que você manda gravar, que fica ao lado do original. No Mac e no Linux, pasta que começa com ponto fica escondida.

## 📦 O que tem neste repositório

```
boot/        o menu (n64drive.z64), sempre a última versão
             menus/ tem o arquivo de cada cartucho, com a pasta e o nome certos
media/       as 10 músicas do menu e o pacote de trapaças
gamelist/    as descrições dos jogos em português, inglês e espanhol
patches/     correções de jogos feitas pela comunidade, com os créditos
firmware/    o firmware para o DreamDrive64 (beta), com o código dele e as licenças
tools/       o conversor de PC (capas, telas, vídeos e músicas suas)
docs/        a página e os manuais (página, cartuchos e conversor)
github/      as telas desta página
```

---

## ❓ O que o menu não tem

- Wi-Fi, Bluetooth e Homebrew: os cartuchos da lista não têm rádio.
- Save state (congelar o jogo em qualquer ponto).
- 64DD e atualização do firmware do cartucho: use o menu do fabricante.

---

## 🙏 Créditos

- **[Reality Development Kit](https://github.com/n64brew/realitydevkit)** (libdragon) — o kit de desenvolvimento com que o menu é feito, com a **libcart**.
- **[krikzz](https://github.com/krikzz/ed64-pro-pub)** — os EverDrive e o código público do EverDrive 64 PRO.
- **[Libretro](https://github.com/libretro)** — as capas, as telas, os dados dos jogos e a coleção de trapaças.
- **[Recalbox](https://github.com/recalbox/recalbox-gamelists)** e **[TheGamesDB](https://thegamesdb.net)** — as descrições dos jogos, traduzidas aqui para português e espanhol.
- **[Dreamdrive64 / PicoCart64](https://github.com/khill25/Dreamdrive64)**, de Kaili Hill e Konrad Beckmann — a base do nosso firmware para o DreamDrive64.
- **[ares](https://github.com/ares-emulator/ares)** — a tabela de tipos de save.
- **[JetBrains Mono](https://github.com/JetBrains/JetBrainsMono)** — as letras do menu em alta resolução.
- **Obrigado a** [MrZekrom](https://www.reddit.com/user/MrZekrom/), pelos testes no X7, e **Gamma**, pelas sugestões de patches.

Jogos, BIOS e emuladores **não** são fornecidos.

## 📝 Histórico

O histórico do menu e da página está em **[CHANGELOG.pt.md](CHANGELOG.pt.md)**.

---

## 💛 Sobre o projeto

**Feito com amor** por um colecionador brasileiro, com uma mãozinha do Claude pelo caminho. É da mesma família do menu do **[3DO ODE](https://github.com/cyberrep/3doode)**: quem conhece um se acha no outro.

☕ **Curtiu o projeto? Você pode apoiar com uma doação:**

- PayPal: `compras@rodrigotadeu.com.br`
- Pix (chave aleatória): `7337eb1c-74f0-4d14-97bb-b49ff0265869`

## ⚖️ Licença

**Uso pessoal e gratuito.** Não é permitido modificar, descompilar, fazer engenharia reversa, vender (nem entregar junto com um produto vendido) ou usar este projeto para treinar inteligência artificial. O texto completo está em **[LICENSE.md](LICENSE.md)**; as partes feitas por outras pessoas e as licenças delas estão em **[THIRD-PARTY.md](THIRD-PARTY.md)**.

Nintendo 64 é marca da Nintendo. Este projeto não é ligado à Nintendo, à krikzz nem aos fabricantes dos cartuchos, nem endossado por eles.
