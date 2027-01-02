# 🌐 Preparar o cartão SD pelo navegador — Manual

[← Voltar ao início](../README.pt.md) · [English](SITE.md) · **Português** · [Español](SITE.es.md)

**Este é o jeito recomendado.** Você abre uma página, escolhe o seu cartucho e o seu cartão, e ela copia o menu, as músicas, as trapaças, as capas, as telas e os dados dos seus jogos, já prontos. Não instala nada.

👉 **[https://cyberrep.github.io/n64drive/](https://cyberrep.github.io/n64drive/)**

> Tem vídeos ou muitas imagens suas para converter? Aí é melhor o [conversor de PC](MANUAL.pt.md).

---

## ✅ O que você precisa

- Um **computador** (Windows, Mac ou Linux). Celular e tablet não servem.
- **Chrome, Edge, Brave, Opera ou Vivaldi**. No Firefox e no Safari a página abre, mas só mostra a demonstração: esses navegadores não deixam gravar no cartão.
- O seu **cartão SD**, com os jogos de N64 já dentro (`.z64`, `.v64` ou `.n64`). Um cartão novo, sem jogos, também serve: grave o menu e ponha os jogos depois.
- Internet. O menu e as descrições vêm deste repositório; as capas, as telas e os dados vêm do Libretro.

**Jogos, BIOS e emuladores não são fornecidos.**

> [!CAUTION]
> **Copie o cartão SD inteiro para o computador antes**, com os saves e o menu original. A página guarda uma cópia do menu antigo, mas não dos seus saves.

---

## 🚀 Passo a passo

**Jeito mais fácil:** clique em **Passo a passo**. Ele leva você por todas as etapas na ordem, com **Voltar** e **Avançar** embaixo. As outras caixas continuam ali para ir direto a uma etapa. O botão **Como usar** da própria página mostra um resumo.

<p align="center"><img src="../github/site-1-cartao.png" width="640" alt="A primeira tela"></p>

### 1. Cartucho — qual é o seu e como instalar

Escolha o seu cartucho: **ED64 Plus**, **EverDrive 64 V1 a V3**, **X5 e X7**, **PRO**, **SummerCart64**, **64drive** ou **DreamDrive64**. Depois, como instalar:

| Escolha | O que faz |
|---|---|
| **Abrir como uma ROM** | Põe o `n64drive.z64` no cartão. Você abre pelo menu que já usa, como se fosse um jogo. **Comece por aqui.** |
| **Trocar o menu** | O N64DRIVE abre direto ao ligar. Faça isso só depois de ele abrir bem como uma ROM. |
| **Não copiar o menu** | Só as capas, as telas e os dados dos jogos. |

**DreamDrive64 (beta):** aqui a página mostra os passos para gravar o firmware pelo cabo USB, com os botões para baixar o **NTSC** ou o **PAL**. No cartão ela grava só as capas, as telas, os dados e as opções.

<p align="center"><img src="../github/site-8-dreamdrive64.png" width="640" alt="A tela do DreamDrive64"></p>

### 2. Cartão — escolher o SD

1. Clique em **Cartão** e depois em **Escolher o cartão**.
2. Na janela do navegador, selecione **a unidade do cartão** (por exemplo `E:\`) e confirme.
3. O navegador pergunta se a página pode **ver e editar os arquivos**. Responda **sim**: sem isso ela não consegue gravar.

A página lê o cartão e mostra quantos jogos achou e o que falta. A primeira leitura é a mais demorada.

<p align="center"><img src="../github/site-1b-cartao-lido.png" width="640" alt="Cartão lido"></p>

> Quer só ver como funciona? Clique em **Demonstração**: nada é gravado.

### 3. Jogos — conferir a lista

Mostra cada jogo e o que ele tem: **capa, tela e dados**. A legenda diz de onde vem cada item:

| Legenda | Significa |
|---|---|
| **no cartão** | já está gravado |
| **libretro** | vai ser baixado do Libretro |
| **de outra versão** | não há a dessa versão exata; vai a de outra versão do mesmo jogo |
| **sua** | uma imagem sua |
| **falta** | não foi achada |

Os filtros **Sem capa**, **Sem tela** e **Sem dados** mostram só o que falta. Uma imagem faltou ou veio errada? Abra o jogo e use **Procurar o jogo**, ou ponha uma imagem sua: escolha o arquivo, cole ou arraste.

<p align="center"><img src="../github/site-2-jogos.png" width="640" alt="Lista de jogos"></p>

**Renomear (opcional).** Clique em **Renomear → Conferir os nomes**: a página propõe o nome oficial de cada jogo, para as capas e os dados casarem. Saves, trapaças, correções, favoritos, estatísticas e imagens vão junto. Nada é convertido nem apagado.
- **pelo conteúdo**: o jogo é igual ao da lista oficial, é certeza.
- **pelo código** ou **pelo nome**: só uma parte bate. Confira antes de marcar.

Se o navegador não conseguir renomear, a página oferece um arquivo `.bat` para Windows: ponha na raiz do cartão e clique duas vezes.

### 4. Mídias — o que copiar

- **Menu N64DRIVE** — como instalar, igual à etapa 1.
- **Capas** — a **caixa do jogo** ou um **cartucho** desenhado com a arte da caixa.
- **Telas** — **durante o jogo** ou a **tela de título**.
- **Dados dos jogos** — ano, gênero, desenvolvedora, produtora e jogadores.
- **Copiar as descrições** — o texto de cada jogo, em português, inglês ou espanhol, conforme o idioma escolhido. Francês, italiano e alemão usam o inglês. Tem um `gamelist.xml` seu? Escolha em **Usar as minhas descrições**: ele vale mais.
- **Idioma do menu e dos dados.**
- **Música** e **Trapaças** — copia as músicas do N64DRIVE e o pacote de trapaças. Já vêm em **Sim**.
- **Guardar as imagens** — num pacote `.pak` ou em arquivos soltos.
- **Se já existe no cartão** — **Manter** (só copia o que falta) ou **Substituir** (grava tudo de novo).

<p align="center"><img src="../github/site-3-midias.png" width="640" alt="Mídias"></p>

**Suas próprias mídias.** Em **Suas mídias**, escolha uma pasta do computador com subpastas `covers` (caixas), `carts` (fotos do cartucho) e `screenshots` (telas). Os arquivos têm o nome do jogo e valem mais que os do Libretro. Em **Música**, escolha as suas músicas de fundo (`.mp3`, `.ogg`, `.wav`, `.flac` ou `.m4a`): o menu usa até 30, e cada minuto ocupa 2 MB.

### 5. Opções — ajustar o menu

São as opções do próprio menu do console. Elas vão para o cartão e o console já liga com elas ajustadas. A **Prévia** mostra, de forma aproximada, como o menu vai ficar.

A mais importante é a **Ligação**: diga como o N64 está ligado na TV, e a resolução, a borda e as cores se acertam.

Não quer mexer? Pule este passo: as opções que já estão no cartão ficam como estão.

<p align="center"><img src="../github/site-4-opcoes.png" width="640" alt="Opções do menu"></p>

### 6. Gravar

1. Clique em **Gravar** e confira o **resumo**: o cartucho, o jeito de instalar, quantos arquivos vão e quanto espaço ocupam.
2. Clique em **Começar**. Ao trocar o menu, a página pergunta antes se você já tem o backup.
3. **Deixe a aba aberta até terminar.**
4. Apareceu **"Cartão pronto"**: ejete o cartão com segurança, ponha no cartucho e ligue o console.

No fim, **"O que faltou"** lista os jogos que ficaram sem alguma mídia.

<p align="center"><img src="../github/site-5-gravar.png" width="640" alt="Gravar"></p>

> 💾 **ED64 Plus e EverDrive V1, V2, V2.5 e X5:** depois de salvar no jogo, aperte **RESET** e espere o menu voltar antes de desligar. É aí que o save vai para o cartão. No **V3** e no **X7**, pode desligar: o menu guarda o save quando você liga de novo.

---

## 🔄 Atualizar para uma versão nova do menu

No alto da página aparecem a versão atual do menu e a que está no seu cartão. Escolha o mesmo cartucho e o mesmo jeito de instalar, deixe **Manter** e grave. Ela troca o menu e copia só o que estiver faltando.

## 🎮 Pôr ou tirar jogos depois

Depois de gravar ou renomear pela página, os jogos novos aparecem sozinhos: o menu lê o cartão uma vez ao ligar. Pôs ou tirou jogos sem usar a página? No console, escolha *Opções → EverDrive → Ler o cartão de novo*.

## ↩️ Voltar ao menu antigo

Ao trocar o menu, a página guarda o anterior ao lado do novo: o do fabricante com `.antigo` no fim do nome, ou um N64DRIVE anterior com a versão dele. No computador, apague o menu novo e tire do nome da cópia o que vem depois da terminação original. Por exemplo, `OS64.v64.antigo` volta a ser `OS64.v64`.

---

## 🆕 Cartão novo ou vazio

1. Escolha o seu cartucho com atenção: sem o menu antigo no cartão, a página não tem como saber o modelo.
2. Escolha **Trocar o menu**. Sem outro menu no cartão, não há por onde abrir o `n64drive.z64` como uma ROM.
3. Ao gravar, a página avisa que o menu não foi encontrado. Confira o cartucho e clique em **Copiar mesmo assim**: ela cria a pasta e põe o menu com o nome certo.

<p align="center"><img src="../github/site-7-cartao-novo.png" width="640" alt="O aviso de cartão novo"></p>

Nesse caso não há cópia do menu antigo. Para usar o menu original um dia, copie para o cartão os arquivos do fabricante. No **EverDrive 64 PRO**, o menu original fica no próprio cartucho: basta apagar `ed64/menu.n64`.

---

## ❓ Problemas comuns

| O que acontece | O que fazer |
|---|---|
| "Este navegador não consegue gravar no seu cartão." | Use Chrome, Edge, Brave, Opera ou Vivaldi num computador. |
| O navegador não deixa escolher a unidade | Escolha a unidade do cartão, não uma pasta do sistema (Área de Trabalho, Documentos, Downloads). |
| "Nenhum jogo (.z64, .v64 ou .n64) nesta pasta." | Você escolheu a pasta errada, ou os jogos estão em `.zip`: extraia antes. Num cartão novo, é normal. |
| "Não achei neste cartão o menu do…" | Num cartão novo ou recém-formatado, é normal: veja [Cartão novo ou vazio](#-cartão-novo-ou-vazio). Senão, confira se o cartucho escolhido é o certo. |
| Muitos jogos sem capa | Os nomes não batem com a lista oficial: use **Renomear**. |
| A página avisa que não conseguiu acessar o repositório | Ela ainda grava capas, telas e dados, mas não o menu, as músicas e as trapaças. Tente de novo mais tarde. |
| "Não consegui falar com o libretro." | Confira a internet e abra a página de novo. |
| A gravação parou no meio | Grave de novo com **Manter**: ela copia só o que faltou. |
| A TV não mostra a imagem do menu | No console, aperte **L, R e Z juntos**. |

---

## 🧰 O que a página não faz

- Funcionar no Firefox, no Safari ou no celular.
- Baixar jogos ou vídeos.
- Converter vídeos ou copiar para o cartão. Para isso existe o **[conversor de PC](MANUAL.pt.md)**.
