# 📝 Histórico de versões

[← Voltar ao início](README.pt.md) · [English](CHANGELOG.md) · **Português** · [Español](CHANGELOG.es.md)

Tudo o que mudou no **menu** (`n64drive.z64`), na **página** e no **conversor de PC**, da versão mais nova para a mais antiga.

- [Menu — 1.3](#menu--13)
- [Menu — 1.2](#menu--12)
- [Menu — 1.1](#menu--11)
- [Menu — 1.0](#menu--10)
- [Menu — antes da 1.0 (versões 0.x)](#menu--antes-da-10-versões-0x)
- [Página e conversor de PC](#página-e-conversor-de-pc)

---

## Menu — 1.3

**Cartuchos novos (beta)**
- **64drive HW1 e HW2**: copie o `menu.bin` para a raiz do cartão. Lista, capas, configurações, correções, trapaças, menu dentro do jogo e saves de EEPROM, SRAM e FlashRAM. Para guardar os saves, o firmware da placa precisa ser o 2.05.
- **DreamDrive64 (firmware beta)**: feito por nós sobre o original de Kaili Hill, e agora grava no cartão. O N64DRIVE vai dentro dele. Configurações, recentes, favoritos e estatísticas ficam guardados, e jogos `.v64` e `.n64` abrem. Saves de EEPROM vão para o cartão; quem salvar no começo do jogo deve deixar o console ligado por pelo menos 40 segundos. Saves de SRAM também são gravados, mas **não confie neles ainda**: num simulador da placa, a SRAM falhou na velocidade normal dos jogos. Correções, trapaças, menu dentro do jogo e FlashRAM não funcionam nele. **Nenhuma placa de verdade rodou este firmware**: guarde o original antes. O código dele está na pasta do firmware.

> 🧪 O 64drive e o DreamDrive64 são beta: nenhum dos dois rodou ainda numa placa de verdade. Faça uma cópia do cartão antes e [conte como foi](https://github.com/cyberrep/n64drive/issues).

**Cartão mais protegido (ED64 Plus, V1, V2, V2.5 e V3)**
- Corrigido um defeito da 1.1 e da 1.2 que podia estragar a tabela do cartão quando uma leitura falhava na hora errada. **Atualize.**
- Leitor de cartão novo: confere cada setor e repete o que veio errado.

**Correções de jogos (patches)**
- O menu reconhece o jogo e usa a correção certa da pasta `.n64/patches` sozinho, qualquer que seja o nome do arquivo do jogo. Há uma pasta pronta em [`patches/`](https://github.com/cyberrep/n64drive/tree/main/patches), com os autores.
- Também aproveita as correções das pastas do menu original do EverDrive.
- **WWF No Mercy** (V1 a V3 e ED64 Plus): correção automática para a tela preta. Experimental.

**Saves**
- Jogos com save mostram um disquete verde na lista e nas capas.
- O aviso SAVE GUARDADO mostra a capa do jogo.
- Saves do alt64 e do Altra64 em `ED64P/SDSAVE` são aproveitados na primeira vez (menos os de 128 KB).
- Tipo de save certo em 13 jogos modificados, protótipos e conversões.
- Aviso na primeira versão do WWF No Mercy (USA), que pode apagar o save por um defeito de fábrica.

**Ao abrir o jogo**
- O chip 5167 é reconhecido sozinho, para algumas traduções e jogos do 64DD convertidos.
- Menos trabalho no cartão antes de cada jogo.
- **Cópia rápida do jogo** (V1 a V3 e ED64 Plus): opção nova, desligada de fábrica.

**Outros**
- EverDrive 64 PRO: corrigida uma leitura que podia travar a placa.
- SummerCart64: tensão e temperatura em *Informações do cartucho*.
- EverDrive V2.5 aparece com o nome certo.
- Registros em `.n64/logs`. Só gravam quando algo dá errado, e dá para mudar em *Diagnóstico*.
- *Sobre → Agradecimentos*: MrZekrom (testes no X7), Gamma (sugestões de correções) e os autores das correções.

---

## Menu — 1.2

**Correções e opções do jogo**
- **Escolha a correção**: *Opções do jogo → Correção* mostra todas as da pasta do jogo (`.ips`, `.aps`, `.bps`, `.ups` e `.xdelta`), com qualquer nome. Não é preciso renomear nada, e a escolha fica gravada.
- **Grave o jogo já corrigido**: na mesma lista, **Z** cria um arquivo `.z64` novo e confere o que gravou. O jogo original não muda, e a correção pode ser apagada depois. No EverDrive 64 PRO, isto ainda não foi testado.

**Saves**
- **X7**: corrigido o save que se perdia ao desligar o console sem apertar RESET.
- **X5 e X7**: saves que o menu original guardou em `ED64/gamedata` são aproveitados na primeira vez que o jogo abre no N64DRIVE.
- Corrigido o save de quatro jogos japoneses, antes tratados como jogos sem save: Akumajou Dracula Mokushiroku, Akumajou Dracula Mokushiroku Gaiden, Ganbare! Nippon! Olympics 2000 e 64 Oozumou 2.

**Carregamento dos jogos**
- **X7**: os jogos abrem mais rápido. Num X7, um jogo de 32 MB levou cerca de 10 segundos. O menu original ainda é mais rápido (menos de 4 segundos), e vamos continuar melhorando.
- **X5 e X7**: em alguns cartuchos, parte dos jogos maiores que 8 MB chegava ao lugar errado da memória, e o menu recarregava tudo devagar. Agora ele descobre isso antes e contorna.
- **ED64 Plus, V1 a V3, X5, X7 e SummerCart64**: o menu lê trechos maiores do cartão de cada vez, para esperar menos por ele. Se uma leitura falha, tenta de novo pelo caminho rápido antes de usar o lento.

**Ao abrir o jogo**
- O vídeo é reiniciado antes de cada jogo, para evitar travamentos na abertura de alguns deles.
- Console sem Expansion Pak: Donkey Kong 64, Majora's Mask e Dinosaur Planet avisam antes de abrir, em vez de ficar na tela preta.

---

## Menu — 1.1

- **SummerCart64**: corrigido um caso em que uma falha de leitura do cartão impedia os jogos de abrir.
- **V3 e X7**: o save não depende mais do RESET. Se você desligar depois de salvar, a bateria do cartucho segura o save, e o menu o leva para o cartão quando você liga de novo. Vale para EEPROM, SRAM e FlashRAM.
- **X5 e X7**: corrigido o teste do save, que nunca passava e impedia os saves de serem guardados.
- **O jogo não abriu?** A tela agora diz o motivo e mostra um código.
- **Abre mais rápido**: *Ler ao ligar* agora vem em **Não**. O menu lê o cartão uma vez, guarda a lista de jogos e abre com ela. Quem já tinha escolhido um valor continua com ele. Pôs jogos sem usar a página? *Opções → EverDrive → Ler o cartão de novo*.
- Pôr ou tirar um emulador do cartão também faz o menu ler o cartão de novo.

---

## Menu — 1.0

Primeira versão pública. Reúne tudo o que foi feito nas versões de desenvolvimento, até a 0.2.7.

**O que a 1.0 tem, em resumo**
- **Um arquivo só** para ED64 Plus, EverDrive 64 V1 a V3, X5, X7, PRO e SummerCart64. O menu descobre o cartucho sozinho.
- **6 modos de exibição**: Lista, Capas, Carrossel, Carrossel FX, Vitrine e Faixa.
- **480i e 240p** em qualquer console, NTSC e PAL, com ajustes prontos para TV de tubo, LCD no cabo AV e RGB com escalador.
- **Menu dentro do jogo**: continuar, trapaças, resetar e voltar ao menu.
- **Trapaças**: pacote com até 100 por jogo, e as suas, com códigos do GameShark.
- **Correções** `.ips`, `.aps`, `.bps`, `.ups` e `.xdelta`, e opções próprias de cada jogo.
- **Saves e Controller Pak**: gerenciador, backup, restauração e a versão anterior guardada.
- **Favoritos, recentes, estatísticas, filtro e ordenação.**
- **Vídeo com som, 10 músicas de fundo** e efeitos sonoros.
- **6 idiomas** e assistente de configuração.

---

## Menu — antes da 1.0 (versões 0.x)

As versões de desenvolvimento, da mais nova para a mais antiga.

### 0.2 — Cada jogo e cada cartucho do seu jeito
- **Opções do jogo**: tipo de save, TV, correção, chip (CIC), limpar a memória, e menu e trapaças só para aquele jogo.
- **Correções** `.ips` e `.aps`, depois também `.bps`, `.ups` e `.xdelta`.
- **Jogo modificado** volta a abrir: o menu refaz a conta de verificação.
- **Trapaças criadas por você**, na tela do console.
- **Menu dentro do jogo mais nítido**, com imagem própria, do mesmo tamanho em qualquer jogo.
- **Funções próprias de cada cartucho**: teste do save (X5 e X7), relógio nos jogos (PRO) e RESET reabre o jogo (SummerCart64).
- **Jogos de outros consoles** na lista, com emuladores que você põe no cartão.
- **Abrir o último jogo ao ligar** e **formatar o Controller Pak**.
- **Menu organizado como o do 3DO**, com os mesmos nomes, ordem e grupos.

### 0.1 — Som, vídeo e menu dentro do jogo
- **10 músicas de fundo** e **prévia em vídeo com som**.
- **Filtro** por gênero e país.
- **SummerCart64** entre os cartuchos.
- **Voltar ao menu sem o RESET** e o **menu dentro do jogo**.
- **Trapaças**, num pacote só, reconhecidas pelo código do jogo.
- **Capas desenhadas pelo chip de vídeo** do N64: carrosséis bem mais rápidos.
- **Cartões grandes**: testado com 20 mil jogos com Expansion Pak.
- **Leitura do cartão conferida**: se uma leitura falha, o menu lê de novo e avisa qual arquivo está com defeito.
- **Informações do console** completas e extração da memória para o cartão.

### 0.0 — Do primeiro teste ao menu completo
De 24 a 25 de dezembro de 2026.
- Tela principal no formato do 3DO, com Favoritos, Recentes, Jogos, Estatísticas e Opções.
- Abrir jogos `.z64`, `.v64` e `.n64`, com os saves guardados no cartão.
- Os 6 modos de exibição, a ficha do jogo e as opções completas, em 6 idiomas.
- Gerenciador de saves e do Controller Pak.
- Tela em 640 × 480 e 320 × 240, a opção Ligação, a borda e as cores para cada TV.
- Capas e telas em formato próprio do N64, soltas ou em pacote.
- Data e hora nos cartuchos com relógio.

---

## Página e conversor de PC

### 1.2
- **Renomear** mantém a correção escolhida no menu.

### 1.1
- **Jogos novos aparecem sozinhos**: depois de gravar ou renomear pela página, o menu lê o cartão uma vez.
- As opções seguem o menu 1.1, com *Ler ao ligar* em **Não**.

### 1.0
- **O menu vem deste repositório**: a página baixa sempre a versão atual e confere o arquivo antes de gravar.
- **Escolha do cartucho** e do jeito de instalar: abrir como um jogo ou trocar o menu, sempre com cópia do menu antigo.
- **Cartão novo ou vazio**: a página cria a pasta do menu e grava com o nome certo.
- **Capas, telas e dados** dos jogos buscados no Libretro, e **descrições** em português, inglês e espanhol.
- **Músicas e trapaças** copiadas para o cartão.
- **Renomear os jogos** para o nome oficial, levando junto saves, trapaças, correções, favoritos e imagens.
- **As suas mídias**: imagens e músicas do seu computador, convertidas na hora.
- **Opções do menu** com prévia, em 6 idiomas.
- **Conversor de PC** para quem tem muitas imagens ou vídeos.
