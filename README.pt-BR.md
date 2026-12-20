# GridTube

[English](README.md) · Português do Brasil

[Versão mais recente](https://github.com/mateusbracosta/GridTube/releases/latest)

Biblioteca de vídeos auto-hospedada para adquirir conteúdo quando há internet e consultar o acervo pela rede local.

## Capturas de tela

![Biblioteca com vídeos adicionados recentemente](docs/screenshots/library.png)

![Player com a lista A seguir](docs/screenshots/player.png)

![Estatísticas e hábitos de visualização](docs/screenshots/statistics.png)

<details>
<summary>Modo claro</summary>

<img src="docs/screenshots/light/library.png" alt="Biblioteca com vídeos adicionados recentemente (modo claro)" width="900">

<img src="docs/screenshots/light/library-empty.png" alt="Biblioteca vazia no primeiro uso (modo claro)" width="900">

<img src="docs/screenshots/light/player.png" alt="Player com a lista A seguir (modo claro)" width="900">

<img src="docs/screenshots/light/player-theater.png" alt="Player no modo cinema (modo claro)" width="900">

<img src="docs/screenshots/light/player-settings-menu.png" alt="Menu de configurações do player (modo claro)" width="420">

<img src="docs/screenshots/light/statistics.png" alt="Estatísticas e hábitos de visualização (modo claro)" width="900">

<img src="docs/screenshots/light/statistics-empty.png" alt="Estatísticas antes de assistir algo (modo claro)" width="900">

<img src="docs/screenshots/light/watched-history.png" alt="Histórico de reprodução agrupado por dia (modo claro)" width="900">

<img src="docs/screenshots/light/watched-history-empty.png" alt="Histórico vazio (modo claro)" width="900">

<img src="docs/screenshots/light/ignored-empty.png" alt="Página Ignorados (modo claro)" width="900">

<img src="docs/screenshots/light/unfiled-empty.png" alt="Página Avulsos (modo claro)" width="900">

<img src="docs/screenshots/light/downloads-queue.png" alt="Fila de downloads em andamento (modo claro)" width="900">

<img src="docs/screenshots/light/downloads-empty.png" alt="Fila de downloads vazia (modo claro)" width="900">

<img src="docs/screenshots/light/add-channel.png" alt="Adicionar canal com as preferências do canal (modo claro)" width="900">

<img src="docs/screenshots/light/add-channel-catalog.png" alt="Escolha de vídeos no catálogo do canal (modo claro)" width="900">

<img src="docs/screenshots/light/settings-downloads.png" alt="Configurações de download (modo claro)" width="900">

<img src="docs/screenshots/light/settings-interface.png" alt="Configurações de interface (modo claro)" width="900">

<img src="docs/screenshots/light/settings-system.png" alt="Configurações do sistema: backups (modo claro)" width="440"> <img src="docs/screenshots/light/settings-system-more.png" alt="Configurações do sistema: backups, importação do Takeout, conferência do acervo e yt-dlp (modo claro)" width="440">

<img src="docs/screenshots/light/language-menu.png" alt="Menu de idioma da interface (modo claro)" width="420">

</details>

<details>
<summary>Modo escuro</summary>

<img src="docs/screenshots/dark/library.png" alt="Biblioteca com vídeos adicionados recentemente (modo escuro)" width="900">

<img src="docs/screenshots/dark/library-unwatched.png" alt="Biblioteca antes de assistir algo (modo escuro)" width="900">

<img src="docs/screenshots/dark/library-empty.png" alt="Biblioteca vazia no primeiro uso (modo escuro)" width="900">

<img src="docs/screenshots/dark/channel.png" alt="Página do canal com banner, perfil e vídeos (modo escuro)" width="900">

<img src="docs/screenshots/dark/player.png" alt="Player com a lista A seguir (modo escuro)" width="900">

<img src="docs/screenshots/dark/player-theater.png" alt="Player no modo cinema (modo escuro)" width="900">

<img src="docs/screenshots/dark/player-settings-menu.png" alt="Menu de configurações do player (modo escuro)" width="420">

<img src="docs/screenshots/dark/statistics.png" alt="Estatísticas e hábitos de visualização (modo escuro)" width="900">

<img src="docs/screenshots/dark/statistics-empty.png" alt="Estatísticas antes de assistir algo (modo escuro)" width="900">

<img src="docs/screenshots/dark/watched-history.png" alt="Histórico de reprodução agrupado por dia (modo escuro)" width="900">

<img src="docs/screenshots/dark/watched-history-empty.png" alt="Histórico vazio (modo escuro)" width="900">

<img src="docs/screenshots/dark/ignored-empty.png" alt="Página Ignorados (modo escuro)" width="900">

<img src="docs/screenshots/dark/unfiled-empty.png" alt="Página Avulsos (modo escuro)" width="900">

<img src="docs/screenshots/dark/downloads-queue.png" alt="Fila de downloads em andamento (modo escuro)" width="900">

<img src="docs/screenshots/dark/downloads-empty.png" alt="Fila de downloads vazia (modo escuro)" width="900">

<img src="docs/screenshots/dark/add-channel-catalog.png" alt="Escolha de vídeos no catálogo do canal (modo escuro)" width="900">

<img src="docs/screenshots/dark/add-channel-checking-resolutions.png" alt="Verificação das resoluções dos vídeos marcados (modo escuro)" width="900">

<img src="docs/screenshots/dark/settings-downloads.png" alt="Configurações de download (modo escuro)" width="900">

<img src="docs/screenshots/dark/settings-interface.png" alt="Configurações de interface (modo escuro)" width="900">

<img src="docs/screenshots/dark/settings-system.png" alt="Configurações do sistema: backups (modo escuro)" width="440"> <img src="docs/screenshots/dark/settings-system-more.png" alt="Configurações do sistema: backups, importação do Takeout, conferência do acervo e yt-dlp (modo escuro)" width="440">

<img src="docs/screenshots/dark/language-menu.png" alt="Menu de idioma da interface (modo escuro)" width="420">

</details>

<details>
<summary>Celular e outros diálogos</summary>

<img src="docs/screenshots/mobile-library.png" alt="Biblioteca no celular" width="390">

<img src="docs/screenshots/empty-mobile.png" alt="Biblioteca vazia no celular" width="390">

<img src="docs/screenshots/mobile-sidebar.png" alt="Barra lateral no celular" width="390">

<img src="docs/screenshots/mobile-settings.png" alt="Configurações no celular" width="390">

<img src="docs/screenshots/mobile-settings-system.png" alt="Configurações do sistema no celular" width="390">

<img src="docs/screenshots/mobile-statistics.png" alt="Estatísticas no celular" width="390">

<img src="docs/screenshots/options-new-playlist.png" alt="Diálogo de nova playlist" width="900">

<img src="docs/screenshots/page-watched-marked.png" alt="Vídeos marcados como assistidos" width="900">

</details>

As capturas mostram vídeos públicos de gameplay salvos numa biblioteca de teste.

## Rodar no Docker

Com Git, Docker Engine e Compose instalados, clone o repositório e inicie o GridTube.

~~~sh
git clone https://github.com/mateusbracosta/GridTube.git
cd GridTube
docker compose up -d --build
~~~

Abra [GridTube](http://localhost:3987). A porta é publicada no loopback por padrão. Para servir outros aparelhos da sua rede de confiança, configure `GRIDTUBE_BIND` com o IP LAN do host. O app é de uso local e esta versão opera sem contas de usuário.

### Escolher o HD e a pasta dos vídeos

Antes de iniciar o GridTube, crie um arquivo `.env` ao lado do `compose.yaml`. Escolha a linha do seu sistema e substitua o endereço pela pasta no computador que roda o Docker.

~~~dotenv
# Windows
GRIDTUBE_ARCHIVE_PATH="D:/Geral/GridTube/Videos"
# Linux ou Orange Pi (use esta linha no Linux)
# GRIDTUBE_ARCHIVE_PATH=/mnt/hd/GridTube/Videos
~~~

Os vídeos ficam em `library/` dentro da pasta escolhida. Downloads em andamento e cache ficam em `work/`, no mesmo HD. O caminho padrão do acervo é `./archive`. Para migrar um acervo existente, rode `docker compose stop`, copie o conteúdo da pasta atual do acervo para a nova, ajuste o `.env` e rode `docker compose up -d --wait`.

### Orange Pi e outros servidores ARM64

Use o mesmo comando do Compose numa instalação Linux de 64 bits com Docker. Na Orange Pi Zero 3, confira se `uname -m` retorna `aarch64`. A placa pode servir a biblioteca pela rede local. Quem decodifica o vídeo é o navegador, e a compatibilidade depende dos codecs que o aparelho usado para assistir suporta.

Se o espaço for limitado, defina `GRIDTUBE_PLAYBACK_CACHE_MIB=512` no `.env`. O padrão é 4096 MiB. Esse cache guarda as variantes temporárias de reprodução com áudio alternativo. A variante sendo preparada fica disponível mesmo quando supera o limite. Os arquivos originais ficam na biblioteca. Um disco USB para o acervo libera espaço no cartão do sistema.

## Atualizar a instalação

Depois de atualizar o código, execute na mesma pasta:

~~~sh
docker compose up -d --build --wait
~~~

O Compose recria o container quando a configuração ou a imagem muda. A biblioteca fica na pasta do acervo. O banco e as configurações da aplicação ficam em `data/`.

## Uso

- **Adicionar canal** consulta vídeos, Shorts e transmissões arquivadas. Em **Filtrar por playlist**, abra uma playlist do YouTube e selecione vídeos dela. **Carregar mais** e **Carregar todos** ampliam a lista. **Selecionar todos os resultados** cobre o filtro atual inteiro, inclusive itens ainda fora da lista visível. A seleção continua ao trocar de filtro ou playlist. **Título deve conter** define uma regra do canal, usada tanto na escolha manual quanto no acompanhamento automático. Os títulos são comparados sem distinção de caixa ou acentos.
- **Áudio e legendas preferidos** aceitam qualquer idioma que o YouTube ofereça (cerca de cem), com os nomes no idioma da interface; Português (Brasil) e inglês deixaram de ser as únicas opções. Se o vídeo não tiver o idioma, o áudio usa o original e a legenda é tentada de novo ou aparece como aviso.
- **Preferências globais** são o padrão. Em cada canal, escolha modo de download, limite de resolução, políticas de Shorts/Lives, áudio e legendas. As políticas valem para todas as novas capturas, inclusive seleção manual e links. Ao ativar acompanhamento, a primeira consulta registra a referência sem enfileirar o histórico. O acompanhamento consulta até 30 itens recentes de cada aba por ciclo, a cada 15 minutos.
- **Baixar por link** oferece **Vídeo** ou **Playlist**. Em **Playlist**, **Conferir playlist** lista todos os vídeos e marca quais já estão na biblioteca, na fila, em **Removidos** ou faltam; o botão seguinte baixa só os que faltam para **Avulsos** (ou o canal escolhido) e cria uma playlist do GridTube com todos eles. Repetir com o mesmo link atualiza essa playlist em vez de criar outra, e a página da playlist oferece **Baixar novos da playlist**. Mixes do YouTube (links que começam com `RD`) não têm fim e são recusadas.
- **Baixar por link** pode guardar em um canal ou em **Avulsos**. Em **Opções para este vídeo**, escolha modo de download, limite de resolução, áudio e legendas. Os campos deixados em **Usar padrão** herdam as preferências do canal ou os padrões globais. Em **Downloads**, use **Editar opções e tentar novamente** para ajustar uma tentativa que falhou. **Tentar novamente** reutiliza as escolhas individuais já feitas. Abra o menu de organização de um vídeo para mover a pasta para outro canal, criar um canal local e já mover o vídeo, ou criar/adicionar a uma playlist. Uma playlist aponta para o vídeo da biblioteca, com uma única cópia física.
- O seletor de **idioma**, na barra superior, troca a interface naquele navegador entre português do Brasil, inglês, espanhol, alemão, francês, italiano, russo, japonês, coreano e chinês simplificado. Textos ausentes numa tradução aparecem em inglês. O player local oferece legendas, capítulos quando disponíveis e retomada de posição. O YouTube pode recusar por um tempo legendas traduzidas automaticamente (HTTP 429); o player marca a faixa com erro e o GridTube pede a legenda de novo sozinho após cerca de 15 minutos, 1 hora, 6 horas e 24 horas, mostrando a próxima tentativa. Você também pode tentar na hora.
- No player, clique na imagem do vídeo para pausar ou continuar. A engrenagem abre um menu no estilo do YouTube: cada linha mostra ícone, nome e valor atual (**Modo cinema**, **Faixa de áudio**, **Legendas/CC**, **Velocidade da reprodução**, **Qualidade**, **Baixar outros idiomas** e **Atalhos do teclado**), e as linhas com › abrem um submenu com marcação da opção ativa e botão de voltar. A faixa salva aparece como **Original**; faixas adicionais baixadas mostram o idioma correspondente. A barra ocupa toda a largura do vídeo, com barra de progresso fina que engrossa ao passar o ponteiro e mostra o trecho carregado: reproduzir/pausar, volume (o controle deslizante se expande ao passar o ponteiro) e duração à esquerda, em pílulas translúcidas; legendas, configurações, modo cinema e tela cheia à direita, todos em botões de ícone do mesmo tamanho. Em playlists, um interruptor de reprodução automática aparece na barra. Em telas de celular, o modo cinema fica oculto. Um selo compacto fica junto à engrenagem e mostra 4K, 2K, FHD ou HD quando os metadados confirmam a resolução; vídeos SD não recebem selo. A barra some durante reprodução sem interação e volta ao mover o ponteiro ou pausar. A velocidade vai de 0,25× a 2× e fica salva neste navegador. Atalhos: Espaço/K (reproduzir/pausar), setas (5 s), J/L (10 s), Shift+< / Shift+> (velocidade), R (1×), M (mudo), F (tela cheia), T (cinema) e C (legendas). Use o menu de configurações para escolher faixas salvas ou buscar outras faixas enquanto estiver online.
- **Assistidos** abre no **Histórico**: cada vídeo reproduzido, agrupado por dia com o mais recente primeiro, com o tempo assistido, a marca de concluído e quantas vezes você voltou a ele. Cada entrada guarda a própria cópia do título e do canal, então permanece no histórico mesmo depois de você apagar o vídeo. Remova uma entrada com o botão ✕, use **Limpar histórico** para apagar tudo ou **Pausar histórico** para parar de registrar novas reproduções. Limpar ou pausar nunca altera as Estatísticas, os vídeos nem as marcações de assistido. As outras abas da página listam os vídeos marcados como assistidos.
- A chave de **Reprodução automática** na barra do player, como a do YouTube, inicia o próximo vídeo sugerido ao fim do atual: o seguinte da playlist quando o vídeo foi aberto por uma playlist; fora disso, o próximo do mesmo canal e depois o resto da biblioteca. A escolha fica salva neste navegador.

O banner da tela inicial abre no vídeo em que você parou, com o progresso guardado, então Reproduzir volta direto para onde você deixou; sem nenhum vídeo nessa situação, ele mostra o mais recente adicionado.
- **Estatísticas** na barra lateral separa o tempo de exibição real e a quantidade distinta de vídeos assistidos hoje, nesta semana, neste mês e no total, incluindo quantos chegaram ao fim. Um bloco **Equivalente a 1×** estima quanto tempo o mesmo conteúdo levaria na velocidade normal e mostra o tempo economizado (ou o tempo extra em velocidades abaixo de 1×). A métrica atual de tempo real continua independente da velocidade. Abaixo de um minuto, o tempo aparece em segundos em vez de mostrar zero minuto. Um vídeo entra na contagem após 30 segundos de reprodução ou ao terminar; a conclusão é registrada quando o player chega ao fim. Os dados são incluídos no backup do catálogo. O bloco **Acervo**, no topo, conta os vídeos salvos (com Shorts e lives), canais e playlists, a duração total e quantos foram assistidos, e mostra o espaço ocupado pela pasta do acervo e o espaço livre no disco, na unidade que couber (KB, MB, GB ou TB). O tamanho é medido de novo a cada poucos minutos.
- **Ordem dos vídeos**: **Mais recentes primeiro / Mais antigos primeiro** usa a data de publicação (ou a de captura). Em playlists e canais, arrastar fica sempre liberado: solte um vídeo sobre outro para colocá-lo antes ou depois dele. No celular ou pelo teclado, abra o **⋯** do vídeo e use **Para o início**, **Subir**, **Descer** ou **Para o fim**. O primeiro movimento parte da ordem que está na tela (recentes ou antigos), salva a arrumação e troca para **Ordem manual**, que passa a aparecer no menu. Escolher Mais recentes ou Mais antigos mostra aquela ordem de novo e guarda a arrumação para quando você voltar à Ordem manual; mover um vídeo a partir de recentes ou antigos recomeça a arrumação daquela ordem. Essas páginas carregam mais vídeos conforme você desce, sem botões de página, então dá para arrastar qualquer vídeo carregado para qualquer posição. A arrumação fica no catálogo (e no backup), então abre igual em todos os dispositivos. Vídeos adicionados depois entram após os já arrumados. Vídeos privados, excluídos ou só para membros das playlists do YouTube ficam de fora em vez de falhar na fila. O arquivo `.m3u8` de uma playlist arrumada à mão segue a mesma ordem.

Em canais locais, escolha **Ícone e cor** ao criar ou editar. Nas playlists criadas no app, use **Personalizar** no cabeçalho para mudar nome, etiquetas, descrição, ícone e cor. As etiquetas filtram os vídeos da biblioteca; a descrição aparece abaixo do título da playlist. O nome também atualiza a pasta e o manifesto exportado da playlist, sem mover as pastas dos vídeos. As escolhas aparecem na barra lateral e nos cabeçalhos e são incluídas no backup do catálogo.

Arraste um canal ou uma playlist na barra lateral para colocá-lo onde quiser; os demais mantêm o lugar. Um canal ou playlist ainda não arrumado continua em ordem alfabética, e um novo entra nessa mesma ordem; depois do primeiro arrasto naquela lista, um canal ou playlist novo passa a entrar no fim da arrumação. A ordem é mantida em qualquer dispositivo.

Clique com o botão direito no vídeo e escolha **Selecionar vídeo**, ou use o menu de três pontos, para começar a selecionar itens. A barra e as caixas de seleção aparecem depois do primeiro item marcado e somem ao desmarcar o último ou limpar a seleção. **Selecionar esta página** marca os itens visíveis; a seleção é mantida ao trocar de página. Shift + clique seleciona um intervalo na página atual. Trocar de coleção ou busca limpa a seleção. **Mover** manda todos os vídeos selecionados para um canal (ou Avulsos) de uma vez, criando um canal novo na hora se você escolher. **Adicionar** coloca todos os vídeos selecionados numa playlist, nova ou existente. **Excluir selecionados** oferece manter os arquivos ou apagá-los do disco.

Use **Editar canal → Excluir canal e vídeos** para remover um canal. Nas playlists, **Excluir playlist** fica no cabeçalho, com **Excluir só a playlist (manter os vídeos)**, que deixa cada vídeo no canal dele, na biblioteca e no disco. A confirmação inclui todos os itens da coleção, de todas as páginas, e avisa sobre vídeos compartilhados com outras playlists. Excluir os vídeos de uma playlist afeta os mesmos vídeos na biblioteca inteira. Mantendo os arquivos, os vídeos ficam em **Removidos**; depois de excluir um canal, os vídeos restaurados ficam em **Avulsos**. Downloads em andamento são interrompidos antes de apagar seus arquivos. A coleção excluída não é preservada.

Os perfis de canais priorizam o idioma escolhido no app e a preferência regional do navegador. Na primeira visita, a interface usa um idioma compatível do navegador; uma escolha de idioma já salva tem prioridade. Ao abrir um canal, o app consulta o perfil no idioma escolhido se essa versão ainda não estiver salva. As versões ficam disponíveis offline, sem uma sobrescrever a outra ao trocar de idioma. O YouTube pode devolver o texto original quando não houver tradução. Nomes e descrições personalizados permanecem como foram escritos.

Em **Organizar vídeo**, as listas de canais e playlists incluem **Criar novo canal…** e **Criar nova playlist…**. Salvar o formulário de criação move ou adiciona o vídeo automaticamente. Ações de exclusão usam vermelho e lixeira; confirmações para apagar do disco têm botão vermelho preenchido.

Em **Downloads**, links avulsos exibem o título assim que o YouTube o disponibiliza. Enquanto o nome estiver indisponível, a fila exibe o identificador do vídeo. A porcentagem acompanha a fase atual. A transferência de vídeo e áudio usa os bytes baixados, e a montagem usa a posição processada que o FFmpeg informa. A interface marca estimativas e usa uma barra indeterminada quando a etapa não tem uma medida de progresso.

Use **Cancelar** para tirar um item da fila ou interromper um download e sua montagem. O item em andamento mostra **Cancelando…** enquanto encerra o processo e limpa os temporários. Uma consulta de rede em curso pode precisar terminar antes do cancelamento ser concluído. Use **Remover tentativa** para limpar uma falha da lista. Você pode adicionar o vídeo novamente depois.

Em **Organizar vídeo → Excluir vídeo**, escolha **Remover da biblioteca** para manter os arquivos e restaurar o vídeo depois em **Removidos**. **Excluir também do disco** apaga a pasta daquele vídeo e seus arquivos auxiliares. Para excluir no disco, o Docker precisa de acesso de escrita à montagem do acervo.

### Modo de download

- **Resolução máxima** vale para os dois modos. Pode ser definida globalmente, por canal ou por vídeo. Alterar apenas a resolução mantém o modo herdado. **Melhor disponível (sem limite)** remove o teto de resolução. Alguns vídeos não têm todas as resoluções no YouTube; um vídeo longo pode ter 360p e 720p, mas não 480p. Por padrão o GridTube não troca por outra sozinho: o vídeo fica na fila aguardando você escolher. Em **Configurações → Downloads → Quando faltar a resolução** dá para usar a mais próxima abaixo ou acima em todos os downloads; cada formulário de download pode escolher outra opção só para aquele download. Ao colar um link, a lista mostra somente o que aquele vídeo oferece. Ao marcar vídeos de um canal, o GridTube consulta até 20 deles e lista somente as resoluções que todos têm, além de **Melhor disponível**. Nos dois formulários, se faltar a sua resolução padrão, o botão de baixar fica bloqueado até você escolher. Use **Escolher resolução** no vídeo que aguarda, **Escolher para todos**, ou marque vários e use **Alterar resolução**.
- **Compacto** é o padrão. Dentro do limite configurado, o app encontra a melhor resolução e taxa de quadros disponíveis e prioriza o menor tamanho estimado entre as variantes comparáveis.
- **Qualidade original** seleciona a maior resolução e taxa de quadros dentro do mesmo limite e segue a preferência de qualidade da origem nos formatos equivalentes. O app copia a imagem e o áudio fornecidos pelo YouTube em ambos os modos. A imagem corresponde à versão publicada na plataforma.

A partir da 0.7.17, o limite também é respeitado em Qualidade original. Para baixar sem teto de resolução, escolha **Melhor disponível (sem limite)**. As escolhas são aplicadas às próximas capturas; os arquivos já salvos permanecem como foram baixados.

## Assistir

Cada vídeo abre em uma página com endereço próprio, player, canal, data, descrição e sugestões do acervo. **Voltar** recupera a seção anterior quando você veio pela interface. O **Modo cinema** amplia o player e compacta a barra lateral em ícones no desktop. O logo abre a Biblioteca. A escolha fica neste navegador.

Use **Abrir no YouTube** na página do vídeo ou no menu de três pontos do cartão para consultar a publicação na origem.

Na engrenagem da barra inferior, escolha a **Velocidade da reprodução** (0,25× a 2×), a **Faixa de áudio** e as **Legendas/CC**, ou abra **Baixar outros idiomas**. **Esc** volta de um submenu ao menu principal e, no menu principal, fecha as configurações. Os ícones de modo cinema e tela cheia ficam ao lado da engrenagem. A barra some durante reprodução sem interação e reaparece ao mover o ponteiro ou pausar. A velocidade fica salva neste navegador. Com foco fora dos campos e botões, **K** ou **Espaço** pausa e retoma; **←/→** voltam ou avançam 5 segundos, **J/L** 10 segundos, **Shift+< / Shift+>** diminuem ou aumentam a velocidade e **R** volta a 1×. **M** alterna som, **F** alterna tela cheia e **C** alterna legenda.

## Áudio, dublagem e legendas

Na engrenagem **Configurações do player**, dentro do vídeo, abra **Baixar outros idiomas** e use **Buscar mais idiomas** para ver as faixas disponíveis na origem e baixar áudios ou legendas adicionais. Depois de salvas, os submenus **Faixa de áudio** e **Legendas/CC** alternam entre as opções locais. Se uma legenda falhar, o vídeo permanece disponível e a faixa pode ser tentada novamente. A dublagem depende das faixas que o YouTube oferece.

A lixeira ao lado de uma faixa adicional, nesses submenus, apaga seu arquivo do HD. Ao lado de uma tentativa com erro, a lixeira limpa a tentativa. O áudio que faz parte do arquivo de vídeo continua disponível.

O player centraliza as legendas na parte inferior. Os arquivos de legenda exportados preservam o posicionamento de origem.

Canais conectados ao YouTube têm foto, capa e descrição armazenadas localmente. Em vídeos avulsos, o player usa o nome e a foto do canal obtidos pelo identificador oficial da origem. Para ligar um canal criado no app a uma origem, informe o link em **Editar canal**.

Consulte a [arquitetura e operação](ARQUITETURA.md) para ver fluxos, persistência, rotas e recuperação.

## Arquivos e Jellyfin

~~~text
archive/
  library/
    Avulsos/
      Título [ID de origem]/
        Título.webm
        Título.pt-BR.vtt
        Título.en.m4a
        Título-thumb.jpg
        video.json
    Nome do canal [ID local]/
      Título [ID de origem]/
        Título.mp4
  work/
data/
  library.sqlite
~~~

Cada captura publica um MP4 ou WebM com os fluxos baixados da origem. `video.json` registra o modo, os codecs e a resolução. Miniatura e legendas acompanham o vídeo quando disponíveis. A reprodução direta depende do suporte ao formato no navegador ou cliente Jellyfin. O nome da pasta do canal é definido na criação e permanece estável quando o nome exibido é editado. Os arquivos temporários ficam em `archive/work`, fora da biblioteca.

O GridTube salva a miniatura do YouTube localmente quando disponível. Se a capa original estiver indisponível, usa uma imagem gerada do vídeo. A posição assistida aparece na barra do cartão e é usada para retomar a reprodução.

Para levar só a mídia, copie `library/` dentro da pasta do acervo ou as pastas desejadas. Para usar com Jellyfin, monte essa `library/` em modo somente leitura e aponte uma biblioteca do tipo **Vídeos domésticos e fotos** para esse caminho. O app e o Jellyfin mantêm catálogos independentes, incluindo playlists e progresso. Faça o rescan do Jellyfin depois de mover arquivos.

Cada playlist tem um `playlist.m3u8` em UTF-8 na pasta `Playlists/` do acervo. Copie `library/` e `Playlists/` juntas para manter os caminhos relativos. Para levar só uma playlist, use **Exportar playlist em ZIP** no cabeçalho dela. O ZIP inclui a lista, os vídeos e os arquivos auxiliares disponíveis, com caminhos relativos à pasta extraída.

[Jellyfin e visualização por pastas](https://jellyfin.org/posts/jellyfin-release-12.0/) · [MP4 e convenções de arquivos auxiliares](https://jellyfin.org/docs/general/server/media/music-videos/)

### Acessar o acervo por outros programas

O acervo é uma pasta comum, então um gerenciador de arquivos, um compartilhamento de rede ou um serviço de sincronização de arquivos pode abri-lo. Compartilhe só a subpasta `library/`: downloads em andamento e cache ficam em `work/`, fora dela. Cópias dos vídeos podem ser tiradas direto de lá.

A mesma conferência confirma que cada vídeo salvo está completo: o arquivo é legível, imagem e som foram juntados, e nenhum dos dois termina antes do fim do vídeo (download interrompido). A conferência roda em segundo plano e mostra quantos vídeos já conferiu e a porcentagem; continua mesmo se você sair da página. Com **Baixar de novo os vídeos com defeito** marcado (o padrão), cada vídeo com defeito volta para a fila assim que é encontrado; a cópia atual continua tocando até a nova ser publicada e depois é substituída na mesma pasta. Sem essa opção, o vídeo mostra um aviso no player com **Baixar de novo**. Downloads novos já são conferidos ao terminar: uma faixa que acaba antes é baixada de novo (até três vezes), e uma captura que continua curta falha em vez de ser salva. Quando o próprio YouTube sempre entrega a faixa mais curta, a cópia é mantida e o player avisa.

Depois de excluir um vídeo ou mover sua pasta fora do GridTube, abra **Configurações → Sistema → Conferir arquivos do acervo** no GridTube. Para mover entre canais que já têm pasta no acervo, mova a pasta inteira do vídeo, mantendo `[ID]` no nome e o arquivo `video.json` junto da mídia. Mover só o MP4 ou WebM para fora da pasta original fará o vídeo aparecer em **Removidos**.

O GridTube atualiza os caminhos e as playlists após reconhecer uma movimentação. Quando a mídia desaparece, guarda o progresso e as associações em **Removidos**. Para recuperar, devolva o arquivo à pasta original e confira o acervo novamente, ou use **Baixar novamente**. A conferência atualiza o catálogo sem apagar arquivos no HD.

## Levar para um ambiente off-grid

Com o serviço parado, copie `data/` e a pasta do acervo para restaurar o estado completo. Guarde também `compose.yaml` e a imagem do app. No novo host, ajuste `GRIDTUBE_ARCHIVE_PATH` para apontar para a cópia do acervo. Depois de construir para a arquitetura do outro host, exporte e importe a imagem conforme abaixo.

~~~sh
docker save -o gridtube-image.tar gridtube:0.7.62
docker load -i gridtube-image.tar
docker compose up -d --no-build --pull never
~~~

A interface, a busca, a organização e o player usam recursos locais. A leitura de um catálogo remoto, o acompanhamento de canais e a captura usam internet.

## Manutenção do yt-dlp

Em **Configurações → Sistema**, use **Atualizar yt-dlp** para consultar a versão estável do PyPI. O GridTube testa a instalação e mostra a versão pronta. No Docker, **Reiniciar e aplicar** ativa a versão baixada. O reinício interrompe a reprodução e a fila retoma os trabalhos pendentes. A atualização fica no volume `data/`. Consulte o **Registro de atividade** para ver resultados e falhas recentes.

Cada imagem do GridTube inclui as dependências Python diretas fixadas nas versões estáveis mais recentes do PyPI conferidas para aquela atualização do app. Assim, a imagem instalada é reproduzível sem carregar dependências desatualizadas; o yt-dlp também pode ser atualizado entre versões do app em **Configurações → Sistema**.

## Backup, restauração e limpeza

Em **Configurações → Sistema**, exporte `gridtube-backup.jsonl` para levar os canais, playlists, catálogo, fila, progresso e preferências. **Restaurar backup** abre a seleção do arquivo. Depois de escolhido, o GridTube valida o backup, aplica os dados ao reiniciar e verifica a integridade do banco e os registros restaurados. A tela informa **Backup restaurado e verificado** quando a conferência termina.

Para migrar, copie a pasta do acervo para o novo host antes de restaurar. Vídeos com arquivos ausentes ficam em **Removidos** e podem ser restaurados depois de copiar os arquivos.

Marque **Baixar de novo os vídeos que não estiverem no acervo** antes de restaurar para colocar na fila, assim que a restauração for aplicada, todos os vídeos cujo arquivo sumiu.

**Backup completo com vídeos** grava o catálogo e uma cópia de toda a pasta `library/` em `Backups/<data e hora>/`, ao lado do acervo (defina `GRIDTUBE_BACKUP_DIR` para usar outra pasta, por exemplo um segundo HD montado no container). Pode levar muito tempo e precisa de tanto espaço livre quanto o acervo; o GridTube confere o espaço antes, mostra o andamento e permite cancelar. Os downloads continuam enquanto isso; vídeos salvos depois do início não entram nesse backup. Um backup completo listado na mesma tela pode ser restaurado: o GridTube copia os vídeos de volta para o acervo, pulando os arquivos que já estão lá, valida o catálogo e então restaura como descrito acima. Apagar um backup completo remove só a pasta desse backup.

### Importar do YouTube

Em **Configurações → Sistema → Importar do YouTube**, escolha o export do [Google Takeout](https://takeout.google.com) com os dados do YouTube: o `.zip`, ou os arquivos `inscrições.csv`, os `.csv` das playlists e o histórico em `.json` ou `.html`. Para o arquivo ficar pequeno, deixe de fora do export os vídeos enviados por você. O GridTube mostra o que encontrou e quanto já está no acervo, e você escolhe:

- As **inscrições** viram canais sem baixar o catálogo antigo; com o download automático ligado, os vídeos novos são salvos conforme forem publicados.
- Cada **playlist** marcada, inclusive Assistir mais tarde, vira uma playlist do GridTube. Os vídeos que já estão no acervo entram nela e os que faltam vão para a fila.
- O **histórico** pode marcar esses vídeos como assistidos e, se você quiser, colocar na fila os que faltam. O histórico costuma ter milhares de vídeos.

Importar o mesmo export de novo pula os canais e playlists que já existem.

### Controlar a fila de downloads inteira

A página **Downloads** tem botões que agem sobre toda a fila de uma vez. **Pausar fila** para os downloads: o vídeo em andamento volta para a fila, e nada começa até **Retomar fila**. A pausa continua depois de reiniciar. **Tentar de novo os que falharam** põe de volta na fila todos os downloads que falharam; vídeos que aguardam resolução continuam esperando sua escolha (use **Escolher para todos**). **Cancelar tudo** tira todos os downloads da fila, inclusive os que falharam; vídeos que já estão na biblioteca continuam lá.

Downloads com falha mostram o motivo com nome e o que fazer, como **Erro 403 (acesso negado)**, que costuma ser passageiro, **Tempo limite**, **Erro 429 (muitas solicitações)**, a **verificação anti-robô** do YouTube, ou vídeo privado, removido, só para membros ou bloqueado na região. Passe o mouse sobre a mensagem para ver o texto original; o registro de atividade mostra os dois.

### Canais de vídeos avulsos e a barra lateral

Um vídeo baixado sozinho, por link ou por playlist, fica em **Avulsos** enquanto o canal dele não estiver na barra lateral. Quando o canal está na barra lateral, esses vídeos aparecem só na página dele (os arquivos continuam onde estão); ocultar ou excluir o canal os traz de volta para Avulsos. O player sempre mostra o canal do YouTube do vídeo com nome, foto e descrição. Ao clicar no canal, a página dele abre como a de qualquer outro, com banner e os vídeos avulsos que estão no acervo. Esse canal fica fora da barra lateral até você adicioná-lo. Uma playlist baixada por link passa a ser do canal assim que o canal a lista, então não aparece duas vezes: fixá-la reaproveita a mesma playlist, e uma cópia fixada antes é juntada a ela quando o GridTube inicia. Em **Editar canal**, cada canal tem **Exibir na barra de canais**, para colocá-lo lá ou tirar qualquer canal dela. Adicionar o mesmo canal depois por **Adicionar canal** reaproveita esse canal e o mostra na barra.

Todo formulário de download (link, playlist, seleção de canal, **Editar opções e tentar novamente**) tem **Quando faltar a resolução**, que começa na preferência global e pode ser trocado só para aquele download. A fila descobre quais vídeos não têm a resolução enquanto baixa e aplica essa escolha.

Para trocar um vídeo salvo por outra cópia, por exemplo em outra resolução, abra o menu **⋯** dele e escolha **Baixar de novo com outras opções**. A cópia atual continua no acervo até a nova ficar pronta; se o novo download falhar, a cópia atual é mantida.

Em **Limpar dados do app**, digite `RESET` para apagar os dados do app e manter `library/`. Para apagar também os vídeos e os arquivos auxiliares dessa biblioteca, marque a caixa de exclusão no HD e digite `RESET MEDIA`. A restauração e a limpeza entram em vigor na reinicialização do serviço.

- **Hábitos**, nas Estatísticas, mostra a sequência atual e a maior sequência de dias com reprodução, a média assistida de cada vídeo, quando você assiste (por hora e dia da semana), os canais mais assistidos e os vídeos a que você voltou em mais de um dia. Horário e canais contam a partir da versão que os introduziu; dias anteriores só entram nas sequências e nos totais.

Ao marcar vídeos de um canal, o seletor de resolução da seleção só aparece quando é preciso escolher, isto é, quando algum vídeo marcado não tem a resolução do canal. Enquanto os vídeos são verificados, aparecem só uma barra de andamento e uma mensagem curta. Caso contrário vale o padrão do canal e o botão de baixar já fica liberado.
