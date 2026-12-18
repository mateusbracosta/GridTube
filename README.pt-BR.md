# GridTube

[English](README.md) · Português do Brasil

[Versão mais recente](https://github.com/mateusbracosta/GridTube/releases/latest)

Biblioteca de vídeos auto-hospedada para adquirir conteúdo quando há internet e consultar o acervo pela rede local.

## Capturas de tela

![Biblioteca com vídeos adicionados recentemente](docs/screenshots/library.png)

<details>
<summary>Mais capturas</summary>

<img src="docs/screenshots/channel.png" alt="Página do canal com perfil e vídeos" width="900">

<img src="docs/screenshots/channel-playlists.png" alt="Playlists do canal no YouTube" width="900">

<img src="docs/screenshots/player.png" alt="Player local" width="900">

<img src="docs/screenshots/player-settings.png" alt="Menu de configurações do player" width="900">

<img src="docs/screenshots/history.png" alt="Histórico de reprodução agrupado por dia" width="900">

<img src="docs/screenshots/history-paused.png" alt="Histórico pausado" width="900">

<img src="docs/screenshots/history-mobile.png" alt="Histórico no celular" width="390">

<img src="docs/screenshots/statistics.png" alt="Estatísticas e hábitos de visualização" width="900">

<img src="docs/screenshots/settings.png" alt="Configurações de download" width="900">

<img src="docs/screenshots/library-light.png" alt="Biblioteca no modo claro" width="900">

<img src="docs/screenshots/mobile.png" alt="Biblioteca no celular" width="390">

</details>

<details>
<summary>App vazio (primeiro uso)</summary>

<img src="docs/screenshots/empty-library.png" alt="Biblioteca vazia no primeiro uso" width="900">

<img src="docs/screenshots/empty-add-channel.png" alt="Diálogo de adicionar canal" width="900">

<img src="docs/screenshots/empty-download-link.png" alt="Diálogo de baixar link" width="900">

<img src="docs/screenshots/empty-downloads.png" alt="Fila de downloads vazia" width="900">

<img src="docs/screenshots/empty-statistics.png" alt="Estatísticas antes de assistir algo" width="900">

<img src="docs/screenshots/empty-settings-system.png" alt="Configurações do sistema" width="900">

<img src="docs/screenshots/empty-library-light.png" alt="Biblioteca vazia no modo claro" width="900">

<img src="docs/screenshots/empty-mobile.png" alt="Biblioteca vazia no celular" width="390">

</details>

<details>
<summary>Configurações, opções e estatísticas</summary>

<img src="docs/screenshots/config-downloads.png" alt="Configurações de download" width="900">

<img src="docs/screenshots/config-interface.png" alt="Configurações de interface" width="900">

<img src="docs/screenshots/config-system-expanded.png" alt="Configurações do sistema com Limpar dados aberto" width="900">

<img src="docs/screenshots/options-new-playlist.png" alt="Diálogo de nova playlist" width="900">

<img src="docs/screenshots/page-ignored.png" alt="Página Ignorados" width="900">

<img src="docs/screenshots/page-statistics.png" alt="Estatísticas numa instalação limpa" width="900">

<img src="docs/screenshots/page-statistics-light.png" alt="Estatísticas no modo claro" width="900">

<img src="docs/screenshots/config-downloads-light.png" alt="Configurações de download no modo claro" width="900">

<img src="docs/screenshots/mobile-sidebar.png" alt="Barra lateral no celular" width="390">

<img src="docs/screenshots/mobile-settings.png" alt="Configurações no celular" width="390">

</details>

As capturas mostram vídeos públicos do canal [Blender Studio](https://www.youtube.com/@BlenderStudio), salvos numa biblioteca de teste, com a interface em inglês.

Etiquete canais e playlists e filtre a biblioteca por etiqueta. Adicione uma descrição às playlists. O tema escuro é o padrão; o botão de sol/lua na barra superior troca para o modo claro, e a escolha fica salva neste navegador. Em Configurações → Interface, escolha também o tema, cartões compactos/confortáveis e avanço automático da playlist, que para no último vídeo. Os dois temas usam os mesmos tamanhos de botões, campos, títulos e filtros. No celular, o menu lateral escurece o restante da tela e fecha ao tocar fora dele; Estatísticas mostra os períodos em duas colunas.

O endereço padrão é `127.0.0.1:3987`. Para usar na rede local, configure `GRIDTUBE_BIND` com o IP do computador. A autenticação HTTP Basic opcional protege interface, API e mídia: defina uma chave aleatória longa em `GRIDTUBE_API_KEY` no `.env`. O navegador solicitará usuário `gridtube` e senha igual à chave. Fora da rede local, use VPN ou HTTPS por proxy reverso. O proxy deve sobrescrever `X-Forwarded-Proto` e `X-Forwarded-Host` com os valores públicos da requisição.

Sem `GRIDTUBE_API_KEY`, o GridTube só responde a requisições endereçadas a um IP, `localhost`, um nome sem domínio ou um sufixo local (`.local`, `.lan`, `.home.arpa`, `.internal`, `.localhost`). Isso bloqueia DNS rebinding a partir de sites. Se acessar por outro nome, inclua-o em `GRIDTUBE_ALLOWED_HOSTS` (separado por vírgulas; um ponto inicial como `.exemplo.com` libera subdomínios; `*` desativa a verificação). As respostas proíbem incorporação em frames e detecção de tipo MIME. O serviço do Compose remove as capacidades Linux, exceto as de posse e acesso a arquivos, e ativa `no-new-privileges`. Trechos de vídeo (requisições `Range`) são enviados pelo laço de eventos do servidor, então players pausados ou clientes que param de ler não prendem as threads de atendimento.

Clique no logo GridTube para voltar à biblioteca de outra tela. Se já estiver na biblioteca, o clique recarrega a página. O símbolo vermelho de grade e reprodução aparece no app e no favicon do navegador.

Biblioteca, canais, Avulsos, playlists, Assistidos e Ignorados têm as abas **Vídeos**, **Shorts** e **Lives**, com Vídeos como padrão. Canais do YouTube têm também a aba **Playlists**, com as playlists que o canal publicou, capa e quantos vídeos de cada uma já estão salvos. Abra uma para ver só os vídeos salvos dela, **Baixar os que faltam** (abre a seleção já filtrada) ou **Fixar nas playlists**: a playlist passa a aparecer nas playlists do app e recebe sozinha os vídeos dela que forem baixados depois. **Desafixar** remove só a playlist do app; os vídeos continuam na biblioteca. Essa aba não altera as playlists criadas no app. Voltar do player preserva aba, página e filtros. O seletor **Mais recentes primeiro / Mais antigos primeiro** usa a publicação, com fallback à captura, e salva a escolha neste navegador. As abas filtram a exibição sem alterar vínculos de playlists ou arquivos.

Em cada aba há **Todos, Novos, Hoje, Esta semana, Não assistidos e Em andamento**. Os filtros podem ser combinados para refinar o resultado; Todos limpa os demais. Hoje/Esta semana usam a publicação e a data local do navegador, com semana iniciando na segunda-feira. Em andamento reúne downloads aguardando/ativos e vídeos parcialmente assistidos. Todos é o padrão e mantém os assistidos visíveis.

Ações do canal, abas, filtros e seletor de ordem usam controles arredondados e compactos de 28 pixels, cantos consistentes e ícones de traço pequenos, com seleção discreta.

Downloads selecionados aparecem imediatamente como cards no canal e na biblioteca, com título, prévia da capa, estado da fila e progresso medido. Erros aparecem no card e em Downloads, com repetir e lixeira para cancelar. A prévia dos pendentes vem do YouTube quando há internet; vídeos concluídos usam capas locais salvas. Não é inventada porcentagem quando a fase não permite medi-la.

No menu do vídeo, use **Marcar como assistido / Marcar como não assistido**. Concluir a reprodução também marca como assistido. A aba lateral **Assistidos** reúne esses vídeos. O antigo menu Continuar assistindo passou a **Ignorados**: **Ignorar vídeo** oculta um vídeo salvo das listas comuns e sugestões, preservando arquivos, progresso, canal e vínculos com playlists. Em Ignorados, **Voltar à biblioteca** desfaz a ação. Links diretos e exportações continuam disponíveis.

Quando o acompanhamento de um canal baixa automaticamente um vídeo novo, o card mostra **Novo** até você abri-lo. Downloads manuais e vídeos já existentes ficam sem o selo. Abrir remove o selo de forma persistente para esta biblioteca compartilhada, mesmo sem reproduzir. **Duração do selo Novo (dias)** tem padrão **Até abrir o vídeo** (vazio ou 0); um número personalizado faz o selo sumir antes se o prazo vencer. Marcar como assistido também remove Novo.

Em **Configurações → Downloads**, **Shorts** e **Lives** controlam todas as novas capturas: seleção manual, link, nova tentativa e acompanhamento automático. Cada canal pode substituir a escolha global. **Não baixar** bloqueia aquele tipo sem excluir vídeos, legendas, áudios ou progresso já salvos. **Somente Shorts** também bloqueia vídeos comuns e lives. Itens aguardando na fila são conferidos com as preferências atuais antes de iniciar; os bloqueados mostram o motivo e podem ser tentados novamente após alterar a preferência. Transferências já iniciadas não são canceladas à força. As regras de download são independentes das opções de exibição em Interface.

Os dois seletores oferecem **Permitir / Não baixar / Somente**, com o nome do tipo explícito. **Somente Lives** baixa apenas gravações de lives. Se os dois tipos estiverem em Somente, permite a união: Shorts e Lives, sem vídeos comuns.

**Duração máxima do vídeo (minutos)** começa em **Sem limite** (vazio ou 0) e aceita um número inteiro personalizado. O canal pode herdar o teto global ou usar 0 para não limitar. **Excluir automaticamente do disco após (dias)** começa em **Nunca** (vazio ou 0). Um valor personalizado apaga definitivamente bundles vencidos, arquivos auxiliares e seus registros no catálogo, inclusive vídeos ignorados. O prazo começa na conclusão do download; acervos antigos sem esse horário usam a data da captura. A conferência é periódica, em lotes, e respeita arquivos em exportação/preparação para reprodução. Essa configuração é global; atividades e falhas aparecem em Sistema.

O teto de duração também filtra o catálogo de seleção do canal, suas contagens e Selecionar todos os resultados. Com teto ativo, candidatos sem duração confirmada ficam fora até ser possível confirmá-la. Vídeos já salvos continuam acessíveis. Os campos de download têm controles alinhados; explicações adicionais podem ser abertas em Ajuda sobre downloads.

Em **Configurações → Interface**, **Nunca exibir Shorts** e **Nunca exibir lives** ocultam suas abas e conteúdos na biblioteca, canais, playlists, Avulsos, Assistidos, Ignorados e sugestões. As escolhas são salvas neste navegador e não afetam downloads ou arquivos. As filas de downloads e removidos continuam visíveis para gerenciamento.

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
- **Estatísticas** na barra lateral separa o tempo de exibição real e a quantidade distinta de vídeos assistidos hoje, nesta semana, neste mês e no total, incluindo quantos chegaram ao fim. Um bloco **Equivalente a 1×** estima quanto tempo o mesmo conteúdo levaria na velocidade normal e mostra o tempo economizado (ou o tempo extra em velocidades abaixo de 1×). A métrica atual de tempo real continua independente da velocidade. Abaixo de um minuto, o tempo aparece em segundos em vez de mostrar zero minuto. Um vídeo entra na contagem após 30 segundos de reprodução ou ao terminar; a conclusão é registrada quando o player chega ao fim. Os dados são incluídos no backup do catálogo.

Em canais locais, escolha **Ícone e cor** ao criar ou editar. Nas playlists criadas no app, use **Personalizar** no cabeçalho para mudar nome, etiquetas, descrição, ícone e cor. As etiquetas filtram os vídeos da biblioteca; a descrição aparece abaixo do título da playlist. O nome também atualiza a pasta e o manifesto exportado da playlist, sem mover as pastas dos vídeos. As escolhas aparecem na barra lateral e nos cabeçalhos e são incluídas no backup do catálogo.

Clique com o botão direito no vídeo e escolha **Selecionar vídeo**, ou use o menu de três pontos, para começar a selecionar itens. A barra e as caixas de seleção aparecem depois do primeiro item marcado e somem ao desmarcar o último ou limpar a seleção. **Selecionar esta página** marca os itens visíveis; a seleção é mantida ao trocar de página. Shift + clique seleciona um intervalo na página atual. Trocar de coleção ou busca limpa a seleção. **Excluir selecionados** oferece manter os arquivos ou apagá-los do disco.

Use **Editar canal → Excluir canal e vídeos** para remover um canal. Nas playlists, **Excluir playlist e vídeos** fica no cabeçalho. A confirmação inclui todos os itens da coleção, de todas as páginas, e avisa sobre vídeos compartilhados com outras playlists. Excluir os vídeos de uma playlist afeta os mesmos vídeos na biblioteca inteira. Mantendo os arquivos, os vídeos ficam em **Removidos**; depois de excluir um canal, os vídeos restaurados ficam em **Avulsos**. Downloads em andamento são interrompidos antes de apagar seus arquivos. A coleção excluída não é preservada.

Os perfis de canais priorizam o idioma escolhido no app e a preferência regional do navegador. Na primeira visita, a interface usa um idioma compatível do navegador; uma escolha de idioma já salva tem prioridade. Ao abrir um canal, o app consulta o perfil no idioma escolhido se essa versão ainda não estiver salva. As versões ficam disponíveis offline, sem uma sobrescrever a outra ao trocar de idioma. O YouTube pode devolver o texto original quando não houver tradução. Nomes e descrições personalizados permanecem como foram escritos.

Em **Organizar vídeo**, as listas de canais e playlists incluem **Criar novo canal…** e **Criar nova playlist…**. Salvar o formulário de criação move ou adiciona o vídeo automaticamente. Ações de exclusão usam vermelho e lixeira; confirmações para apagar do disco têm botão vermelho preenchido.

Em **Downloads**, links avulsos exibem o título assim que o YouTube o disponibiliza. Enquanto o nome estiver indisponível, a fila exibe o identificador do vídeo. A porcentagem acompanha a fase atual. A transferência de vídeo e áudio usa os bytes baixados, e a montagem usa a posição processada que o FFmpeg informa. A interface marca estimativas e usa uma barra indeterminada quando a etapa não tem uma medida de progresso.

Use **Cancelar** para tirar um item da fila ou interromper um download e sua montagem. O item em andamento mostra **Cancelando…** enquanto encerra o processo e limpa os temporários. Uma consulta de rede em curso pode precisar terminar antes do cancelamento ser concluído. Use **Remover tentativa** para limpar uma falha da lista. Você pode adicionar o vídeo novamente depois.

Em **Organizar vídeo → Excluir vídeo**, escolha **Remover da biblioteca** para manter os arquivos e restaurar o vídeo depois em **Removidos**. **Excluir também do disco** apaga a pasta daquele vídeo e seus arquivos auxiliares. Para excluir no disco, o Docker precisa de acesso de escrita à montagem do acervo.

### Modo de download

- **Resolução máxima** vale para os dois modos. Pode ser definida globalmente, por canal ou por vídeo. Alterar apenas a resolução mantém o modo herdado. **Melhor disponível (sem limite)** remove o teto de resolução. Alguns vídeos não têm todas as resoluções no YouTube; um vídeo longo pode ter 360p e 720p, mas não 480p. O GridTube não troca por outra sozinho: o vídeo fica na fila aguardando você escolher. Ao colar um link, a lista mostra somente o que aquele vídeo oferece. Ao marcar vídeos de um canal, o GridTube consulta até 20 deles e lista somente as resoluções que todos têm, além de **Melhor disponível**. Nos dois formulários, se faltar a sua resolução padrão, o botão de baixar fica bloqueado até você escolher. Use **Escolher resolução** no vídeo que aguarda, **Escolher para todos**, ou marque vários e use **Alterar resolução**.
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

### Acessar o acervo pelo Nextcloud

Aponte o armazenamento externo local do Nextcloud para a subpasta `library/` do acervo e dê à montagem o nome **Videos**. Downloads em andamento e cache ficam em `work/`, fora dessa montagem. Para baixar uma cópia pelo Nextcloud, basta baixar o arquivo ou a pasta desejada.

A mesma conferência mede cada arquivo salvo e aponta os que têm áudio ou imagem terminando antes do fim do vídeo, o que acontece quando um download é interrompido. Esse vídeo mostra um aviso no player com **Baixar de novo**: a cópia atual continua tocando até a nova ser publicada e depois é substituída na mesma pasta. Downloads novos já são conferidos ao terminar: uma faixa que acaba antes é baixada de novo (até três vezes), e uma captura que continua curta falha em vez de ser salva. Quando o próprio YouTube sempre entrega a faixa mais curta, a cópia é mantida e o player avisa.

Depois de excluir um vídeo ou mover sua pasta pelo Nextcloud, abra **Configurações → Sistema → Conferir arquivos do acervo** no GridTube. Para mover entre canais que já têm pasta no acervo, mova a pasta inteira do vídeo, mantendo `[ID]` no nome e o arquivo `video.json` junto da mídia. Mover só o MP4 ou WebM para fora da pasta original fará o vídeo aparecer em **Removidos**.

O GridTube atualiza os caminhos e as playlists após reconhecer uma movimentação. Quando a mídia desaparece, guarda o progresso e as associações em **Removidos**. Para recuperar, devolva o arquivo à pasta original e confira o acervo novamente, ou use **Baixar novamente**. A conferência atualiza o catálogo sem apagar arquivos no HD.

## Levar para um ambiente off-grid

Com o serviço parado, copie `data/` e a pasta do acervo para restaurar o estado completo. Guarde também `compose.yaml` e a imagem do app. No novo host, ajuste `GRIDTUBE_ARCHIVE_PATH` para apontar para a cópia do acervo. Depois de construir para a arquitetura do outro host, exporte e importe a imagem conforme abaixo.

~~~sh
docker save -o gridtube-image.tar gridtube:0.7.52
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

Em **Limpar dados do app**, digite `RESET` para apagar os dados do app e manter `library/`. Para apagar também os vídeos e os arquivos auxiliares dessa biblioteca, marque a caixa de exclusão no HD e digite `RESET MEDIA`. A restauração e a limpeza entram em vigor na reinicialização do serviço.

- **Hábitos**, nas Estatísticas, mostra a sequência atual e a maior sequência de dias com reprodução, a média assistida de cada vídeo, quando você assiste (por hora e dia da semana), os canais mais assistidos e os vídeos a que você voltou em mais de um dia. Horário e canais contam a partir da versão que os introduziu; dias anteriores só entram nas sequências e nos totais.

Ao marcar vídeos de um canal, o seletor de resolução da seleção só aparece quando é preciso escolher, isto é, quando algum vídeo marcado não tem a resolução do canal. Enquanto os vídeos são verificados, aparecem só uma barra de andamento e uma mensagem curta. Caso contrário vale o padrão do canal e o botão de baixar já fica liberado.
