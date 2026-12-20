const translations = {
  library: ["Biblioteca","Library"],
  statistics: ["Estatísticas","Statistics"],
  watchTime: ["Tempo de exibição","Watch time"],
  normalSpeedTime: ["Equivalente a 1×","At 1× speed"],
  timeSaved: ["economizados","saved"],
  timeExtra: ["a mais","extra"],
  timeNoDifference: ["Sem diferença de tempo","No time difference"],
  videosWatched: ["Vídeos assistidos","Videos watched"],
  today: ["HOJE","TODAY"],
  thisWeek: ["ESTA SEMANA","THIS WEEK"],
  thisMonth: ["ESTE MÊS","THIS MONTH"],
  allTime: ["TODO O PERÍODO","ALL TIME"],
  videoSingular: ["vídeo","video"],
  videoPlural: ["vídeos","videos"],
  completionSingular: ["completo","completed"],
  completionPlural: ["completos","completed"],
  resume: ["Continuar assistindo","Continue watching"],
  inbox: ["Avulsos","Unfiled"],
  downloads: ["Downloads","Downloads"],
  progressPrepare: ["Preparando download","Preparing download"],
  progressVideo: ["Baixando vídeo","Downloading video"],
  progressAudio: ["Baixando áudio","Downloading audio"],
  progressMux: ["Juntando vídeo e áudio","Joining video and audio"],
  progressThumbnail: ["Gerando miniatura","Generating thumbnail"],
  progressPublish: ["Salvando na biblioteca","Saving to library"],
  progressEstimate: ["estimado","estimated"],
  channels: ["Canais","Channels"],
  playlists: ["Playlists","Playlists"],
  collectionAppearance: ["Ícone e cor","Icon and color"],
  collectionColor: ["Cor do ícone","Icon color"],
  customizeCollection: ["Personalizar","Customize"],
  invalid_appearance: ["Escolha um ícone e uma cor válidos.","Choose a valid icon and color."],
  invalid_channel: ["Selecione um canal válido.","Select a valid channel."],
  iconFolder: ["Pasta","Folder"],
  iconList: ["Lista","List"],
  iconBook: ["Livro","Book"],
  iconFilm: ["Filmes","Movies"],
  iconMusic: ["Música","Music"],
  iconGamepad: ["Jogos","Games"],
  iconStar: ["Favoritos","Favorites"],
  iconCompass: ["Bússola","Compass"],
  iconTools: ["Ferramentas","Tools"],
  settings: ["Configurações","Settings"],
  system: ["Sistema","System"],
  exportPlaylist: ["Exportar playlist em ZIP","Export playlist as ZIP"],
  playlist_export_busy: ["Este vídeo está em uma exportação. Tente novamente quando ela terminar.","This video is part of an export. Try again when it finishes."],
  playback_busy: ["Uma faixa de áudio está sendo preparada. Tente novamente quando ela terminar.","An audio track is being prepared. Try again when it finishes."],
  playlist_media_missing: ["Um arquivo da playlist está ausente no acervo.","A playlist file is missing from the archive."],
  playlist_write_failed: ["Não foi possível salvar uma playlist no HD.","Could not save a playlist to disk."],
  publish_incomplete: ["A gravação no acervo foi interrompida. Tente baixar novamente.","Saving to the archive was interrupted. Try downloading again."],
  libraryCheck: ["Conferir arquivos do acervo","Check archive files"],
  libraryCheckHelp: ["Confere se os arquivos do acervo estão no lugar e se cada vídeo baixado está completo: arquivo legível, imagem e áudio juntos e do começo ao fim. Use também depois de mover ou excluir vídeos fora do GridTube, por exemplo pelo gerenciador de arquivos.", "Checks that the archive files are in place and that every downloaded video is complete: a readable file, with picture and sound joined and running to the end. Also use it after moving or deleting videos outside GridTube, for example in a file manager."],
  libraryCheckEmpty: ["Nenhuma mudança detectada.","No changes detected."],
  libraryMoved: ["movidos","moved"],
  libraryMissing: ["em Removidos","moved to Removed"],
  libraryRestored: ["restaurados","restored"],
  libraryAmbiguous: ["com destinos duplicados","with duplicate destinations"],
  libraryRepair: ["Baixar de novo os vídeos com defeito (a cópia atual fica até a nova ficar pronta)", "Download damaged videos again (the current copy stays until the new one is ready)"],
  libraryRepairing: ["sendo baixados de novo", "being downloaded again"],
  libraryChecking: ["Procurando arquivos movidos ou ausentes…", "Looking for moved or missing files…"],
  libraryIncomplete: ["com defeito (arquivo ilegível, sem imagem ou som, ou incompleto)", "damaged (unreadable, missing picture or sound, or incomplete)"],
  library_reconciled: ["Catálogo atualizado após conferência do acervo","Catalog updated after checking archive files"],
  library_check_failed: ["Não foi possível conferir o acervo. Verifique se o HD está acessível.","Could not check the archive. Make sure the drive is accessible."],
  external_media_missing: ["O arquivo sumiu do acervo. Devolva-o à pasta original ou baixe novamente.","The file is missing. Return it to its original folder or download it again."],
  external_media_returned: ["O arquivo está de volta no acervo. Use Restaurar à biblioteca.","The file is back in the archive. Use Restore to library."],
  downloadAgain: ["Baixar novamente","Download again"],
  backupTitle: ["Backup e restauração","Backup and restore"],
  backupHelp: ["Exporta o catálogo, as playlists, o progresso e as configurações. Para levar os vídeos, copie a pasta do acervo.","Exports the catalog, playlists, progress and settings. Copy the archive folder to bring the videos."],
  exportBackup: ["Exportar backup","Export backup"],
  importBackup: ["Arquivo de backup do GridTube","GridTube backup file"],
  backupRestoreHelp: ["Clique em Restaurar backup e escolha o arquivo. O GridTube valida, restaura, reinicia e verifica os dados restaurados.","Click Restore backup and choose a file. GridTube validates, restores, restarts and checks the restored data."],
  backupValidating: ["Validando o arquivo de backup…","Validating the backup file…"],
  backupRestoring: ["Backup validado. Preparando a restauração…","Backup validated. Preparing to restore…"],
  backupVerifying: ["Verificando os dados restaurados…","Checking restored data…"],
  restoreBackup: ["Restaurar backup","Restore backup"],
  restoreWarning: ["Restaurar substitui o catálogo, as playlists, o progresso e as configurações atuais. Os dados são aplicados ao reiniciar o GridTube.","Restoring replaces the current catalog, playlists, progress and settings. Data is applied when GridTube restarts."],
  backupMissingFiles: ["vídeos com arquivo ausente ficarão em Removidos","videos with missing files will go to Removed"],
  backup_invalid: ["O arquivo não é um backup válido do GridTube.","This is not a valid GridTube backup."],
  backup_preview_missing: ["Selecione o arquivo de backup novamente.","Select the backup file again."],
  backup_restored: ["Backup restaurado e verificado.","Backup restored and verified."],
  backup_restore_failed: ["A restauração não foi concluída. Consulte o registro de atividade.","Restore did not complete. Check the activity log."],
  backup_verification_failed: ["Os dados restaurados não passaram na verificação.","Restored data did not pass verification."],
  backup_result_unknown: ["Não foi possível confirmar a restauração. Consulte o registro de atividade e confira se o GridTube reiniciou.","Could not confirm the restore. Check the activity log and whether GridTube restarted."],
  resetTitle: ["Limpar dados do app","Clear app data"],
  resetHelp: ["Limpa catálogo, fila, progresso e preferências. Marque a opção abaixo para apagar também os vídeos do acervo.","Clears the catalog, queue, progress and settings. Select the option below to also delete the archived videos."],
  resetDisk: ["Apagar vídeos e arquivos auxiliares do HD","Delete videos and their sidecar files from disk"],
  resetConfirmInput: ["Digite para confirmar","Type to confirm"],
  reset_confirmation_invalid: ["Confira o texto da confirmação.","Check the confirmation text."],
  maintenance_pending: ["Uma operação aguarda o reinício do GridTube.","An operation is waiting for GridTube to restart."],
  maintenanceManual: ["Reinicie o GridTube para aplicar a operação.","Restart GridTube to apply the operation."],
  maintenance_failed: ["A operação de Sistema não terminou. Veja o registro de atividade.","The system operation did not finish. Check the activity log."],
  data_reset: ["Dados do app limpos.","App data cleared."],
  activeVersion: ["Versão em uso","Active version"],
  bundledVersion: ["Versão da imagem","Bundled version"],
  updateDependency: ["Atualizar yt-dlp","Update yt-dlp"],
  dependencyHelp: ["Consulta a versão estável no PyPI. A atualização fica no volume de dados e entra em uso ao reiniciar o GridTube.","Checks the stable release on PyPI. The update is stored in the data volume and takes effect after GridTube restarts."],
  dependencyChecking: ["Consultando e preparando a atualização…","Checking for and preparing the update…"],
  dependencyReady: ["Versão pronta para ativar","Version ready to activate"],
  dependency_staged: ["Atualização preparada","Update staged"],
  dependency_current: ["O yt-dlp está atualizado.","yt-dlp is up to date."],
  dependency_failed: ["Falha ao atualizar o yt-dlp. A versão em uso foi preservada.","Could not update yt-dlp. The active version was preserved."],
  dependency_load_failed: ["Falha ao carregar a atualização do yt-dlp. O GridTube está usando a versão da imagem.","Could not load the yt-dlp update. GridTube is using the bundled version."],
  dependency_busy: ["Já há uma atualização em andamento.","An update is already running."],
  restartDependency: ["Reiniciar e aplicar","Restart and apply"],
  restartConfirm: ["Reiniciar o GridTube agora? A reprodução será interrompida e a fila volta ao subir.","Restart GridTube now? Playback will stop and the queue will resume when it comes back."],
  restarting: ["Aguardando o GridTube voltar…","Waiting for GridTube to come back…"],
  restartPending: ["Reinicie o serviço para aplicar a atualização.","Restart the service to apply the update."],
  restart_unavailable: ["Não foi possível iniciar o reinício pelo app.","Could not start a restart from the app."],
  systemUnavailable: ["Não foi possível consultar o estado do sistema.","Could not load system status."],
  activityLog: ["Registro de atividade","Activity log"],
  noActivity: ["Nenhum evento registrado.","No events recorded yet."],
  catalog_failed: ["Falha ao consultar o catálogo","Could not check the catalog"],
  download_failed: ["Falha no download","Download failed"],
  media_incomplete: ["O áudio ou o vídeo baixado terminou antes do fim. Tente baixar de novo.","The downloaded audio or video ended early. Try downloading it again."],
  mediaIncompleteNotice: ["Este arquivo está incompleto: o áudio ou o vídeo termina antes do fim.","This file is incomplete: the audio or video ends early."],
  mediaShortSource: ["No YouTube, o áudio ou o vídeo deste vídeo é mais curto que ele; a cópia salva é igual à de lá.","On YouTube, this video's audio or picture is shorter than the video itself; the saved copy matches it."],
  redownload: ["Baixar de novo","Download again"],
  redownloadQueued: ["Baixando de novo; a cópia atual continua até a nova ficar pronta.","Downloading again; the current copy stays until the new one is ready."],
  download_completed: ["Vídeo salvo","Video saved"],
  quality_unavailable: ["Resolução pedida indisponível no YouTube; salva a maior abaixo dela","Requested resolution unavailable on YouTube; saved the highest below it"],
  removed: ["Removidos","Removed"],
  removeVideo: ["Excluir vídeo","Remove video"],
  deleteChannel: ["Excluir canal e vídeos","Delete channel and videos"],
  deletePlaylist: ["Excluir playlist","Delete playlist"],
  selectVideo: ["Selecionar vídeo","Select video"],
  deselectVideo: ["Desmarcar vídeo","Deselect video"],
  moreOptions: ["Mais opções","More options"],
  selectPage: ["Selecionar esta página","Select this page"],
  deleteSelected: ["Excluir selecionados","Delete selected"],
  selectedVideos: ["vídeos selecionados","videos selected"],
  selectedVideoOne: ["vídeo selecionado","video selected"],
  collectionDeleteHelp: ["A coleção e todos os seus vídeos serão removidos da biblioteca, incluindo itens de outras páginas e da fila. Você escolhe abaixo se os arquivos também serão apagados do disco.","The collection and all its videos will be removed from the library, including other pages and queued items. Choose below whether to also erase the files from disk."],
  sharedDeleteHelp: ["A exclusão afeta os vídeos na biblioteca inteira, mesmo quando aparecem em outras playlists. Playlists não possuem cópias separadas.","Deletion affects the videos throughout the library, including other playlists. Playlists do not hold separate copies."],
  sharedVideos: ["Vídeos presentes em outras playlists","Videos present in other playlists"],
  keepCollectionFiles: ["Excluir coleção e manter arquivos","Delete collection and keep files"],
  deleteCollectionFiles: ["Excluir coleção e apagar arquivos","Delete collection and erase files"],
  collectionKeepHelp: ["Mantendo os arquivos, os vídeos ficam em Removidos. Ao excluir um canal, os vídeos restaurados ficam em Avulsos. A coleção excluída não é restaurada junto.","When keeping files, videos stay in Removed. After deleting a channel, restored videos appear in Unfiled. The deleted collection is not restored with them."],
  deletingVideos: ["Excluindo os itens…","Deleting items…"],
  cancellingForDelete: ["Interrompendo os downloads selecionados antes de excluir…","Stopping selected downloads before deleting…"],
  collection_changed: ["O conteúdo da coleção mudou. Feche esta janela e confira a exclusão novamente.","The collection contents changed. Close this window and review deletion again."],
  collection_busy: ["Um vídeo está sendo publicado ou movido. Aguarde a conclusão e tente novamente.","A video is being saved or moved. Wait for it to finish and try again."],
  keepMedia: ["Remover da biblioteca","Remove from library"],
  deleteMedia: ["Excluir também do disco","Also delete from disk"],
  removeVideoNote: ["Remover da biblioteca mantém a pasta e permite restaurar o vídeo em Removidos. Excluir do disco apaga o vídeo e seus arquivos auxiliares.","Removing from the library keeps the folder and lets you restore the video from Removed. Deleting from disk erases the video and its sidecar files."],
  deleteMediaNote: ["Esta ação apaga o vídeo e seus arquivos auxiliares do disco.","This deletes the video and its sidecar files from disk."],
  restoreVideo: ["Restaurar à biblioteca","Restore to library"],
  delete_disk_failed: ["A exclusão no disco não terminou. Confira as permissões da pasta e tente novamente em Removidos.","Disk deletion did not finish. Check folder permissions and try again from Removed."],
  restore_media_missing: ["O arquivo do vídeo não está na pasta original.","The video file is missing from its original folder."],
  restore_removed_first: ["Este vídeo está em Removidos. Restaure-o por lá.","This video is in Removed. Restore it from there."],
  addChannel: ["Adicionar canal","Add channel"],
  localChannel: ["Criar canal local","Create local channel"],
  addLink: ["Baixar por link","Download link"],
  linkKind: ["O que baixar","What to download"],
  linkVideo: ["Vídeo","Video"],
  linkPlaylist: ["Playlist","Playlist"],
  linkVideoNote: ["Baixa só o vídeo do link, mesmo que ele esteja numa playlist.","Downloads only the linked video, even when it is part of a playlist."],
  linkPlaylistNote: ["Baixa os vídeos da playlist que ainda não estão na biblioteca e cria uma playlist com todos eles.","Downloads the playlist's videos that are not in the library yet and makes a playlist with all of them."],
  checkPlaylist: ["Conferir playlist","Check playlist"],
  downloadPlaylistMissing: ["Baixar {count} que faltam","Download {count} missing"],
  createPlaylist: ["Criar playlist","Create playlist"],
  updatePlaylist: ["Atualizar playlist","Update playlist"],
  playlistSummary: ["{total} vídeos · {present} já na biblioteca · {missing} a baixar","{total} videos · {present} already in the library · {missing} to download"],
  playlistRemovedCount: ["{count} em Removidos não serão baixados","{count} in Removed will not be downloaded"],
  playlistLinked: ["Já está no GridTube como “{name}”; ela será atualizada.","Already in GridTube as “{name}”; it will be updated."],
  playlistStateReady: ["Na biblioteca","In the library"],
  playlistStateQueued: ["Na fila","Queued"],
  playlistStateRemoved: ["Em Removidos","In Removed"],
  playlistStateMissing: ["Não baixado","Not downloaded"],
  playlistCreated: ["Playlist “{name}” criada","Playlist “{name}” created"],
  playlistUpdated: ["Playlist “{name}” atualizada","Playlist “{name}” updated"],
  playlistNothingMissing: ["nada faltando","nothing missing"],
  syncYoutubePlaylist: ["Baixar novos da playlist","Download new playlist videos"],
  invalid_playlist: ["Informe o link de uma playlist do YouTube (com list=).","Enter a YouTube playlist link (with list=)."],
  playlist_mix: ["Mixes do YouTube são geradas sem fim e não podem ser baixadas como playlist.","YouTube mixes are generated endlessly and cannot be downloaded as a playlist."],
  playlist_unavailable: ["Não foi possível ler a playlist. Ela pode ser privada ou ter sido removida.","Could not read the playlist. It may be private or removed."],
  addPlaylist: ["Nova playlist","New playlist"],
  createChannelOption: ["+ Criar novo canal…","+ Create a new channel…"],
  createPlaylistOption: ["+ Criar nova playlist…","+ Create a new playlist…"],
  choosePlaylist: ["Escolha uma playlist","Choose a playlist"],
  search: ["Buscar na biblioteca","Search your library"],
  title: ["Seu acervo de vídeos","Your video archive"],
  intro: ["Guarde vídeos para assistir pela rede local, mesmo sem internet.","Save videos to watch on your local network, even without internet access."],
  recent: ["Adicionados recentemente","Recently added"],
  nothing: ["Ainda não há vídeos nesta seção.","There are no videos in this section yet."],
  noJobs: ["A fila está vazia.","The queue is empty."],
  url: ["Link do YouTube","YouTube link"],
  channelUrl: ["Link do canal no YouTube","YouTube channel link"],
  channelOrganization: ["Organização","Organization"],
  channelOrganizationHelp: ["O nome e as etiquetas ajudam a identificar e filtrar este canal no GridTube.","The name and tags help identify and filter this channel in GridTube."],
  channelSource: ["Origem e acompanhamento","Source and monitoring"],
  channelSourceHelp: ["O link define o canal consultado. O acompanhamento adiciona novos envios à fila; a primeira consulta não enfileira o catálogo antigo.","This link defines the channel to scan. Monitoring adds new uploads to the queue; its first check does not queue the existing catalog."],
  channelPresentation: ["Apresentação","Presentation"],
  channelPresentationHelp: ["A descrição aparece na página do canal e não afeta downloads.","The description appears on the channel page and does not affect downloads."],
  channelAppearanceHelp: ["Muda somente o ícone e a cor exibidos no GridTube.","Changes only the icon and color shown in GridTube."],
  channelDownloadSection: ["Regras de download","Download rules"],
  channelDownloadHelp: ["Aplicam-se a novas capturas deste canal. As preferências substituem o padrão global; as regras de Shorts e Lives também limitam seleções manuais. Arquivos existentes não são alterados.","These apply to new captures from this channel. Preferences override global defaults; Shorts and Live stream rules also limit manual selections. Existing files are unchanged."],
  channelNameHelp: ["Nome mostrado para este canal no GridTube.","Name shown for this channel in GridTube."],
  tags: ["Etiquetas (separadas por vírgula)","Tags (comma-separated)"],
  tagsPlaceholder: ["ex.: ciência, música","e.g. science, music"],
  tagsHelp: ["Servem para organizar e filtrar canais. Não mudam downloads nem arquivos.","Used to organize and filter channels. They do not change downloads or files."],
  channelDescriptionHelp: ["Texto exibido na página do canal. Não interfere nos downloads.","Text shown on the channel page. It does not affect downloads."],
  titleFilterHelp: ["Só inclui vídeos cujo título contenha este trecho. Vale para a seleção manual e o acompanhamento automático; não altera arquivos já salvos.","Only includes videos whose titles contain this text. Applies to manual selections and monitoring; saved files are unchanged."],
  playlistName: ["Nome da playlist","Playlist name"],
  playlistNameHelp: ["Altera o nome no GridTube e na pasta de playlist exportada. Os vídeos e suas pastas não são movidos.","Changes the name in GridTube and the exported playlist folder. Videos and their folders are not moved."],
  playlistOrganization: ["Organização","Organization"],
  playlistOrganizationHelp: ["Use etiquetas para classificar playlists e encontrá-las no feed.","Use tags to categorize playlists and filter the feed."],
  playlistTags: ["Etiquetas (separadas por vírgula)","Tags (comma-separated)"],
  playlistTagsPlaceholder: ["ex.: estudo, Minecraft","e.g. learning, Minecraft"],
  playlistTagsHelp: ["Organizam e filtram o feed; não alteram downloads nem arquivos.","Organize and filter the feed; they do not affect downloads or files."],
  playlistPresentation: ["Apresentação","Presentation"],
  playlistDescription: ["Descrição da playlist","Playlist description"],
  playlistDescriptionHelp: ["Uma nota sobre o conteúdo da playlist. Não interfere nos vídeos nem nos downloads.","A note about this playlist's contents. It does not affect videos or downloads."],
  playlistAppearanceHelp: ["Muda somente o ícone e a cor exibidos no GridTube.","Changes only the icon and color shown in GridTube."],
  allCollectionTags: ["Todas as etiquetas","All tags"],
  channelTagGroup: ["Canais","Channels"],
  playlistTagGroup: ["Playlists","Playlists"],
  startScan: ["Ver catálogo","Load catalog"],
  name: ["Nome","Name"],
  browse: ["Selecionar vídeos","Select videos"],
  youtubePlaylists: ["Playlists","Playlists"],
  allChannelPlaylists: ["Todas as playlists","All playlists"],
  findingPlaylists: ["Buscando as playlists do canal no YouTube…","Finding this channel's playlists on YouTube…"],
  noChannelPlaylists: ["Este canal não tem playlists públicas no YouTube.","This channel has no public playlists on YouTube."],
  channelPlaylistsFailed: ["Não foi possível listar as playlists do canal.","Could not list this channel's playlists."],
  refreshPlaylists: ["Atualizar playlists","Refresh playlists"],
  countingVideos: ["Contando vídeos…","Counting videos…"],
  savedOfTotal: ["{saved} de {total} salvos","{saved} of {total} saved"],
  pinPlaylist: ["Fixar nas playlists","Pin to playlists"],
  unpinPlaylist: ["Desafixar","Unpin"],
  pinnedPlaylist: ["Fixada","Pinned"],
  pinnedNote: ["Fixada nas playlists do app. Vídeos novos desta playlist entram nela sozinhos.","Pinned to the app's playlists. New videos from this playlist join it automatically."],
  playlistPinned: ["Playlist fixada","Playlist pinned"],
  playlistUnpinned: ["Playlist desafixada. Os vídeos continuam na biblioteca.","Playlist unpinned. The videos stay in the library."],
  downloadMissing: ["Baixar os que faltam","Download the missing ones"],
  noSavedInPlaylist: ["Nenhum vídeo desta playlist foi baixado ainda.","No video from this playlist has been downloaded yet."],
  fromYoutubePlaylist: ["Playlist do YouTube · {channel}","YouTube playlist · {channel}"],
  channel_without_source: ["Este canal não está ligado ao YouTube.","This channel is not linked to YouTube."],
  lightTheme: ["Modo claro","Light mode"],
  collectionTagFilter: ["Filtrar por etiqueta de coleção","Filter by collection tag"],
  themeLabel: ["Tema","Theme"],
  themeDark: ["Escuro","Dark"],
  themeLight: ["Claro","Light"],
  cardDensity: ["Densidade dos cartões","Card density"],
  densityComfortable: ["Confortável","Comfortable"],
  densityCompact: ["Compacta","Compact"],
  secondsShort: ["s","sec"],
  hoursShort: ["h","hr"],
  keySpace: ["Espaço","Space"],
  darkTheme: ["Modo escuro","Dark mode"],
  scanSearch: ["Buscar no catálogo do canal","Search this channel's catalog"],
  all: ["Todos","All"],
  videos: ["Vídeos","Videos"],
  shorts: ["Shorts","Shorts"],
  scanning: ["Buscando catálogo… Já é possível selecionar resultados.","Loading the catalog… Select results as they appear."],
  emptyCatalog: ["Nenhum resultado.","No results."],
  selection: ["selecionados","selected"],
  saved: ["Já na biblioteca ou fila","In library or queue"],
  refresh: ["Atualizar","Refresh"],
  queued: ["Adicionados à fila","Added to queue"],
  save: ["Salvar","Save"],
  saveChannel: ["Salvar canal e baixar seleção","Save channel and download selection"],
  queueSelection: ["Baixar selecionados","Download selection"],
  defaults: ["Preferências globais","Global defaults"],
  overrides: ["Preferências do canal","Channel preferences"],
  inherit: ["Usar padrão global","Use global default"],
  download_mode: ["Modo de download","Download mode"],
  compact: ["Compacto","Compact"],
  originalQuality: ["Qualidade original","Original quality"],
  quality: ["Resolução máxima","Maximum resolution"],
  resolutionHelp: ["O limite de resolução vale para os dois modos. Se o vídeo não tiver essa resolução, segue a opção global Quando faltar a resolução: esperar na fila sua escolha ou usar a mais próxima. Melhor disponível remove o limite.", "The resolution limit applies to both modes. If a video lacks that resolution, the global When the resolution is missing option decides: wait in the queue for your choice or use the nearest one. Best available removes the limit."],
  resolutionWaitNote: ["Vídeos sem a resolução escolhida ficam na fila aguardando você escolher outra.","Videos without the chosen resolution wait in the queue until you pick another one."],
  awaitingResolution: ["Aguardando resolução","Waiting for a resolution"],
  resolution_choice: ["A resolução pedida não existe neste vídeo","The requested resolution is not offered for this video"],
  invalid_resolution_choice: ["Escolha uma resolução válida.","Choose a valid resolution."],
  resolutions_unavailable: ["Não foi possível consultar as resoluções no YouTube. O download ainda pode ser enviado.","Could not list the resolutions on YouTube. The download can still be sent."],
  notOfferedHere: ["não existe neste vídeo.","is not offered for this video."],
  availableResolutions: ["Disponíveis:","Available:"],
  chooseResolution: ["Escolher resolução","Choose resolution"],
  changeResolution: ["Alterar resolução","Change resolution"],
  chooseForAll: ["Escolher para todos","Choose for all"],
  awaitingBanner: ["Há vídeos aguardando a escolha da resolução.","Some videos are waiting for you to choose a resolution."],
  newResolution: ["Nova resolução","New resolution"],
  highestBelow: ["A maior abaixo da pedida, em cada vídeo","Highest below the request, per video"],
  closestAbove: ["A mais próxima acima da pedida, em cada vídeo","Closest above the request, per video"],
  checkingResolutions: ["Consultando resoluções no YouTube…","Checking resolutions on YouTube…"],
  pickResolution: ["Escolha uma resolução","Choose a resolution"],
  pickToRelease: ["Escolha uma resolução disponível para liberar o download.","Choose an available resolution to enable the download."],
  selectedResolution: ["Resolução para os marcados","Resolution for the selected videos"],
  lacking: ["marcados não têm","selected videos lack"],
  checkedFirst: ["Consultados só os primeiros {count}; os demais são conferidos na hora de baixar.","Only checked the first {count}; the others are checked when they download."],
  notChecked: ["vídeo(s) não puderam ser consultados.","video(s) could not be checked."],
  skippedUnchanged: ["sem essa opção, não alterados","without that option, unchanged"],
  changedCount: ["alterados","changed"],
  best: ["Melhor disponível (sem limite)","Best available (no limit)"],
  audio: ["Áudio preferido","Preferred audio"],
  original: ["Original","Original"],
  subtitles: ["Legendas","Subtitles"],
  none: ["Nenhuma","None"],
  both: ["Português e inglês","Portuguese and English"],
  autoSub: ["Legendas automáticas","Automatic subtitles"],
  yes: ["Permitir","Allow"],
  no: ["Desativar","Disable"],
  include: ["Permitir Shorts","Allow Shorts"],
  exclude: ["Não baixar Shorts","Do not download Shorts"],
  only: ["Somente Shorts","Shorts only"],
  auto: ["Baixar novos uploads automaticamente","Automatically download new uploads"],
  autoNote: ["Adiciona novos envios à fila. A primeira consulta define o ponto de partida e não baixa o catálogo antigo.","Adds new uploads to the queue. The first check establishes a starting point and does not download the existing catalog."],
  configNote: ["Afetam novas capturas deste canal e substituem os padrões globais. As regras de Shorts e Lives também limitam a seleção manual; os arquivos existentes não mudam.","Affect new captures from this channel and override global defaults. Shorts and Live stream rules also limit manual selections; existing files are unchanged."],
  channel: ["Canal","Channel"],
  playlist: ["Playlist","Playlist"],
  organize: ["Organizar vídeo","Organize video"],
  openOnYouTube: ["Abrir no YouTube","Open on YouTube"],
  move: ["Mover para canal","Move to channel"],
  unfiled: ["Mover para Avulsos","Move to Unfiled"],
  addTo: ["Adicionar à playlist","Add to playlist"],
  createMove: ["Criar e mover","Create and move"],
  newChannelName: ["Nome do novo canal","New channel name"],
  newPlaylistName: ["Nome da nova playlist","New playlist name"],
  removeFrom: ["Remover desta playlist","Remove from this playlist"],
  close: ["Fechar","Close"],
  prev: ["Anterior","Previous"],
  next: ["Próxima","Next"],
  menu: ["Menu","Menu"],
  play: ["Reproduzir","Play"],
  retry: ["Tentar novamente","Retry"],
  queuedState: ["Na fila","Queued"],
  cancelDownload: ["Cancelar","Cancel"],
  removeDownload: ["Remover tentativa","Remove attempt"],
  cancelling: ["Cancelando…","Cancelling…"],
  download_cancelled: ["Download cancelado","Download cancelled"],
  download_finished: ["Este vídeo já foi publicado. Use Organizar vídeo para removê-lo.","This video has already been saved. Use Organize video to remove it."],
  cancel_cleanup_failed: ["Não foi possível limpar os temporários. Confira as permissões e remova a tentativa novamente.","Could not clear temporary files. Check permissions and remove the attempt again."],
  youtubeVideo: ["Vídeo do YouTube","YouTube video"],
  running: ["Baixando / processando","Downloading / processing"],
  failed: ["Falhou","Failed"],
  audioFallback: ["Áudio preferido indisponível. Foi guardada a faixa disponível.","Preferred audio unavailable. The available track was saved."],
  subsMissing: ["Uma ou mais legendas pedidas ficaram indisponíveis.","One or more requested subtitles were unavailable."],
  details: ["Descrição","Description"],
  chapters: ["Capítulos","Chapters"],
  done: ["Salvo","Saved"],
  error: ["Não foi possível concluir.","Could not complete the action."],
  invalid_url: ["Informe um link válido do YouTube.","Enter a valid YouTube link."],
  invalid_name: ["Digite um nome de até 100 caracteres.","Enter a name up to 100 characters."],
  already_exists: ["Este canal ou item já existe.","This channel or item already exists."],
  invalid_selection: ["A seleção mudou. Atualize o catálogo.","The selection changed. Refresh the catalog."],
  interrupted: ["A consulta foi interrompida. Atualize o catálogo.","The scan was interrupted. Refresh the catalog."],
  empty_catalog: ["O canal não apresentou as abas de vídeos ou Shorts.","No Videos or Shorts tab was available for this channel."],
  no_audio_at_quality: ["Não há formato com áudio dentro da qualidade escolhida.","No format with audio meets the selected quality."],
  live_unsupported: ["Tente novamente após o fim da transmissão.","Try again after the livestream ends."],
  language: ["Idioma","Language"],
  edit: ["Editar canal","Edit channel"],
  publication: ["Publicado em","Published on"],
  noDate: ["Data de publicação indisponível","Publication date unavailable"],
  refreshProfile: ["Atualizar perfil","Refresh profile"],
  channelDescription: ["Descrição do canal","Channel description"],
  catalogFilter: ["Tipo de vídeo","Video type"],
  watchAudio: ["Áudio / dublagem","Audio / dubbing"],
  watchSubtitles: ["Legenda em exibição","Subtitle track"],
  originalSaved: ["Original","Original"],
  loadTracks: ["Buscar mais idiomas","Find more languages"],
  downloadingTracks: ["Consultando idiomas disponíveis…","Checking available languages…"],
  additionalAudio: ["Baixar áudio","Download audio"],
  additionalSubtitle: ["Baixar legenda","Download subtitles"],
  manual: ["enviada pelo canal","uploaded by channel"],
  generated: ["automática","automatic"],
  translated: ["tradução automática","automatically translated"],
  retryAfter: ["Nova tentativa após","Retry after"],
  autoRetryAt: ["Nova tentativa automática:","Automatic retry:"],
  autoRetrySoon: ["Nova tentativa automática em breve","Automatic retry coming soon"],
  trackEmpty: ["Nenhuma faixa adicional disponível.","No additional tracks available."],
  track_rate_limited: ["O YouTube limitou temporariamente esta faixa (429). Tente novamente mais tarde.","YouTube temporarily rate-limited this track (429). Try again later."],
  track_unavailable: ["Esta faixa está indisponível.","This track is unavailable."],
  track_invalid: ["A origem não enviou uma legenda legível.","The source did not return a readable subtitle."],
  track_failed: ["Não foi possível obter a faixa.","Could not retrieve the track."],
  deleteTrack: ["Apagar faixa do disco","Delete track from disk"],
  deleteTrackAttempt: ["Apagar tentativa","Delete attempt"],
  track_active: ["Esta faixa está sendo baixada. Aguarde a conclusão.","This track is downloading. Wait for it to finish."],
  track_delete_failed: ["Não foi possível apagar a faixa do disco.","Could not delete the track from disk."],
  playbackError: ["Não foi possível abrir esta faixa. Voltando ao áudio do arquivo.","Could not play this track. Returning to the saved audio."],
  videoPlaybackError: ["O navegador não conseguiu reproduzir o arquivo salvo. Tente outro player compatível com o formato.","The browser could not play the saved file. Try another player that supports its format."],
  invalid_description: ["Use até 5.000 caracteres.","Use up to 5,000 characters."],
  back: ["Voltar","Back"],
  theater: ["Modo cinema","Theater mode"],
  opening: ["Abrindo vídeo…","Opening video…"],
  watchUnavailable: ["Este vídeo não está disponível na biblioteca.","This video is unavailable in the library."],
  upNext: ["A seguir","Up next"],
  autoPlay: ["Reprodução automática","Autoplay"],
  showDescription: ["Ver descrição completa","Show full description"],
  hideDescription: ["Recolher descrição","Collapse description"],
  videoOptions: ["Opções para este vídeo","Options for this video"],
  videoOptionsNote: ["Estas escolhas valem somente para este download.","These choices apply only to this download."],
  useChannel: ["Usar padrão do canal","Use channel default"],
  editRetry: ["Editar opções e tentar novamente","Edit options and retry"],
  playerSettings: ["Configurações do player","Player settings"],
  pause: ["Pausar","Pause"],
  mute: ["Ativar som","Unmute"],
  unmute: ["Desativar som","Mute"],
  captions: ["Legendas","Captions"],
  volume: ["Volume","Volume"],
  seekPosition: ["Posição do vídeo","Seek position"],
  fullscreen: ["Tela cheia","Fullscreen"],
  exitFullscreen: ["Sair da tela cheia","Exit fullscreen"],
  playbackSpeed: ["Velocidade da reprodução","Playback speed"],
  normalSpeed: ["Normal","Normal"],
  audioTrack: ["Faixa de áudio","Audio track"],
  subtitlesCC: ["Legendas/CC","Subtitles/CC"],
  subtitlesOff: ["Desativado","Off"],
  qualityLabel: ["Qualidade","Quality"],
  moreLanguages: ["Baixar outros idiomas","Download more languages"],
  keyboardShortcuts: ["Atalhos do teclado","Keyboard shortcuts"],
  autoplayOn: ["A reprodução automática está ativada","Autoplay is on"],
  autoplayOff: ["A reprodução automática está desativada","Autoplay is off"],
  scPlay: ["Reproduzir ou pausar","Play or pause"],
  scSeek5: ["Voltar ou avançar 5 s","Back or forward 5 s"],
  scSeek10: ["Voltar ou avançar 10 s","Back or forward 10 s"],
  scSpeed: ["Diminuir ou aumentar a velocidade","Decrease or increase speed"],
  scNormal: ["Velocidade normal","Normal speed"],
  scMute: ["Ativar ou desativar o som","Mute or unmute"],
  scFullscreen: ["Tela cheia","Fullscreen"],
  scTheater: ["Modo cinema","Theater mode"],
  scCaptions: ["Legendas","Captions"],
  sourceConflict: ["Idioma no arquivo","Language in file"],
  sourceReported: ["YouTube informa","YouTube reports"],
  languageReported: ["Idioma informado pelo YouTube.","Language reported by YouTube."],
  subtitleDownload: ["Legenda","Subtitle"],
  trackAttention: ["Faixas com erro","Tracks with errors"],
  translatedFrom: ["traduzido de","translated from"],
  streams: ["Lives","Live streams"],
  contentTabs: ["Tipo de conteúdo","Content type"],
  newVideo: ["Novo","New"],
  lives: ["Lives","Live streams"],
  includeLives: ["Permitir Lives","Allow live streams"],
  excludeLives: ["Não baixar Lives","Do not download live streams"],
  onlyLives: ["Somente Lives","Live streams only"],
  livesHelp: ["Shorts e Lives controlam novos downloads por seleção, link e acompanhamento automático. Desativar não exclui arquivos já baixados. Se ambos estiverem em Somente, permite Shorts e Lives.","Shorts and Live streams control new downloads from selections, links and channel monitoring. Disabling keeps existing files. Setting both to Only allows Shorts and live streams."],
  shorts_disabled: ["O download de Shorts está desativado nas preferências globais ou deste canal.","Shorts downloads are disabled in global or channel preferences."],
  lives_disabled: ["O download de lives está desativado nas preferências globais ou deste canal.","Live stream downloads are disabled in global or channel preferences."],
  shorts_only: ["As preferências atuais permitem baixar somente Shorts.","Current preferences allow downloading Shorts only."],
  lives_only: ["As preferências atuais permitem baixar somente Lives.","Current preferences allow downloading live streams only."],
  selected_types_only: ["As preferências atuais permitem baixar somente Shorts e Lives.","Current preferences allow downloading Shorts and live streams only."],
  blockedDownloads: ["Bloqueados pelas preferências de download","Blocked by download preferences"],
  maxDuration: ["Duração máxima do vídeo (minutos)","Maximum video duration (minutes)"],
  autoDeleteDays: ["Excluir automaticamente do disco após (dias)","Automatically delete from disk after (days)"],
  newBadgeDays: ["Duração do selo Novo (dias)","New badge duration (days)"],
  noLimit: ["Sem limite","No limit"],
  never: ["Nunca","Never"],
  untilOpened: ["Até abrir o vídeo","Until the video is opened"],
  durationHelp: ["Vazio ou 0: sem limite. Filtra candidatos no catálogo e limita novos downloads; preserva o acervo já salvo.","Empty or 0: no limit. Filters catalog candidates and limits new downloads; saved videos are preserved."],
  moveAction: ["Mover","Move"],
  addAction: ["Adicionar","Add"],
  downloadPreferencesHelp: ["Ajuda sobre downloads","Download preferences help"],
  autoDeleteHelp: ["Vazio ou 0: nunca. Um valor em dias apaga os vídeos e arquivos auxiliares do disco após o download. O padrão preserva tudo.","Empty or 0: never. A number of days deletes videos and sidecars from disk after downloading. The default keeps everything."],
  newBadgeHelp: ["Vazio ou 0: só desaparece ao abrir. Com um prazo, desaparece ao abrir ou ao completar os dias, o que vier primeiro.","Empty or 0: disappears only when opened. With a time limit, disappears when opened or when that many days pass, whichever comes first."],
  duration_limit_exceeded: ["O vídeo ultrapassa a duração máxima permitida para download.","The video exceeds the maximum allowed download duration."],
  duration_unavailable: ["Não foi possível confirmar a duração para aplicar o limite. Tente novamente.","The duration could not be confirmed to apply the limit. Try again."],
  retention_deleted: ["Vídeos excluídos pelo prazo automático","Videos deleted by automatic retention"],
  retention_failed: ["Não foi possível excluir um vídeo pelo prazo automático","Automatic deletion could not remove a video"],
  watched: ["Assistidos","Watched"],
  history: ["Histórico","History"],
  historyEmpty: ["Nada no histórico ainda. Os vídeos que você assistir aparecem aqui.","Nothing in your history yet. Videos you watch appear here."],
  historyToday: ["Hoje","Today"],
  historyYesterday: ["Ontem","Yesterday"],
  historyWatchedFor: ["{time} assistidos","{time} watched"],
  historyFinished: ["Concluído","Finished"],
  historyRemoved: ["Vídeo removido da biblioteca","Video removed from the library"],
  historyRemove: ["Remover do histórico","Remove from history"],
  historyClear: ["Limpar histórico","Clear history"],
  historyClearConfirm: ["Limpar todo o histórico de reprodução? As estatísticas e os vídeos não são afetados.","Clear all playback history? Statistics and videos are not affected."],
  historyPause: ["Pausar histórico","Pause history"],
  historyResume: ["Retomar histórico","Resume history"],
  historyPaused: ["O histórico está pausado: novas reproduções não são registradas.","History is paused: new playback is not recorded."],
  invalid_history: ["Opção de histórico inválida.","Invalid history option."],
  habits: ["Hábitos","Habits"],
  currentStreak: ["Sequência atual","Current streak"],
  longestStreak: ["Maior sequência","Longest streak"],
  daySingular: ["dia","day"],
  dayPlural: ["dias","days"],
  averageWatched: ["Média assistida por vídeo","Average watched per video"],
  whenYouWatch: ["Quando você assiste","When you watch"],
  topChannels: ["Canais mais assistidos","Most watched channels"],
  mostRewatched: ["Mais revistos","Most rewatched"],
  ignored: ["Ignorados","Ignored"],
  ignoreVideo: ["Ignorar vídeo","Ignore video"],
  unignoreVideo: ["Voltar à biblioteca","Return to library"],
  invalid_ignored: ["Opção de ignorar inválida.","Invalid ignored option."],
  markWatched: ["Marcar como assistido","Mark as watched"],
  markUnwatched: ["Marcar como não assistido","Mark as unwatched"],
  hideWatched: ["Ocultar assistidos","Hide watched videos"],
  showWatched: ["Mostrar assistidos","Show watched videos"],
  invalid_watched: ["Opção de assistido inválida.","Invalid watched option."],
  filterNew: ["Novos","New"],
  filterToday: ["Hoje","Today"],
  filterWeek: ["Esta semana","This week"],
  filterUnwatched: ["Não assistidos","Unwatched"],
  filterProgress: ["Em andamento","In progress"],
  combineFilters: ["Os filtros selecionados são combinados para refinar os resultados.","Selected filters are combined to narrow the results."],
  sortOrder: ["Ordem dos vídeos","Video order"],
  newest: ["Mais recentes primeiro","Newest first"],
  manualOrder: ["Ordem manual", "Manual order"],
  reorderHint: ["Arraste os vídeos para mudar a ordem. No celular, use o ⋯ de cada vídeo.", "Drag videos to change the order. On a phone, use each video's ⋯."],
  orderPosition: ["Posição na ordem manual", "Position in the manual order"],
  orderStart: ["Para o início", "To the start"],
  orderUp: ["Subir", "Move up"],
  orderDown: ["Descer", "Move down"],
  orderEnd: ["Para o fim", "To the end"],
  archiveSummary: ["Acervo", "Archive"],
  archiveLength: ["Duração total", "Total length"],
  archiveSpace: ["Espaço ocupado", "Space used"],
  archiveFiles: ["arquivos", "files"],
  archiveFailed: ["com falha", "failed"],
  freeDisk: ["Livre no disco", "Free on disk"],
  inQueue: ["Na fila", "In the queue"],
  libraryCheckProgress: ["Conferindo {done} de {total} vídeos · {percent}%", "Checking {done} of {total} videos · {percent}%"],
  library_check_running: ["A conferência do acervo já está em andamento.", "The archive check is already running."],
  media_redownloading: ["Arquivo com defeito encontrado na conferência; baixando de novo (a cópia atual fica até a nova ficar pronta).", "Damaged file found by the archive check; downloading it again (the current copy stays until the new one is ready)."],
  errorBotCheck: ["Verificação anti-robô: o YouTube pediu para confirmar que não é um robô e bloqueou este IP por um tempo (horas, às vezes 1–2 dias). Pause a fila e tente mais tarde.", "Bot check: YouTube asked to confirm you are not a bot and blocked this IP for a while (hours, sometimes 1–2 days). Pause the queue and try later."],
  errorTooMany: ["Erro 429 (muitas solicitações): o YouTube limitou os pedidos deste IP. Espere algumas horas antes de tentar de novo.", "Error 429 (too many requests): YouTube limited requests from this IP. Wait a few hours before trying again."],
  errorForbidden: ["Erro 403 (acesso negado): o YouTube recusou o arquivo nesse momento. Costuma ser passageiro; tente de novo.", "Error 403 (forbidden): YouTube refused the file at that moment. It is usually temporary; try again."],
  errorTimeout: ["Tempo limite: a conexão demorou demais para responder. Tente de novo; se repetir, confira a internet.", "Timeout: the connection took too long to respond. Try again; if it repeats, check the internet connection."],
  errorServer: ["Erro no servidor do YouTube (5xx): falha do lado deles. Tente de novo mais tarde.", "YouTube server error (5xx): a failure on their side. Try again later."],
  errorPrivate: ["Vídeo privado: só quem foi convidado pode ver.", "Private video: only invited people can watch it."],
  errorMembers: ["Só para membros do canal: exige assinatura paga do canal.", "Members only: requires a paid channel membership."],
  errorAge: ["Restrição de idade: o YouTube exige login para este vídeo.", "Age restricted: YouTube requires signing in for this video."],
  errorRegion: ["Bloqueado na sua região: o dono do vídeo não liberou no seu país.", "Blocked in your region: the owner did not make it available in your country."],
  errorUpcoming: ["Estreia ou live que ainda não começou. Tente depois do início.", "A premiere or live stream that has not started yet. Try after it begins."],
  errorUnavailable: ["Vídeo indisponível: foi removido, o canal saiu do ar ou o link está errado.", "Video unavailable: it was removed, the channel is gone or the link is wrong."],
  errorDiskFull: ["Disco cheio: libere espaço no disco do acervo e tente de novo.", "Disk full: free up space on the archive drive and try again."],
  errorNetwork: ["Sem conexão: não foi possível alcançar o YouTube. Confira a internet e tente de novo.", "No connection: YouTube could not be reached. Check the internet connection and try again."],
  loadingMore: ["Carregando mais vídeos…", "Loading more videos…"],
  reorderStartHint: ["Arraste os vídeos para criar uma ordem manual a partir desta. No celular, use o ⋯ de cada vídeo.", "Drag videos to create a manual order starting from this one. On a phone, use each video's ⋯."],
  deletePlaylistOnly: ["Excluir só a playlist (manter os vídeos)", "Delete only the playlist (keep the videos)"],
  playlistOnlyHelp: ["Excluir só a playlist apaga apenas a lista: os vídeos continuam onde estão, no canal a que pertencem, na biblioteca e no disco.", "Deleting only the playlist removes just the list: the videos stay where they are, in the channel they belong to, in the library and on disk."],
  playlist_deleted: ["Playlist excluída; os vídeos foram mantidos", "Playlist deleted; the videos were kept"],
  oldest: ["Mais antigos primeiro","Oldest first"],
  invalid_sort: ["Ordem inválida.","Invalid sort order."],
  invalid_filter: ["Filtro inválido.","Invalid filter."],
  invalid_statistics_period: ["Período de estatísticas inválido.","Invalid statistics period."],
  invalid_watch_time: ["Registro de reprodução inválido.","Invalid playback record."],
  interface: ["Interface","Interface"],
  hideShorts: ["Nunca exibir Shorts","Never show Shorts"],
  hideLives: ["Nunca exibir lives","Never show live streams"],
  visibilityHelp: ["Salvo neste navegador. Oculta conteúdos e abas na biblioteca, canais, playlists e sugestões. Não exclui arquivos nem cancela downloads; a fila continua visível para gerenciá-los.","Saved in this browser. Hides content and tabs in the library, channels, playlists and suggestions. Files and downloads are unchanged; the queue remains visible for management."],
  invalid_content_kind: ["Tipo de conteúdo inválido.","Invalid content type."],
  playlistFilter: ["Filtrar por playlist","Filter by playlist"],
  allPlaylists: ["Catálogo do canal","Channel catalog"],
  loadingPlaylists: ["Buscando playlists…","Loading playlists…"],
  playlistError: ["Falha ao consultar playlists.","Could not load playlists."],
  loadMore: ["Carregar mais","Load more"],
  loadAll: ["Carregar todos","Load all"],
  clearSelection: ["Limpar seleção","Clear selection"],
  selectResults: ["Selecionar todos os resultados","Select all results"],
  ofCount: ["de","of"],
  titleFilter: ["Título deve conter","Title must contain"],
  titleExample: ["Ex.: Sobrevivendo","E.g. Survival"],
  title_filter_mismatch: ["O título não contém o texto exigido pelo canal.","The title does not contain the channel's required text."],
  invalid_title_filter: ["Use até 120 caracteres.","Use up to 120 characters."],
  redownloadMissing: ["Baixar de novo os vídeos que não estiverem no acervo","Download again the videos missing from the archive"],
  fullBackupTitle: ["Backup completo com vídeos","Full backup with videos"],
  fullBackupHelp: ["Grava o catálogo e uma cópia de todos os vídeos numa pasta do disco. Pode levar muito tempo e ocupa o mesmo espaço do acervo. Para proteger contra falha do HD, monte essa pasta em outro disco.","Saves the catalog and a copy of every video in a folder on disk. It can take a long time and uses as much space as the archive. To survive a drive failure, mount this folder on another disk."],
  createFullBackup: ["Criar backup completo","Create full backup"],
  fullBackupConfirm: ["O backup completo copia todos os vídeos e pode levar muito tempo. Os downloads continuam enquanto isso. Começar agora?","The full backup copies every video and can take a long time. Downloads continue meanwhile. Start now?"],
  fullRestoreConfirm: ["Os vídeos do backup serão copiados para o acervo e depois o catálogo será substituído, com reinício do GridTube. Pode levar muito tempo. Continuar?","The backup's videos will be copied into the archive, then the catalog is replaced and GridTube restarts. This can take a long time. Continue?"],
  fullBackupDeleteConfirm: ["Apagar este backup completo do disco? Isso não pode ser desfeito.","Delete this full backup from disk? This cannot be undone."],
  fullBackupFolder: ["Pasta:","Folder:"],
  freeSpace: ["livre:","free:"],
  fullBackupPreparing: ["Preparando o backup…","Preparing the backup…"],
  fullBackupCopying: ["Copiando os vídeos para o backup","Copying videos to the backup"],
  fullRestoreCopying: ["Copiando os vídeos do backup para o acervo","Copying videos from the backup to the archive"],
  fullBackupCancelled: ["Operação cancelada.","Operation cancelled."],
  fullBackupNone: ["Nenhum backup completo nesta pasta.","No full backups in this folder."],
  deleteBackup: ["Apagar","Delete"],
  full_backup_created: ["Backup completo criado.","Full backup created."],
  full_backup_failed: ["O backup completo não foi concluído. Consulte o registro de atividade.","The full backup did not finish. Check the activity log."],
  full_backup_cancelled: ["Backup completo cancelado.","Full backup cancelled."],
  full_backup_deleted: ["Backup completo apagado.","Full backup deleted."],
  full_backup_busy: ["Já existe um backup ou uma restauração completa em andamento.","A full backup or restore is already running."],
  full_backup_no_space: ["Não há espaço livre suficiente no disco de destino.","There is not enough free space on the destination disk."],
  full_backup_missing: ["Este backup completo não foi encontrado ou está incompleto.","This full backup was not found or is incomplete."],
  backup_missing_queued: ["Vídeos sem arquivo colocados na fila de download","Videos without files added to the download queue"],
  takeoutTitle: ["Importar do YouTube","Import from YouTube"],
  takeoutHelp: ["Use o export do Google Takeout (takeout.google.com) com os dados do YouTube: inscrições, playlists e histórico. Escolha o .zip ou os arquivos .csv, .json e .html. Para um arquivo menor, desmarque os vídeos enviados por você no Takeout.","Use your Google Takeout export (takeout.google.com) with YouTube data: subscriptions, playlists and history. Choose the .zip or the .csv, .json and .html files. For a smaller file, untick your own uploaded videos in Takeout."],
  takeoutChoose: ["Escolher arquivos do Takeout","Choose Takeout files"],
  takeoutReading: ["Lendo o export do YouTube…","Reading the YouTube export…"],
  takeoutCount: ["{total} vídeos, {present} já no acervo","{total} videos, {present} already in the archive"],
  takeoutChannels: ["Inscrições","Subscriptions"],
  takeoutAddChannels: ["Adicionar {count} de {total} canais inscritos","Add {count} of {total} subscribed channels"],
  takeoutChannelsHelp: ["Os canais entram sem baixar o catálogo antigo. Com a opção marcada, os vídeos novos de cada canal são baixados conforme forem publicados.","Channels are added without downloading their back catalog. With the option ticked, each channel's new videos are downloaded as they are published."],
  takeoutNothing: ["Nada encontrado nos arquivos escolhidos.","Nothing found in the chosen files."],
  takeoutPlaylistsHelp: ["Cada playlist marcada vira uma playlist do GridTube; os vídeos que faltam entram na fila de download.","Each ticked playlist becomes a GridTube playlist; missing videos join the download queue."],
  takeoutHistory: ["Histórico do YouTube","YouTube history"],
  takeoutMarkWatched: ["Marcar esses vídeos como assistidos","Mark these videos as watched"],
  takeoutDownloadHistory: ["Baixar também os {count} vídeos do histórico que faltam","Also download the {count} history videos that are missing"],
  takeoutHistoryHelp: ["O histórico costuma ter milhares de vídeos; baixá-los pode ocupar muito espaço e levar dias.","History often has thousands of videos; downloading them can use a lot of space and take days."],
  takeoutImport: ["Importar","Import"],
  takeoutDone: ["Importado: {channels} canais, {playlists} playlists, {queued} vídeos na fila, {present} já no acervo, {watched} marcados como assistidos.","Imported: {channels} channels, {playlists} playlists, {queued} videos queued, {present} already in the archive, {watched} marked as watched."],
  takeout_invalid: ["Não foi possível ler esse export do YouTube.","Could not read this YouTube export."],
  takeout_empty: ["Nenhuma inscrição, playlist ou histórico encontrado nesses arquivos.","No subscriptions, playlists or history found in these files."],
  takeout_preview_missing: ["Escolha os arquivos do Takeout novamente.","Choose the Takeout files again."],
  takeout_file_too_large: ["Um dos arquivos é grande demais. Envie só inscrições, playlists e histórico.","One of the files is too large. Send only subscriptions, playlists and history."],
  showInSidebar: ["Exibir na barra de canais","Show in the channel sidebar"],
  showInSidebarHelp: ["Desmarcado, o canal some da barra lateral, mas continua abrindo pelo player e pela busca, com os vídeos dele.","When unticked, the channel leaves the sidebar but still opens from the player and search, with its videos."],
  redownloadOptions: ["Baixar de novo com outras opções", "Download again with other options"],
  redownloadOptionsNote: ["A cópia atual continua no acervo até a nova ficar pronta e então é substituída. Se o novo download falhar, a cópia atual é mantida.", "The current copy stays in the archive until the new one is ready, then it is replaced. If the new download fails, the current copy is kept."],
  qualityFallbackLabel: ["Quando faltar a resolução","When the resolution is missing"],
  resolutionBelow: ["Usar a resolução mais próxima abaixo","Use the nearest resolution below"],
  resolutionAbove: ["Usar a resolução mais próxima acima","Use the nearest resolution above"],
  resolutionAsk: ["Deixar na fila para eu escolher em cada vídeo","Leave them in the queue so I choose for each video"],
  resolution_fallback: ["Resolução ajustada automaticamente","Resolution adjusted automatically"],
  source_channel_unknown: ["Não foi possível identificar o canal deste vídeo.","Could not identify this video's channel."],
  pauseQueue: ["Pausar fila", "Pause queue"],
  resumeQueue: ["Retomar fila", "Resume queue"],
  queuePausedNote: ["Fila pausada", "Queue paused"],
  retryFailed: ["Tentar de novo os {count} que falharam", "Retry {count} failed"],
  cancelQueue: ["Cancelar tudo", "Cancel all"],
  cancelQueueConfirm: ["Cancelar todos os downloads da fila, inclusive os que falharam e os que aguardam resolução? Vídeos que já estão na biblioteca continuam lá.", "Cancel every download in the queue, including failed ones and those waiting for a resolution? Videos already in the library stay there."],
  queue_paused: ["Fila pausada. O download em andamento volta para a fila.", "Queue paused. The current download goes back to the queue."],
  queue_resumed: ["Fila retomada.", "Queue resumed."],
  retriedCount: ["{count} de volta na fila", "{count} back in the queue"],
  cancelledCount: ["{count} cancelados", "{count} cancelled"]
};

const paths = {
  refresh:'<path d="M20 7v5h-5M4 17v-5h5"/><path d="M6 7a7 7 0 0 1 11-1l3 6M4 12l3 6a7 7 0 0 0 11-1"/>',
  eye:'<path d="M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
  eyeOff:'<path d="m3 3 18 18M10 5a12 12 0 0 1 12 7 17 17 0 0 1-3 4M6 6a17 17 0 0 0-4 6s4 7 10 7a14 14 0 0 0 5-1M10 10a3 3 0 0 0 4 4"/>',
  play:'<path d="m8 5 12 7-12 7z" fill="currentColor" stroke="none"/>',
  pause:'<rect x="6" y="5" width="4" height="14" rx="1" fill="currentColor" stroke="none"/><rect x="14" y="5" width="4" height="14" rx="1" fill="currentColor" stroke="none"/>',
  volume:'<path d="M3 9.5v5h3.5L11 19V5L6.5 9.5z" fill="currentColor" stroke="none"/><path d="M15 9a4 4 0 0 1 0 6m2.5-8.5a7.5 7.5 0 0 1 0 11"/>',
  mute:'<path d="M3 9.5v5h3.5L11 19V5L6.5 9.5z" fill="currentColor" stroke="none"/><path d="m15 9.5 5 5m0-5-5 5"/>',
  subtitles:'<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M7 11h3m2 0h5M7 15h6m2 0h2"/>',
  check:'<path d="m5 12.5 4.5 4.5L19 7.5"/>',
  chevronRight:'<path d="m9.5 6 6 6-6 6"/>',
  chevronLeft:'<path d="m14.5 6-6 6 6 6"/>',
  speed:'<path d="M3.5 17a8.5 8.5 0 1 1 17 0"/><path d="m12 17 4.5-5.5"/>',
  audioTrack:'<path d="M4 10v4M8 7v10M12 4v16M16 8v8M20 11v2"/>',
  quality:'<path d="M4 7h9m4 0h3M4 17h3m4 0h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>',
  keyboard:'<rect x="2.5" y="6" width="19" height="12" rx="2"/><path d="M6.5 10h.01M10 10h.01M14 10h.01M17.5 10h.01M7.5 14h9"/>',
  fullscreen:'<path d="M8 3H3v5m13-5h5v5M3 16v5h5m13-5v5h-5"/>',
  exitFullscreen:'<path d="M8 3v5H3m13-5v5h5M3 16h5v5m13-5h-5v5"/>',
  library:'<rect x="3" y="4" width="7" height="7" rx="1"/><rect x="14" y="4" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',
  clock:'<circle cx="12" cy="12" r="9"/><path d="M12 7v6l4 2"/>',
  chart:'<path d="M4 19V5m0 14h17M8 15v-4m5 4V7m5 8v-6"/>',
  inbox:'<path d="M3 13h5l2 3h4l2-3h5M3 13l3-7h12l3 7v6H3z"/>',
  download:'<path d="M12 3v13m-4-4 4 4 4-4M4 16v4h16v-4"/>',
  folder:'<path d="M3 6h7l2 2h9v11H3z"/>', list:'<path d="M4 6h16M4 12h16M4 18h10"/>',
  plus:'<path d="M12 5v14M5 12h14"/>',
  link:'<path d="m10 14 4-4m-6 6-1 1a3 3 0 0 1-4-4l4-4a3 3 0 0 1 4 0m2 6a3 3 0 0 0 4 0l4-4a3 3 0 0 0-4-4l-1 1"/>',
  settings:'<path d="M4 6h16M4 12h16M4 18h16"/><circle cx="9" cy="6" r="2" style="fill:var(--inside)"/><circle cx="15" cy="12" r="2" style="fill:var(--inside)"/><circle cx="10" cy="18" r="2" style="fill:var(--inside)"/>',
  sun:'<circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.9 4.9l1.4 1.4m11.4 11.4 1.4 1.4M2 12h2m16 0h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
  moon:'<path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/>',
  more:'<circle cx="5" cy="12" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="19" cy="12" r="1"/>',
  close:'<path d="m6 6 12 12M18 6 6 18"/>',
  back:'<path d="m11 5-7 7 7 7M4 12h16"/>',
  theater:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M6 17h12"/>',
  gear:'<path d="M10 3h4l.6 2.5 1.5.9 2.5-.7 2 3.4-1.8 1.8v1.8l1.8 1.8-2 3.4-2.5-.7-1.5.9L14 21h-4l-.6-2.5-1.5-.9-2.5.7-2-3.4L5.2 13v-1.8L3.4 9.4l2-3.4 2.5.7 1.5-.9z"/><circle cx="12" cy="12" r="3"/>',
  trash:'<path d="M4 7h16m-14 0 1 14h10l1-14M9 7V3h6v4m-5 4v6m4-6v6"/>',
  book:'<path d="M12 5c-3-2-7-2-10-1v15c3-1 7-1 10 1 3-2 7-2 10-1V4c-3-1-7-1-10 1v15"/>',
  film:'<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M7 3v18M17 3v18M3 8h4M3 16h4M17 8h4M17 16h4"/>',
  music:'<path d="M9 18V5l11-2v13M9 9l11-2"/><ellipse cx="6" cy="18" rx="3" ry="3"/><ellipse cx="17" cy="16" rx="3" ry="3"/>',
  gamepad:'<path d="M7 7h10c3 0 5 11 3 12-2 1-4-4-5-4H9c-1 0-3 5-5 4C2 18 4 7 7 7zM8 9v5M5.5 11.5h5"/><circle cx="16" cy="11" r=".8"/><circle cx="18" cy="13" r=".8"/>',
  star:'<path d="m12 3 2.8 5.7 6.2.9-4.5 4.4 1.1 6.2-5.6-3-5.6 3 1.1-6.2L3 9.6l6.2-.9z"/>',
  compass:'<circle cx="12" cy="12" r="9"/><path d="m16 8-2 6-6 2 2-6z"/>',
  tools:'<path d="M14 5a5 5 0 0 0-6 6L3 16a3 3 0 0 0 5 5l5-5a5 5 0 0 0 6-6l-4 4-4-4z"/>'
};
const collectionIcons = [["folder","iconFolder"],["list","iconList"],["book","iconBook"],
  ["film","iconFilm"],["music","iconMusic"],["gamepad","iconGamepad"],
  ["star","iconStar"],["compass","iconCompass"],["tools","iconTools"]];
const get = id => document.getElementById(id);
const app = get("app"), modal = get("modal"), notice = get("notice");
const appName = "GridTube";
const browserLanguages = navigator.languages?.length ? navigator.languages : [navigator.language];
// Interface languages: PT-BR and English live in `translations`; the others load from static/locales/.
const LOCALES = [["pt-BR","Português (Brasil)"],["en","English"],["es","Español"],["de","Deutsch"],["fr","Français"],
  ["it","Italiano"],["ru","Русский"],["ja","日本語"],["ko","한국어"],["zh-CN","简体中文"]];
function supportedLocale(value) {
  const tag=String(value||"").toLowerCase();
  const exact=LOCALES.find(([code])=>code.toLowerCase()===tag);
  if (exact) return exact[0];
  const language=tag.split("-")[0];
  if (language==="zh") return "zh-CN";
  return LOCALES.find(([code])=>code.split("-")[0]===language)?.[0]||"";
}
const preferredLanguage = browserLanguages.map(supportedLocale).find(Boolean) || "pt-BR";
let locale = supportedLocale(localStorage.getItem("gridtube.locale") ?? localStorage.getItem("untube.locale")) || preferredLanguage;
let localeStrings = {};
async function loadLocale() {
  if (locale==="pt-BR"||locale==="en") { localeStrings={}; return; }
  try { localeStrings=(await import(`./locales/${locale}.js`)).default; }
  catch { localeStrings={}; }
}
let state = {channels:[],playlists:[],counts:{},settings:{}};
let scope = "", search = "", page = 1, lastRequest = 0, prior = "", displayed = [];
let contentKind = "videos", channelPlaylist = "";
let channelPlaylistCache = {channel:"",data:null}, channelPlaylistTimer = 0;
let hideShorts = localStorage.getItem("gridtube.hideShorts")==="true";
let hideLives = localStorage.getItem("gridtube.hideLives")==="true";
let autoAdvance = localStorage.getItem("gridtube.autoAdvance")==="true";
let theme = localStorage.getItem("gridtube.theme")==="light"?"light":"dark";
let cardDensity = localStorage.getItem("gridtube.cardDensity")==="compact"?"compact":"comfortable";
let channelTag = localStorage.getItem("gridtube.channelTag")||"";
let playlistTag = localStorage.getItem("gridtube.playlistTag")||"";
let libraryFilters = new Set();
let libraryCheckTimer = null;
// Manual order shows one continuous list that grows as you scroll, so any loaded video can be dragged anywhere.
let manualPages = 1, manualContext = "", libraryObserver = null;
// Scrolling for more only fetches the new page; earlier pages are reused as long as the first one still matches.
let manualCache = {context:"", videos:[]};
let sortOrder = localStorage.getItem("gridtube.sort")==="oldest"?"oldest":"newest";
// Playlists and channels remember their own order; a page arranged by hand opens that way on every device.
let scopeOrders = {};
try { scopeOrders = JSON.parse(localStorage.getItem("gridtube.scopeSort")||"{}")||{}; } catch { scopeOrders = {}; }
const orderable = key => /^(playlist|channel):/.test(key||"");
// Playlists and channels can always be dragged. The first move saves an arrangement that starts from the
// order on screen and switches to Manual order; Newest or Oldest show that order again, keeping the arrangement.
const arranged = key => (state.manual_order||[]).includes(key);
function sortFor(key) {
  if (!orderable(key)) return sortOrder;
  const chosen = scopeOrders[key];
  if (chosen==="newest"||chosen==="oldest") return chosen;
  return arranged(key) ? "manual" : sortOrder;
}
async function moveInOrder(body) {
  await api("/order","POST",{scope,base:sortFor(scope),...body});
  scopeOrders[scope]="manual"; localStorage.setItem("gridtube.scopeSort",JSON.stringify(scopeOrders));
  if (!arranged(scope)) state.manual_order=[...(state.manual_order||[]),scope];
}
function enableReorder(active) {
  const grid = get("library");
  let dragged = null;
  const clear = () => grid.querySelectorAll(".drop-before,.drop-after").forEach(element=>element.classList.remove("drop-before","drop-after"));
  const target = event => event.target.closest?.(".card.reorderable");
  // Wide cards (list view) split top and bottom; grid cards split left and right.
  const after = (element,event) => { const box=element.getBoundingClientRect(); return box.width>box.height*2 ? event.clientY>box.top+box.height/2 : event.clientX>box.left+box.width/2; };
  if (!active) { grid.ondragstart=grid.ondragover=grid.ondragleave=grid.ondragend=grid.ondrop=null; return; }
  for (const element of grid.querySelectorAll(".grid .card[data-video-id]")) { element.draggable=true; element.classList.add("reorderable"); }
  grid.ondragstart = event => {
    const element = target(event);
    if (!element) return;
    dragged = element;
    event.dataTransfer.effectAllowed = "move";
    event.dataTransfer.setData("text/plain", element.dataset.videoId);
    element.classList.add("dragging");
  };
  grid.ondragover = event => {
    const element = target(event);
    if (!dragged||!element||element===dragged) return;
    event.preventDefault();
    clear();
    element.classList.add(after(element,event)?"drop-after":"drop-before");
  };
  grid.ondragleave = event => { if (!grid.contains(event.relatedTarget)) clear(); };
  grid.ondragend = () => { clear(); dragged?.classList.remove("dragging"); dragged=null; };
  grid.ondrop = async event => {
    const element = target(event);
    if (!dragged||!element||element===dragged) return;
    event.preventDefault();
    const moving = dragged, place = after(element,event) ? "after" : "before";
    clear(); moving.classList.remove("dragging"); dragged = null;
    element.insertAdjacentElement(place==="after"?"afterend":"beforebegin", moving);
    try { await moveInOrder({video_id:moving.dataset.videoId,[place]:element.dataset.videoId}); }
    finally { await refresh(); }
  };
}
const selectedVideos = new Map();
let selectionContext = "", lastSelectedVideo = null;
let catalog = null, flashTimer;
let watchCleanup = null, watchVideo = null, routeRequest = 0;
let stateRequest = 0, lastRefresh = -Infinity, backgroundRefreshPending = false;
const profileRequestTimes = new Map();
let pendingLocalizedProfile = null;
history.scrollRestoration = "manual";
// Missing keys in an added language fall back to English.
const t = key => localeStrings[key] || translations[key]?.[Number(locale !== "pt-BR")] || key;
const esc = value => String(value ?? "").replace(/[&<>"']/g, ch => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[ch]);
const icon = name => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${paths[name]}</svg>`;
const asset = (id,name) => `/media/${encodeURIComponent(id)}/${encodeURIComponent(name)}`;
const youtubeLink = video => `<a class="youtube-source" target="_blank" rel="noopener noreferrer"
  href="https://www.youtube.com/watch?v=${encodeURIComponent(video.id)}">${icon("link")} ${t("openOnYouTube")}</a>`;
const channelOf = id => state.channels.find(c => c.id === id);
const duration = seconds => seconds > 0
  ? [Math.floor(seconds/3600), Math.floor(seconds/60)%60, Math.floor(seconds)%60].slice(seconds<3600?1:0).map((n,i)=>i?String(n).padStart(2,"0"):n).join(":") : "";
const btn = (action, text, glyph, css="", value="") => {
  if (["removeVideo","deleteChannel","deletePlaylist","deleteSelected","unplaylist"].includes(action)) {
    css += " danger";
    glyph ||= "trash";
  }
  return `<button type="button" data-action="${action}" data-value="${esc(value)}" class="${css}" aria-label="${esc(text)}" title="${esc(text)}">${glyph?icon(glyph):""}${css.includes("icon-only")?"":` <span>${esc(text)}</span>`}</button>`;
};

async function api(path, method="GET", data) {
  const payload = data instanceof FormData ? {body:data} : data===undefined ? {} :
    {headers:{"Content-Type":"application/json"},body:JSON.stringify(data)};
  const regionalLanguage = browserLanguages.find(value=>/^[a-z]{2,3}(?:-[a-z]{4})?-[a-z]{2}$/i.test(value));
  const region = regionalLanguage?.split("-").at(-1).toUpperCase() || "US";
  const metadataLocale = locale==="en" ? `en-${region}` : locale;
  const headers = {...payload.headers,"X-GridTube-Locale":metadataLocale,"Accept-Language":metadataLocale};
  const res = await fetch(`/api${path}`, {method,cache:"no-store",...payload,headers});
  if (!res.ok) throw new Error((await res.json().catch(()=>({}))).error || "error");
  return res.json();
}
function flash(text) {
  notice.textContent = text;
  clearTimeout(flashTimer);
  flashTimer = setTimeout(() => { notice.textContent = ""; }, 3700);
}
function debounced(fn) {
  let timer;
  return () => { clearTimeout(timer); timer = setTimeout(fn,250); };
}
function shell() {
  disposeWatch();
  document.documentElement.lang = locale;
  document.documentElement.dataset.density = cardDensity;
  const mark = `<img class="mark" src="/static/icon.svg" alt="">`;
  app.innerHTML = `<div class="shell"><aside class="sidebar"><a class="brand" href="/" data-action="home" aria-label="${t("library")}" title="${t("library")}">${mark}<span class="brand-name">${appName}</span></a>
    <nav id="navigation"></nav><div class="nav-add">${btn("addChannel",t("addChannel"),"plus")}${btn("settings",t("settings"),"settings","flat")}</div></aside>
    <div class="workspace"><header class="top">${btn("menu",t("menu"),"list","mobile-nav icon-only")}
    <a class="mobile-brand" href="/" data-action="home" aria-label="${t("library")}" title="${t("library")}">${mark}</a>
    <input id="search" class="search" type="search" aria-label="${t("search")}" placeholder="${t("search")}" value="${esc(search)}">
    <button class="accent" data-action="link" aria-label="${t("addLink")}" title="${t("addLink")}">${icon("link")} <span class="text-extra">${t("addLink")}</span></button>
    <button type="button" id="theme-toggle" class="icon-only" data-action="toggleTheme"></button>
    <select id="language" aria-label="${t("language")}">${LOCALES.map(([code,label])=>`<option value="${code}" lang="${code}">${label}</option>`).join("")}</select>
    </header><main id="library" aria-live="polite"></main></div></div>`;
  get("language").value = locale;
  applyTheme();
  get("language").onchange = async event => {
    locale = supportedLocale(event.target.value) || "pt-BR";
    localStorage.setItem("gridtube.locale", locale);
    notice.textContent = "";
    await loadLocale();
    shell();
    refresh().catch(error=>flash(t(error.message)));
  };
  get("search").oninput = debounced(() => {
    const query = get("search").value;
    if (watchPath()) showLibrary("",query);
    else { search=query;page=1;rememberLibrary();loadLibrary(); }
  });
  showLocation(false,!watchPath());
}
function applyTheme() {
  document.documentElement.dataset.theme = theme;
  document.querySelector('meta[name="theme-color"]')?.setAttribute("content",theme==="light"?"#ffffff":"#0e0e0e");
  const toggle=get("theme-toggle");
  if (!toggle) return;
  const label=t(theme==="light"?"darkTheme":"lightTheme");
  toggle.innerHTML=icon(theme==="light"?"moon":"sun");
  toggle.title=label;toggle.setAttribute("aria-label",label);
}
function watchPath() {
  return /^\/watch\/([A-Za-z0-9_-]{11})\/?$/.exec(location.pathname)?.[1];
}
function libraryView() {
  return {scope,search,page,contentKind,channelPlaylist,filters:[...libraryFilters],channelTag,playlistTag,scroll:window.scrollY};
}
function rememberLibrary() {
  history.replaceState({library:libraryView()},"","/");
}
function disposeWatch() {
  if (watchCleanup) watchCleanup();
  watchCleanup = null;
  watchVideo = null;
  app.querySelector(".shell")?.classList.remove("cinema");
}
function showLibrary(target, query="") {
  scope=target; search=query; page=1; contentKind=target==="watched"?"history":"videos"; channelPlaylist="";
  libraryFilters.clear();
  get("search").value=search;
  app.querySelector(".shell").classList.remove("menu");
  if (watchPath()) history.pushState({library:libraryView()},"","/");
  else rememberLibrary();
  showLocation();
}
function openWatch(id) {
  if (watchPath()===id) return;
  if (!watchPath()) rememberLibrary();
  history.pushState({watchFromApp:true,playlistScope:scope.startsWith("playlist:")?scope:""},"",`/watch/${encodeURIComponent(id)}`);
  showLocation(true);
}
async function showLocation(autoplay=false, restore=false) {
  closeSelectionMenu();
  const request = ++routeRequest;
  const id = watchPath();
  const main = get("library");
  if (modal.open) modal.close();
  disposeWatch();
  prior = "";
  if (!id && main.classList.contains("watch-main")) main.replaceChildren();
  main.classList.toggle("watch-main",Boolean(id));
  main.setAttribute("aria-live",id?"off":"polite");
  if (!id) {
    const previous = restore && history.state?.library;
    if (previous) {
      ({scope,search,page}=previous);
      channelTag=previous.channelTag??channelTag;
      playlistTag=previous.playlistTag??playlistTag;
      contentKind=["videos","shorts","streams","playlists",...scope==="watched"?["history"]:[]].includes(previous.contentKind)?previous.contentKind:scope==="watched"?"history":"videos";
      channelPlaylist=contentKind==="playlists"&&typeof previous.channelPlaylist==="string"?previous.channelPlaylist:"";
      libraryFilters=new Set((previous.filters||[]).filter(value=>["new","today","week","unwatched","progress"].includes(value)));
      get("search").value=search;
    }
    document.title=appName;
    nav();
    await loadLibrary();
    if (!watchPath() && request===routeRequest) window.scrollTo(0,previous?.scroll || 0);
    return;
  }
  ++lastRequest;
  app.querySelector(".shell").classList.remove("menu");
  nav();
  main.innerHTML = `<div class="watch-topline">${btn("back",t("back"),"back","flat")}</div><p class="watch-loading note" role="status">${t("opening")}</p>`;
  window.scrollTo(0,0);
  try {
    const result = await api(`/videos/${id}/tracks`);
    if (request === routeRequest) watch(result.video,result.jobs,autoplay);
  } catch (error) {
    if (request === routeRequest) {
      disposeWatch();
      const failure = t(error.message==="error"?"watchUnavailable":error.message);
      main.innerHTML = `<div class="watch-topline">${btn("back",t("back"),"back","flat")}</div><p class="watch-loading note" role="status">${esc(failure)}</p>`;
    }
  }
}

async function loadNext(item, player) {
  const query = new URLSearchParams({summary:"1"});
  const playlistScope=history.state?.playlistScope||"";
  query.set("sort",sortFor(playlistScope));
  if(playlistScope) query.set("scope",playlistScope);
  applyVisibility(query);
  const {videos,total} = await api(`/videos?${query}&page=1`);
  let ordered=videos;
  if(playlistScope&&total>60){const pages=Math.ceil(total/60);ordered=[...videos];for(let page=2;page<=pages;page++){const batch=await api(`/videos?${query}&page=${page}`);ordered.push(...batch.videos);}}
  let available = ordered.filter(video=>video.id!==item.id);
  if(playlistScope){const index=ordered.findIndex(video=>video.id===item.id);available=index<0?[]:ordered.slice(index+1);}
  const preferred = !playlistScope&&item.channel_id ? available.filter(video=>video.channel_id===item.channel_id) : [];
  const next = playlistScope?available.slice(0,7):[...preferred,...available.filter(video=>!preferred.includes(video))].slice(0,7);
  if (get("player")!==player) return;
  const rail = get("watch-next");
  if (!next.length) { rail.replaceChildren();rail.hidden=true;get("watch-layout").classList.remove("has-next");return; }
  rail.innerHTML = `<header class="watch-next-header"><h2>${t("upNext")}</h2><label class="watch-next-switch" title="${t("autoPlay")}"><input type="checkbox" class="watch-next-toggle" data-action="toggleAutoAdvance" aria-label="${t("autoPlay")}" ${autoAdvance?"checked":""}><span class="watch-next-track" aria-hidden="true"></span></label></header>`+next.map(v=>`<a class="next-card" href="/watch/${v.id}" data-action="watch" data-value="${v.id}">
    <span class="next-poster">${v.thumbnail?`<img src="${asset(v.id,v.thumbnail)}" alt="" loading="lazy">`:icon("play")}
    ${v.duration?`<span class="timed">${duration(v.duration)}</span>`:""}</span>
    <span class="next-text"><strong>${esc(v.title)}</strong><small>${esc(originName(v))}</small>${newBadge(v)}</span>
  </a>`).join("");
  rail.hidden = false;
  get("watch-layout").classList.add("has-next");
}

function branding(channel, filename) {
  return `/branding/${encodeURIComponent(channel.id)}/${encodeURIComponent(filename)}`;
}
function channelAvatar(channel, size="") {
  if (!channel.source) return collectionMark(channel,"folder",size);
  return channel.profile?.avatar
    ? `<img class="channel-avatar ${size}" src="${branding(channel,channel.profile.avatar)}" alt="">`
    : `<span class="channel-avatar placeholder ${size}">${icon("folder")}</span>`;
}
function collectionMark(collection, fallback="list", size="") {
  const style = collection.appearance || {};
  const glyph = collectionIcons.some(([name])=>name===style.icon) ? style.icon : fallback;
  // Without a chosen colour the theme's own icon grey applies, so the mark stays visible in light mode.
  // #bebebe is the picker's default grey, which would be hard to see on a light background.
  const color = /^#[a-f\d]{6}$/i.test(style.color) && style.color.toLowerCase()!=="#bebebe" ? ` style="--collection-color:${style.color}"` : "";
  return `<span class="channel-avatar placeholder collection-mark ${size}"${color}>${icon(glyph)}</span>`;
}
function channelPage(channel, actions) {
  const profile = channel.profile || {};
  const description = channel.custom_description || profile.description;
  const handle = profile.handle?.startsWith("@") ? profile.handle : "";
  return `<section class="channel-page">
    <div class="channel-cover">${profile.banner ? `<img src="${branding(channel,profile.banner)}" alt="">` : ""}</div>
    <div class="channel-identity">${channelAvatar(channel,"large")}
      <div><h1>${esc(channel.name)}</h1>${handle?`<p class="muted">${esc(handle)}</p>`:""}${channel.tags?.length?`<p class="channel-tags">${channel.tags.map(tag=>`<span>${esc(tag)}</span>`).join("")}</p>`:""}
      ${description?`<details class="channel-description"><summary>${esc(description.split("\n")[0])}</summary><p>${esc(description)}</p></details>`:""}
      <div class="channel-actions">${actions}</div></div>
    </div>
    </section>`;
}
function originName(video) {
  return video.source_profile?.name || video.source_channel || channelOf(video.channel_id)?.name || t("inbox");
}
function published(raw) {
  if (typeof raw !== "string" || !/^\d{8}$/.test(raw)) return "";
  const date = `${raw.slice(0,4)}-${raw.slice(4,6)}-${raw.slice(6)}`;
  const time = new Date(`${date}T00:00:00Z`);
  if (!Number.isFinite(time.valueOf())) return "";
  return `<time datetime="${date}">${new Intl.DateTimeFormat(locale,{dateStyle:"medium",timeZone:"UTC"}).format(time)}</time>`;
}
function nav() {
  const item = (key,title,glyph) => btn("scope",title,glyph,!watchPath()&&scope===key?"active":"",key);
  const pending = (state.counts.queued||0)+(state.counts.running||0)+(state.counts.cancelling||0);
  const html = `<div class="nav">${item("",t("library"),"library")}${item("stats",t("statistics"),"chart")}${item("ignored",t("ignored"),"eyeOff")}${item("watched",t("watched"),"eye")}${item("inbox",t("inbox"),"inbox")}
    ${item("downloads",t("downloads")+(pending?` · ${pending}`:""),"download")}${state.counts.removed||scope==="removed"?item("removed",t("removed"),"inbox"):""}</div>
    <div class="nav-head">${t("channels")}${btn("localChannel",t("localChannel"),"plus","flat icon-only")}</div>
    <div class="nav">${state.channels.filter(c=>c.listed!==0).map(c=>`<button type="button" draggable="true" class="sidebar-draggable ${!watchPath()&&scope===`channel:${c.id}`?"active":""}" data-action="scope" data-value="channel:${c.id}" title="${esc([c.name,...(c.tags||[])].join(" · "))}" aria-label="${esc(c.name)}">${channelAvatar(c)}<span>${esc(c.name)}${c.tags?.length?` · ${esc(c.tags.join(", "))}`:""}</span></button>`).join("")}</div>
    <div class="nav-head">${t("playlists")}${btn("addPlaylist",t("addPlaylist"),"plus","flat icon-only")}</div>
    <div class="nav">${state.playlists.map(p=>`<button type="button" draggable="true" class="sidebar-draggable ${!watchPath()&&scope===`playlist:${p.id}`?"active":""}"
      data-action="scope" data-value="playlist:${p.id}" title="${esc([p.name,...(p.tags||[])].join(" · "))}" aria-label="${esc(p.name)}">
      ${collectionMark(p)}<span>${esc(p.name)}${p.tags?.length?` · ${esc(p.tags.join(", "))}`:""}</span></button>`).join("")}</div>`;
  const navEl = get("navigation");
  if (navEl.dataset.rendered !== html) {
    navEl.innerHTML = html;
    navEl.dataset.rendered = html;
  }
  enableSidebarReorder(navEl);
}
// Channels and playlists can be dragged to any place in the sidebar; the new order is saved right away.
function enableSidebarReorder(navEl) {
  let dragged = null;
  const clear = () => navEl.querySelectorAll(".drop-before,.drop-after").forEach(element=>element.classList.remove("drop-before","drop-after"));
  const target = event => event.target.closest?.(".sidebar-draggable");
  const kindOf = value => value.split(":",1)[0];
  navEl.ondragstart = event => {
    const element = target(event);
    if (!element) return;
    dragged = element;
    event.dataTransfer.effectAllowed = "move";
    event.dataTransfer.setData("text/plain", element.dataset.value);
    element.classList.add("dragging");
  };
  navEl.ondragover = event => {
    const element = target(event);
    if (!dragged||!element||element===dragged||kindOf(element.dataset.value)!==kindOf(dragged.dataset.value)) return;
    event.preventDefault();
    clear();
    const box = element.getBoundingClientRect();
    element.classList.add(event.clientY>box.top+box.height/2?"drop-after":"drop-before");
  };
  navEl.ondragleave = event => { if (!navEl.contains(event.relatedTarget)) clear(); };
  navEl.ondragend = () => { clear(); dragged?.classList.remove("dragging"); dragged=null; };
  navEl.ondrop = async event => {
    const element = target(event);
    if (!dragged||!element||element===dragged||kindOf(element.dataset.value)!==kindOf(dragged.dataset.value)) return;
    event.preventDefault();
    const box = element.getBoundingClientRect(), place = event.clientY>box.top+box.height/2?"after":"before";
    const [kind,id] = dragged.dataset.value.split(":");
    const refId = element.dataset.value.split(":")[1];
    clear(); dragged.classList.remove("dragging");
    element.insertAdjacentElement(place==="after"?"afterend":"beforebegin", dragged);
    dragged = null;
    try { await api(`/${kind}s/order`,"POST",{id,[place]:refId}); }
    finally { await refresh(); }
  };
}
async function refresh() {
  const request = ++stateRequest;
  lastRefresh = performance.now();
  const next = await api("/state");
  if (request!==stateRequest) return;
  state = next;
  // A real refresh (anything but scrolling for more) may have changed deeper pages, so they are fetched again.
  manualCache = {context:"", videos:[]};
  nav();
  await loadLibrary();
}
async function backgroundRefresh(force=false) {
  if (document.hidden || modal.open || watchPath() || backgroundRefreshPending) return;
  const busy = state.counts.queued || state.counts.running || state.counts.cancelling;
  const profileBusy = pendingLocalizedProfile && pendingLocalizedProfile.until>performance.now();
  const delay = busy && scope==="downloads" ? 1900 : busy || scope==="downloads" || profileBusy ? 3500 : 15000;
  if (!force && performance.now()-lastRefresh<delay) return;
  backgroundRefreshPending = true;
  try { await refresh(); }
  catch { /* The next foreground poll can retry. */ }
  finally { backgroundRefreshPending = false; }
}
function pages(current,total,size,action) {
  const max = Math.ceil(total/size);
  if (max<=1) return "";
  return `<div class="pages"><button type="button" data-action="${action}" data-value="${current-1}" ${current<=1?"disabled":""}>‹ ${t("prev")}</button>
    <span>${current} / ${max}</span><button type="button" data-action="${action}" data-value="${current+1}" ${current>=max?"disabled":""}>${t("next")} ›</button></div>`;
}
function visibleKinds() { return ["videos",...hideShorts?[]:["shorts"],...hideLives?[]:["streams"]]; }
function applyVisibility(query) {
  if (hideShorts) query.append("exclude_kind","shorts");
  if (hideLives) query.append("exclude_kind","streams");
}
async function loadLibrary() {
  if (watchPath()) return;
  const id = ++lastRequest;
  get("search").hidden = scope==="stats" || (scope==="watched" && contentKind==="history");
  if (scope==="stats") return loadStatistics(id);
  if (scope==="watched" && contentKind==="history") return loadHistory(id);
  const query = new URLSearchParams({summary:"1",scope,q:search,page,state:({downloads:"jobs",removed:"removed",continue:"ready",watched:"ready",ignored:"ready"})[scope]||"library"});
  const hasTabs = !["downloads","removed","continue"].includes(scope);
  const sourceChannel = scope.startsWith("channel:") && channelOf(scope.slice(8))?.source ? channelOf(scope.slice(8)) : null;
  if (contentKind==="playlists" && !sourceChannel) { contentKind="videos"; channelPlaylist=""; }
  if (!visibleKinds().includes(contentKind) && contentKind!=="playlists") contentKind="videos";
  clearTimeout(channelPlaylistTimer);
  if (contentKind==="playlists" && !channelPlaylist) return loadChannelPlaylists(id, sourceChannel);
  if (contentKind==="playlists") query.set("youtube_playlist",channelPlaylist);
  else if (hasTabs) query.set("kind",contentKind);
  if (!["downloads","removed"].includes(scope)) applyVisibility(query);
  if(channelTag&&!["downloads","removed"].includes(scope))query.set("channel_tag",channelTag);
  if(playlistTag&&!["downloads","removed"].includes(scope))query.set("playlist_tag",playlistTag);
  query.set("sort",sortFor(scope));
  const manualView = orderable(scope);
  const manualKey = `${scope}\n${search}\n${contentKind}\n${channelPlaylist}\n${[...libraryFilters].sort()}\n${channelTag}\n${playlistTag}\n${hideShorts}\n${hideLives}`;
  if (!manualView || manualKey!==manualContext) { manualPages=1; manualContext=manualKey; }
  if (manualView) { page=1; query.set("page","1"); }
  libraryObserver?.disconnect();
  if (!["downloads","removed"].includes(scope)) {
    for (const filter of libraryFilters) query.append("filter",filter);
    const now=new Date();query.set("today",`${now.getFullYear()}${String(now.getMonth()+1).padStart(2,"0")}${String(now.getDate()).padStart(2,"0")}`);
  }
  try {
    let {videos,total,queue} = await api(`/videos?${query}`);
    if (id!==lastRequest) return;
    if (manualView) {
      const cached = manualCache.context===manualContext ? manualCache.videos : [];
      const sameStart = cached.length>=videos.length && cached.slice(0,videos.length).every((v,i)=>v.id===videos[i].id);
      if (sameStart && cached.length>videos.length) videos = cached.slice(0,Math.min(cached.length,60*manualPages));
    }
    for (let next=Math.floor(videos.length/60)+1; manualView && next<=manualPages && videos.length<total; next++) {
      query.set("page",next);
      const more = await api(`/videos?${query}`);
      if (id!==lastRequest) return;
      videos = [...videos,...more.videos];
    }
    if (manualView) manualCache = {context:manualContext, videos};
    queueState = queue || null;
    if (page>1 && !videos.length) { page=Math.max(1,Math.ceil(total/60)); return loadLibrary(); }
    const openPlaylist = channelPlaylist ? await channelPlaylistInfo(sourceChannel) : null;
    if (id!==lastRequest) return;
    const signature = JSON.stringify([scope,search,page,contentKind,channelPlaylist,openPlaylist,hideShorts,hideLives,channelTag,playlistTag,[...libraryFilters],sortFor(scope),videos,total,queueState,state.channels,state.playlists]);
    if (prior===signature) return;
    prior=signature; displayed=videos;
    const context = `${scope}\n${search}\n${hasTabs?contentKind:"all"}\n${channelPlaylist}\n${hideShorts}\n${hideLives}\n${channelTag}\n${playlistTag}\n${[...libraryFilters].sort()}\n${sortFor(scope)}`;
    if (selectionContext!==context) { selectedVideos.clear(); lastSelectedVideo=null; selectionContext=context; }
    const channel = scope.startsWith("channel:") && channelOf(scope.slice(8));
    const playlist = scope.startsWith("playlist:") && state.playlists.find(p => p.id===scope.slice(9));
    const title = channel?.name || playlist?.name || t(({continue:"resume",ignored:"ignored",watched:"watched",inbox:"inbox",downloads:"downloads",removed:"removed"})[scope] || "library");
    const actions = channel ? `${channel.source?btn("browse",t("browse"),"download","accent",channel.id):""}${btn("edit",t("edit"),"settings","",channel.id)}${channel.source?btn("profile",t("refreshProfile"),"refresh","flat",channel.id):""}` : "";
    // The banner opens on the video left off, when there is one, so a visit continues right where it stopped.
    const home = !scope && !search && page===1 && contentKind==="videos";
    const hero = home && (state.resume_video || videos.find(video=>video.state==="ready"));
    const head = home ? `<section class="hero ${hero?.thumbnail?"":"empty-art"}">
      ${hero?.thumbnail?`<img src="${asset(hero.id,hero.thumbnail)}" alt="">`:'<div class="art" aria-hidden="true"></div>'}
      <div class="hero-content">${hero?newBadge(hero):""}<h1>${esc(hero?.title||t("title"))}</h1><p>${esc(hero?.source_channel||t(hero?"recent":"intro"))}</p>
      ${hero?btn("watch",t("play"),"play","accent",hero.id):btn("addChannel",t("addChannel"),"plus","accent")}
      </div></section><div class="section-head"><h2>${t("recent")}</h2></div>` :
      channel ? channelPage(channel,actions) : `<div class="page-head ${playlist?"playlist-page-head":""}"><h1 class="${playlist?"collection-title":""}">${playlist?collectionMark(playlist,"list","heading"):""}${esc(title)}</h1>${scope==="downloads"?queueTools():""}${playlist?
        `${btn("editPlaylist",t("customizeCollection"),"settings","",playlist.id)}
        ${playlist.youtube&&!playlist.youtube.id.startsWith("takeout-")&&playlist.youtube.id!=="WL"?btn("syncPlaylist",t("syncYoutubePlaylist"),"download","",playlist.youtube.id):""}
        ${btn("deletePlaylist",t("deletePlaylist"),"trash","flat",playlist.id)}
        <a href="/api/playlists/${encodeURIComponent(playlist.id)}/export?sort=${sortFor(scope)}" download>${icon("download")} ${t("exportPlaylist")}</a>`:""}</div>`;
    const linkedChannel=playlist?.youtube&&channelOf(playlist.youtube.channel);
    const playlistMeta=playlist?`<div class="collection-meta">
      ${linkedChannel?`<p class="muted youtube-origin">${icon("link")} ${esc(fill("fromYoutubePlaylist",{channel:linkedChannel.name}))}</p>`:""}
      ${playlist.tags?.length?`<div class="channel-tags">${playlist.tags.map(tag=>`<span>${esc(tag)}</span>`).join("")}</div>`:""}
      ${playlist.description?`<details class="channel-description"><summary>${esc(playlist.description.split("\n")[0])}</summary><p>${esc(playlist.description)}</p></details>`:""}</div>`:"";
    const isQueue = scope==="downloads", isRemoved = scope==="removed";
    if (isQueue) get("library").dataset.queuePaused = queueState?.paused ? "1" : "";
    const banner = videos.some(awaitingResolution)
      ? `<div class="resolution-banner"><span>${t("awaitingBanner")}</span>${btn("chooseForAll",t("chooseForAll"),"settings","")}</div>` : "";
    const results = videos.length
      ? `<div class="${isQueue||isRemoved?"jobs":"grid"}">${videos.map(isQueue?job:isRemoved?removedRow:card).join("")}</div>`
      : `<p class="empty">${t(search?"emptyCatalog":isQueue?"noJobs":channelPlaylist?"noSavedInPlaylist":"nothing")}</p>`;
    closeSelectionMenu();
    const tabs = hasTabs ? contentTabs(sourceChannel) : "";
    const playlistBar = channelPlaylist ? youtubePlaylistBar(sourceChannel, openPlaylist) : "";
    const channelTagOptions=[...new Set(state.channels.flatMap(channel=>channel.tags||[]))].sort((a,b)=>a.localeCompare(b));
    const playlistTagOptions=[...new Set(state.playlists.flatMap(playlist=>playlist.tags||[]))].sort((a,b)=>a.localeCompare(b));
    const selectedTag=channelTag?`c:${encodeURIComponent(channelTag)}`:playlistTag?`p:${encodeURIComponent(playlistTag)}`:"";
    const tagFilter=channelTagOptions.length||playlistTagOptions.length?`<select id="collection-tag-filter" aria-label="${t("collectionTagFilter")}">
      <option value="">${t("allCollectionTags")}</option>
      ${channelTagOptions.length?`<optgroup label="${t("channelTagGroup")}">${channelTagOptions.map(tag=>option(`c:${encodeURIComponent(tag)}`,tag,selectedTag)).join("")}</optgroup>`:""}
      ${playlistTagOptions.length?`<optgroup label="${t("playlistTagGroup")}">${playlistTagOptions.map(tag=>option(`p:${encodeURIComponent(tag)}`,tag,selectedTag)).join("")}</optgroup>`:""}</select>`:"";
    const filters=!["downloads","removed"].includes(scope)?`<div class="feed-filters" role="group" aria-label="${t("combineFilters")}" title="${t("combineFilters")}">
      ${[["all","all"],["new","filterNew"],["today","filterToday"],["week","filterWeek"],["unwatched","filterUnwatched"],["progress","filterProgress"]].map(([value,label])=>
        `<button type="button" data-action="libraryFilter" data-value="${value}" aria-pressed="${value==="all"?!libraryFilters.size:libraryFilters.has(value)}">${t(label)}</button>`).join("")}
      ${tagFilter}</div>`:"";
    const manual=manualView&&!isQueue&&!isRemoved;
    const order=filters?`<select id="library-order" class="library-order" aria-label="${t("sortOrder")}">${(orderable(scope)&&arranged(scope)?["newest","oldest","manual"]:["newest","oldest"]).map(value=>option(value,t(value==="manual"?"manualOrder":value),sortFor(scope))).join("")}</select>`:"";
    const reorderHint=manual&&videos.length>1?`<p class="note reorder-hint">${t(sortFor(scope)==="manual"?"reorderHint":"reorderStartHint")}</p>`:"";
    get("library").innerHTML = head + playlistMeta + (tabs||filters?`<div class="library-filters">${tabs}${filters}${order}</div>`:"") + playlistBar + (videos.length||selectedVideos.size?selectionToolbar():"") + banner + reorderHint + results + (manual
      ? (videos.length<total?`<div id="load-more" class="load-more" role="status">${t("loadingMore")}</div>`:"")
      : pages(page,total,60,"page"));
    enableReorder(manual);
    if (get("load-more")) {
      libraryObserver = new IntersectionObserver(entries=>{
        if (!entries.some(entry=>entry.isIntersecting)) return;
        libraryObserver.disconnect(); manualPages+=1; loadLibrary();
      },{rootMargin:"800px"});
      libraryObserver.observe(get("load-more"));
    }
    if (get("library-order")) get("library-order").onchange=async event=>{
      if (orderable(scope)) { scopeOrders[scope]=event.target.value; localStorage.setItem("gridtube.scopeSort",JSON.stringify(scopeOrders)); }
      else { sortOrder=event.target.value; localStorage.setItem("gridtube.sort",sortOrder); }
      page=1;rememberLibrary();await loadLibrary();
    };
    if(get("collection-tag-filter"))get("collection-tag-filter").onchange=async event=>{
      const value=event.target.value, split=value.indexOf(":");
      channelTag=value.startsWith("c:")?decodeURIComponent(value.slice(split+1)):"";
      playlistTag=value.startsWith("p:")?decodeURIComponent(value.slice(split+1)):"";
      localStorage.setItem("gridtube.channelTag",channelTag);localStorage.setItem("gridtube.playlistTag",playlistTag);
      page=1;rememberLibrary();await loadLibrary();
    };
    updateSelection();
    if (channel?.source&&!channel.profile?.locale_available) {
      const key=`${channel.id}:${locale}`;
      if ((profileRequestTimes.get(key)??-Infinity)<performance.now()-600000) {
        profileRequestTimes.set(key,performance.now());
        pendingLocalizedProfile={key,until:performance.now()+45000};
        api(`/channels/${channel.id}/profile`,"POST",{}).catch(()=>{});
      }
    } else pendingLocalizedProfile=null;
  } catch (error) {
    if (id===lastRequest) { prior=""; get("library").textContent=t(error.message); }
  }
}
function contentTabs(sourceChannel) {
  const kinds=[...scope==="watched"?["history"]:[],...visibleKinds(),...sourceChannel?["playlists"]:[]];
  return `<nav class="content-tabs" aria-label="${t("contentTabs")}">${kinds.map(kind=>
    `<button type="button" data-action="contentKind" data-value="${kind}" aria-pressed="${contentKind===kind}">${t(kind==="playlists"?"youtubePlaylists":kind)}</button>`).join("")}</nav>`;
}
let queueState = null;
function queueTools() {
  const queue = queueState || {}, busy = displayed.length > 0;
  if (!busy && !queue.paused) return "";
  return `<div class="queue-tools">
    ${queue.paused ? `<span class="queue-paused">${icon("pause")} ${t("queuePausedNote")}</span>${btn("resumeQueue",t("resumeQueue"),"play","accent")}`
      : btn("pauseQueue",t("pauseQueue"),"pause","")}
    ${queue.failed ? btn("retryQueue",fill("retryFailed",{count:queue.failed}),"refresh","") : ""}
    ${busy ? btn("cancelQueue",t("cancelQueue"),"close","flat danger") : ""}</div>`;
}
function fill(key, values) { return t(key).replace(/\{(\w+)\}/g,(_,name)=>values[name]??""); }
function playlistCount(item) {
  if (!item.counted) return t("countingVideos");
  return item.saved ? fill("savedOfTotal",{saved:item.saved,total:item.total}) : formatVideoCount(item.total);
}
async function fetchChannelPlaylists(channel) {
  const data=await api(`/channels/${channel.id}/youtube-playlists`);
  channelPlaylistCache={channel:channel.id,data};
  return data;
}
async function channelPlaylistInfo(channel) {
  const cached=channelPlaylistCache.channel===channel.id&&channelPlaylistCache.data;
  const data=cached&&cached.playlists.some(item=>item.id===channelPlaylist&&item.counted)?cached:await fetchChannelPlaylists(channel);
  return data.playlists.find(item=>item.id===channelPlaylist)||null;
}
function youtubePlaylistBar(channel, item) {
  const youtube=`https://www.youtube.com/playlist?list=${encodeURIComponent(channelPlaylist)}`;
  return `<section class="youtube-playlist-bar">
    ${btn("channelPlaylists",t("allChannelPlaylists"),"chevronLeft","flat")}
    <div class="youtube-playlist-title"><h2>${esc(item?.title||channelPlaylist)}</h2>
      <p class="muted">${item?playlistCount(item):""}${item?.pinned?` · ${t("pinnedPlaylist")}`:""}</p></div>
    <div class="youtube-playlist-actions">
      ${item&&item.saved<item.total?btn("downloadPlaylist",t("downloadMissing"),"download","accent",channelPlaylist):""}
      ${item?btn(item.pinned?"unpinPlaylist":"pinPlaylist",t(item.pinned?"unpinPlaylist":"pinPlaylist"),item.pinned?"close":"plus","",channelPlaylist):""}
      <a class="button-link" href="${youtube}" target="_blank" rel="noopener noreferrer">${icon("link")} ${t("openOnYouTube")}</a></div>
    ${item?.pinned?`<p class="note">${t("pinnedNote")}</p>`:""}</section>`;
}
function youtubePlaylistCard(item) {
  const picture=item.thumbnail?`<img src="${esc(item.thumbnail)}" alt="" loading="lazy" referrerpolicy="no-referrer" data-hide-broken>`:"";
  return `<article class="card youtube-playlist-card">
    <button type="button" class="visual stacked ${picture?"":"no-thumb"}" data-action="openChannelPlaylist" data-value="${esc(item.id)}" aria-label="${esc(item.title)}">
      ${picture}<span class="playlist-count">${icon("list")} ${item.counted?new Intl.NumberFormat(locale).format(item.total):"…"}</span></button>
    <div class="card-body"><div class="card-text"><h3>${esc(item.title)}</h3><small>${playlistCount(item)}</small>
      ${item.pinned?`<span class="watched-badge">${t("pinnedPlaylist")}</span>`:""}</div>
    ${btn(item.pinned?"unpinPlaylist":"pinPlaylist",t(item.pinned?"unpinPlaylist":"pinPlaylist"),item.pinned?"close":"plus","flat icon-only",item.id)}</div></article>`;
}
async function loadChannelPlaylists(id, channel) {
  const actions=`${btn("browse",t("browse"),"download","accent",channel.id)}${btn("edit",t("edit"),"settings","",channel.id)}${btn("profile",t("refreshProfile"),"refresh","flat",channel.id)}`;
  try {
    const data=await fetchChannelPlaylists(channel);
    if (id!==lastRequest) return;
    const busy=data.state==="loading"||data.playlists.some(item=>item.state==="loading");
    if (busy) channelPlaylistTimer=setTimeout(()=>{ if (id===lastRequest&&!modal.open&&!watchPath()) loadLibrary(); },2500);
    const signature=JSON.stringify(["channel-playlists",scope,data,state.channels,locale]);
    if (prior===signature) return;
    prior=signature; displayed=[];
    const body=data.state==="error"&&!data.playlists.length?`<p class="empty">${t("channelPlaylistsFailed")}</p>`:
      data.state==="loading"&&!data.playlists.length?`<p class="empty" role="status">${t("findingPlaylists")}</p>`:
      !data.playlists.length?`<p class="empty">${t("noChannelPlaylists")}</p>`:
      `<div class="grid">${data.playlists.map(youtubePlaylistCard).join("")}</div>`;
    get("library").innerHTML=channelPage(channel,actions)+`<div class="library-filters">${contentTabs(channel)}
      ${btn("refreshChannelPlaylists",t("refreshPlaylists"),"refresh","flat",channel.id)}</div>`+body;
    const refreshButton=get("library").querySelector('[data-action="refreshChannelPlaylists"]');
    if (refreshButton) refreshButton.disabled=data.state==="loading";
  } catch(error) {
    if (id===lastRequest) { prior=""; get("library").textContent=t(error.message); }
  }
}
function localDay(date) {
  return `${date.getFullYear()}-${String(date.getMonth()+1).padStart(2,"0")}-${String(date.getDate()).padStart(2,"0")}`;
}
function formatWatchTime(seconds) {
  const totalSeconds=Math.floor(Math.max(0,Number(seconds)||0));
  if(totalSeconds>0&&totalSeconds<60) return `${totalSeconds} ${t("secondsShort")}`;
  const minutes=Math.floor(totalSeconds/60);
  const hours=Math.floor(minutes/60), remainder=minutes%60;
  return hours ? `${hours} ${t("hoursShort")} ${remainder} min` : `${minutes} min`;
}
function formatWatchTimeDifference(normalSeconds, actualSeconds) {
  const difference=Math.floor(Number(normalSeconds)||0)-Math.floor(Number(actualSeconds)||0);
  const formatExact=value=>{
    const hours=Math.floor(value/3600), minutes=Math.floor(value%3600/60), seconds=value%60;
    return [hours?`${hours} ${t("hoursShort")}`:"",minutes?`${minutes} min`:"",
      seconds?`${seconds} ${t("secondsShort")}`:""].filter(Boolean).join(" ");
  };
  if(difference>0) return `${formatExact(difference)} ${t("timeSaved")}`;
  if(difference<0) return `${formatExact(-difference)} ${t("timeExtra")}`;
  return t("timeNoDifference");
}
function formatVideoCount(count) {
  const value=Math.max(0,Number(count)||0);
  return `${new Intl.NumberFormat(locale).format(value)} ${t(value===1?"videoSingular":"videoPlural")}`;
}
function formatCompletedCount(count) {
  const value=Math.max(0,Number(count)||0);
  return `${new Intl.NumberFormat(locale).format(value)} ${t(value===1?"completionSingular":"completionPlural")}`;
}
function historyDayLabel(day) {
  const today=new Date(), yesterday=new Date(today);
  yesterday.setDate(today.getDate()-1);
  if (day===localDay(today)) return t("historyToday");
  if (day===localDay(yesterday)) return t("historyYesterday");
  const [year,month,date]=day.split("-").map(Number);
  return new Intl.DateTimeFormat(locale,{weekday:"long",day:"numeric",month:"long",year:"numeric"}).format(new Date(year,month-1,date));
}
function formatDayCount(count) {
  const value=Math.max(0,Number(count)||0);
  return `${new Intl.NumberFormat(locale).format(value)} ${t(value===1?"daySingular":"dayPlural")}`;
}
function historyItem(entry) {
  const link=entry.available;
  const picture=entry.thumbnail&&link?`<img src="${asset(entry.video_id,entry.thumbnail)}" alt="" loading="lazy">`:"";
  const details=[entry.channel_name?esc(entry.channel_name):"",
    entry.seconds>0?esc(fill("historyWatchedFor",{time:formatWatchTime(entry.seconds)})):"",
    entry.completed?esc(t("historyFinished")):"",entry.sessions>1?`×${entry.sessions}`:"",
    link?"":esc(t("historyRemoved"))].filter(Boolean).join(" · ");
  const title=esc(entry.title);
  return `<article class="history-item ${link?"":"gone"}">
    ${link?`<a href="/watch/${esc(entry.video_id)}" class="history-thumb" data-action="watch" data-value="${esc(entry.video_id)}" aria-label="${esc(`${t("play")}: ${entry.title}`)}">${picture}<span class="play">${icon("play")}</span></a>`
      :`<span class="history-thumb no-thumb" aria-hidden="true"></span>`}
    <div class="history-info">${link?`<a href="/watch/${esc(entry.video_id)}" class="history-title" data-action="watch" data-value="${esc(entry.video_id)}">${title}</a>`
      :`<span class="history-title">${title}</span>`}<span class="history-meta">${details}</span></div>
    ${btn("removeHistory",t("historyRemove"),"close","icon-only flat",`${entry.day}|${entry.video_id}`)}</article>`;
}
async function loadHistory(id) {
  try {
    const data=await api(`/history?page=${Math.max(0,page-1)}`);
    if (id!==lastRequest || scope!=="watched" || contentKind!=="history") return;
    if (page>1 && !data.items.length) { page=1; return loadLibrary(); }
    prior=JSON.stringify(["history",page,data,locale]); displayed=[];
    const groups=[];
    for (const entry of data.items) {
      if (groups.at(-1)?.day!==entry.day) groups.push({day:entry.day,entries:[]});
      groups.at(-1).entries.push(entry);
    }
    const pager=page>1||data.more?`<div class="pages"><button type="button" data-action="page" data-value="${page-1}" ${page<=1?"disabled":""}>‹ ${t("prev")}</button>
      <span>${page}</span><button type="button" data-action="page" data-value="${page+1}" ${data.more?"":"disabled"}>${t("next")} ›</button></div>`:"";
    get("library").innerHTML=`<div class="page-head"><h1>${t("watched")}</h1><div class="history-actions">
      ${btn("toggleHistory",t(data.enabled?"historyPause":"historyResume"),data.enabled?"pause":"play","flat",data.enabled?"off":"on")}
      ${btn("clearHistory",t("historyClear"),"trash","flat")}</div></div>${contentTabs(null)}
      ${data.enabled?"":`<p class="history-paused" role="status">${t("historyPaused")}</p>`}
      ${groups.length?groups.map(group=>`<section class="history-day"><h2>${esc(historyDayLabel(group.day))}</h2>${group.entries.map(historyItem).join("")}</section>`).join("")+pager
        :`<p class="empty">${t("historyEmpty")}</p>`}`;
  } catch(error) {
    if (id===lastRequest) get("library").textContent=t(error.message);
  }
}

function currentStreak(days) {
  const seen=new Set(days);
  const cursor=new Date();
  if (!seen.has(localDay(cursor))) cursor.setDate(cursor.getDate()-1);
  let count=0;
  while (seen.has(localDay(cursor))) { count++; cursor.setDate(cursor.getDate()-1); }
  return count;
}
function habitsSection(insights) {
  if (!insights.days_watched && !insights.sessions) return "";
  const hasSessions=insights.sessions>0;
  const weekdayName=index=>new Intl.DateTimeFormat(locale,{weekday:"short"}).format(new Date(2024,0,1+index));
  const cards=[[t("currentStreak"),formatDayCount(currentStreak(insights.streak_days))],[t("longestStreak"),formatDayCount(insights.longest_streak)],
    ...insights.average_completion===null?[]:[[t("averageWatched"),`${Math.round(insights.average_completion*100)}%`]]];
  const hourly=hasSessions?`<h3>${t("whenYouWatch")}</h3><div class="habit-chart">
    <div class="habit-bars" role="img" aria-label="${esc(t("whenYouWatch"))}">${insights.by_hour.map((value,hour)=>`<span class="habit-bar" title="${esc(`${String(hour).padStart(2,"0")}:00 · ${formatWatchTime(value)}`)}"><i style="height:${Math.round(value/Math.max(1,...insights.by_hour)*100)}%"></i></span>`).join("")}</div>
    <div class="habit-axis"><span>00</span><span>06</span><span>12</span><span>18</span><span>23</span></div></div>
    <div class="habit-chart weekdays"><div class="habit-bars" role="img" aria-label="${esc(t("whenYouWatch"))}">${insights.by_weekday.map((value,day)=>`<span class="habit-bar" title="${esc(`${weekdayName(day)} · ${formatWatchTime(value)}`)}"><i style="height:${Math.round(value/Math.max(1,...insights.by_weekday)*100)}%"></i></span>`).join("")}</div>
    <div class="habit-axis">${insights.by_weekday.map((_,day)=>`<span>${esc(weekdayName(day))}</span>`).join("")}</div></div>`:"";
  const channels=insights.top_channels.length?`<div><h3>${t("topChannels")}</h3><ol class="habit-list">${insights.top_channels.map(channel=>
    `<li><span>${esc(channel.name||t("inbox"))}</span><strong>${formatWatchTime(channel.seconds)}</strong></li>`).join("")}</ol></div>`:"";
  const again=insights.rewatched.length?`<div><h3>${t("mostRewatched")}</h3><ol class="habit-list">${insights.rewatched.map(video=>
    `<li><span>${esc(video.title)}</span><strong>${formatDayCount(video.days)}</strong></li>`).join("")}</ol></div>`:"";
  return `<section class="watch-statistics watch-habits" aria-label="${t("habits")}"><h2>${t("habits")}</h2>
    <div class="watch-stat-grid">${cards.map(([label,value])=>`<article class="watch-stat-card"><span>${esc(label)}</span><strong>${value}</strong></article>`).join("")}</div>
    ${hourly}<div class="habit-lists">${channels}${again}</div></section>`;
}
async function loadStatistics(id) {
  const today=new Date(), week=new Date(today), month=new Date(today);
  week.setDate(today.getDate()-((today.getDay()+6)%7));
  month.setDate(1);
  const params=new URLSearchParams({today:localDay(today),week:localDay(week),month:localDay(month)});
  try {
    const [values,insights,archived]=await Promise.all([api(`/statistics?${params}`),api("/statistics/insights"),api("/statistics/library")]);
    if(id!==lastRequest || scope!=="stats") return;
    prior=JSON.stringify(["stats",values,insights,archived,locale]); displayed=[];
    const number=value=>new Intl.NumberFormat(locale).format(value||0);
    const archiveCards=[["videos",number(archived.videos),archived.shorts||archived.streams?`${number(archived.shorts)} ${t("shorts")} · ${number(archived.streams)} ${t("streams")}`:""],
      ["channels",number(archived.channels),""],["playlists",number(archived.playlists),""],
      ["archiveLength",formatWatchTime(Math.round(archived.duration||0)),`${number(archived.watched)} ${t("watched").toLowerCase()}`],
      ["archiveSpace",formatSize(archived.bytes)||"0 B",`${number(archived.files)} ${t("archiveFiles")}`],
      ...(Number.isFinite(archived.free_bytes)?[["freeDisk",formatSize(archived.free_bytes),""]]:[]),
      ...(archived.queued||archived.failed?[["inQueue",number(archived.queued),archived.failed?`${number(archived.failed)} ${t("archiveFailed")}`:""]]:[])];
    const periods=[["today",values.videos_today,values.completed_today],["thisWeek",values.videos_week,values.completed_week],
      ["thisMonth",values.videos_month,values.completed_month],["allTime",values.videos_all_time,values.completed_all_time]];
    get("library").innerHTML=`<div class="page-head"><h1>${t("statistics")}</h1></div>
      <section class="watch-statistics archive-statistics" aria-label="${t("archiveSummary")}"><h2>${t("archiveSummary")}</h2>
      <div class="watch-stat-grid">${archiveCards.map(([label,value,detail])=>`<article class="watch-stat-card"><span>${t(label)}</span><strong>${esc(value)}</strong>${detail?`<small>${esc(detail)}</small>`:""}</article>`).join("")}</div></section>
      <section class="watch-statistics" aria-label="${t("watchTime")}"><h2>${t("watchTime")}</h2>
      <div class="watch-stat-grid">${[["today",values.today],["thisWeek",values.week],["thisMonth",values.month],["allTime",values.all_time]].map(([label,value])=>
        `<article class="watch-stat-card"><span>${t(label)}</span><strong>${formatWatchTime(value)}</strong></article>`).join("")}</div></section>
      <section class="watch-statistics watch-normal-statistics" aria-label="${t("normalSpeedTime")}"><h2>${t("normalSpeedTime")}</h2>
      <div class="watch-stat-grid">${[["today",values.normal_today,values.today],["thisWeek",values.normal_week,values.week],
        ["thisMonth",values.normal_month,values.month],["allTime",values.normal_all_time,values.all_time]].map(([label,normal,actual])=>
        `<article class="watch-stat-card"><span>${t(label)}</span><strong>${formatWatchTime(normal)}</strong>
        <small class="watch-stat-comparison">${formatWatchTimeDifference(normal,actual)}</small></article>`).join("")}</div></section>
      <section class="watch-statistics watch-video-statistics" aria-label="${t("videosWatched")}"><h2>${t("videosWatched")}</h2>
      <div class="watch-stat-grid">${periods.map(([label,count,completed])=>`<article class="watch-stat-card"><span>${t(label)}</span>
        <strong>${formatVideoCount(count)}</strong><small class="watch-stat-completed">${formatCompletedCount(completed)}</small></article>`).join("")}</div></section>${habitsSection(insights)}`;
  } catch(error) {
    if(id===lastRequest) get("library").textContent=t(error.message);
  }
}
function selectionCheckbox(v) {
  return `<label class="video-select" ${selectedVideos.size?"":"hidden"} title="${esc(t("selectVideo"))}"><input type="checkbox" data-select-video="${v.id}"
    aria-label="${esc(`${t("selectVideo")}: ${jobTitle(v)}`)}" ${selectedVideos.has(v.id)?"checked":""}></label>`;
}
function selectionToolbar() {
  return `<div class="selection-toolbar" ${selectedVideos.size?"":"hidden"} role="group" aria-label="${t("deleteSelected")}">
    <label class="check"><input type="checkbox" id="select-page">${t("selectPage")}</label>
    <span id="selected-count" aria-live="polite"></span>
    ${btn("clearSelection",t("clearSelection"),"","flat")}${btn("resolutionSelected",t("changeResolution"),"settings","")}
    ${btn("moveSelected",t("moveAction"),"folder","")}${btn("addSelectedTo",t("addAction"),"plus","")}${btn("deleteSelected",t("deleteSelected"),"trash","")}</div>`;
}
function moveSelected(items) {
  if (!items.length) return;
  simple("moveAction",select("channel",t("move"),[...channels(t("unfiled")),["__new__",t("createChannelOption")]],""),"moveAction",async data=>{
    const channel=data.get("channel");
    if (channel==="__new__") { modal.close(); editChannel(undefined,items.map(v=>v.id)); return; }
    const {moved}=await api("/videos/move","POST",{ids:items.map(v=>v.id),channel});
    selectedVideos.clear();
    await finish(`${moved} ${t("changedCount")}`);
  });
}
function addSelectedToPlaylist(items) {
  if (!items.length) return;
  simple("addAction",select("playlist",t("addTo"),[["",t("choosePlaylist")],...state.playlists.map(p=>[p.id,p.name]),["__new__",t("createPlaylistOption")]],""),"addAction",async data=>{
    const playlist=data.get("playlist");
    if (!playlist) return;
    if (playlist==="__new__") { modal.close(); editPlaylist(undefined,items.map(v=>v.id)); return; }
    const {added}=await api(`/playlists/${playlist}/videos`,"PUT",{ids:items.map(v=>v.id)});
    selectedVideos.clear();
    await finish(`${added} ${t("changedCount")}`);
  });
}
function selectionCount(count) { return `${count} ${t(count===1?"selectedVideoOne":"selectedVideos")}`; }
function updateSelection() {
  const active=selectedVideos.size>0;
  const toolbar=get("library").querySelector(".selection-toolbar");
  if (toolbar) toolbar.hidden=!active;
  document.querySelectorAll("[data-select-video]").forEach(input=>{
    input.closest(".video-select").hidden=!active;
    input.checked=selectedVideos.has(input.dataset.selectVideo);
    input.closest("article").classList.toggle("selected",input.checked);
  });
  const all=get("select-page"), count=displayed.filter(v=>selectedVideos.has(v.id)).length;
  if (all) { all.checked=displayed.length>0&&count===displayed.length;all.indeterminate=count>0&&count<displayed.length; }
  if (get("selected-count")) get("selected-count").textContent=selectionCount(selectedVideos.size);
  for (const action of ["clearSelection","deleteSelected","moveSelected","addSelectedTo"]) {
    const button=get("library").querySelector(`[data-action="${action}"]`);
    if (button) button.disabled=!selectedVideos.size;
  }
  const resolutionButton=get("library").querySelector('[data-action="resolutionSelected"]');
  if (resolutionButton) resolutionButton.hidden=![...selectedVideos.values()].some(canChangeResolution);
}
function closeSelectionMenu(restoreFocus=false) {
  const menu=get("video-context-menu");
  if (!menu) return;
  const anchor=menu.returnFocus;
  menu.remove();
  if (restoreFocus&&anchor?.isConnected) anchor.focus({preventScroll:true});
}
function openSelectionMenu(item, anchor, point) {
  closeSelectionMenu();
  if (!item) return;
  const menu=document.createElement("div");
  menu.id="video-context-menu";
  menu.className="video-context-menu";
  menu.setAttribute("role","menu");
  menu.setAttribute("aria-label",t("moreOptions"));
  menu.innerHTML=btn("selectVideo",t(selectedVideos.has(item.id)?"deselectVideo":"selectVideo"),"list","flat",item.id);
  if (item.state==="ready") menu.innerHTML+=btn("markWatched",t(item.watched?"markUnwatched":"markWatched"),"eye","flat",item.id)+
    btn("ignoreVideo",t(item.ignored?"unignoreVideo":"ignoreVideo"),"eyeOff","flat",item.id);
  if (canChangeResolution(item)) menu.innerHTML+=btn("chooseResolution",t("changeResolution"),"settings","flat",item.id);
  if (item.state==="ready") menu.innerHTML+=btn("redownloadOptions",t("redownloadOptions"),"download","flat",item.id);
  menu.querySelectorAll("button").forEach(button=>button.setAttribute("role","menuitem"));
  menu.returnFocus=anchor;
  document.body.append(menu);
  const bounds=anchor.getBoundingClientRect(), box=menu.getBoundingClientRect();
  const viewport=document.documentElement;
  const left=point?.x??bounds.left, top=point?.y??bounds.bottom;
  menu.style.left=`${Math.max(8,Math.min(left,viewport.clientWidth-box.width-8))}px`;
  menu.style.top=`${Math.max(8,Math.min(top,viewport.clientHeight-box.height-8))}px`;
  menu.querySelector("button").focus({preventScroll:true});
}
function newBadge(v) { return v.is_new?`<span class="new-badge">${t("newVideo")}</span>`:""; }
function card(v) {
  if (v.state!=="ready") return pendingCard(v);
  const length = duration(v.duration);
  return `<article class="card" data-video-id="${v.id}">${selectionCheckbox(v)}<a href="/watch/${v.id}" class="visual ${v.thumbnail?"":"no-thumb"}" data-action="watch" data-value="${v.id}" aria-label="${esc(`${t("play")} ${v.title}`)}">
    ${v.thumbnail?`<img src="${asset(v.id,v.thumbnail)}" alt="" loading="lazy">`:""}<span class="play">${icon("play")}</span>
    ${length?`<span class="timed">${length}</span>`:""}${v.position&&v.duration?`<progress max="${Number(v.duration)}" value="${Number(v.position)}"></progress>`:""}</a>
    <div class="card-body"><div class="card-text"><h3>${esc(v.title)}</h3><small>${esc(originName(v))}${v.upload_date&&published(v.upload_date)?` · ${published(v.upload_date)}`:""}</small>${newBadge(v)}${v.watched?`<span class="watched-badge">${t("watched")}</span>`:""}</div>
    ${btn("organize",t("organize"),"more","flat icon-only",v.id)}</div></article>`;
}
function awaitingResolution(v) { return v.state==="failed"&&v.error==="resolution_choice"; }
function canChangeResolution(v) { return v.state==="queued"||v.state==="failed"; }
function resolutionList(values) { return values.map(value=>`${Number(value)}p`).join(", "); }
function jobStateLabel(v) { return t(awaitingResolution(v)?"awaitingResolution":v.state==="queued"?"queuedState":v.state); }
// Download errors arrive as yt-dlp text; the common ones get a name, what they mean and what to do.
const DOWNLOAD_ERRORS = [
  [/confirm you.?re not a bot|not a bot/i,"errorBotCheck"],
  [/HTTP Error 429|Too Many Requests/i,"errorTooMany"],
  [/HTTP Error 403|Forbidden/i,"errorForbidden"],
  [/timed? ?out|TimeoutError/i,"errorTimeout"],
  [/HTTP Error 5\d\d|Internal Server Error|Service Unavailable|Bad Gateway/i,"errorServer"],
  [/Private video/i,"errorPrivate"],
  [/members[- ]only|Join this channel/i,"errorMembers"],
  [/confirm your age|age[- ]restricted|inappropriate for some users/i,"errorAge"],
  [/not available in your country|geo.?restrict/i,"errorRegion"],
  [/Premieres in|live event will begin|is upcoming|has not started/i,"errorUpcoming"],
  [/HTTP Error 404|Video unavailable|This video is unavailable|has been removed|account .*terminated/i,"errorUnavailable"],
  [/No space left on device/i,"errorDiskFull"],
  [/Network is unreachable|Temporary failure in name resolution|getaddrinfo|Name or service not known|Connection (reset|refused|aborted)|Remote end closed|EOF occurred/i,"errorNetwork"],
];
function explainError(text) {
  const raw = String(text||"");
  const known = DOWNLOAD_ERRORS.find(([pattern])=>pattern.test(raw));
  return known ? t(known[1]) : "";
}
function jobError(v) {
  if (!awaitingResolution(v)) { const named=explainError(v.error); return named||t(v.error); }
  const offered=v.offered_resolutions||[];
  const missing=/^\d+$/.test(v.requested_quality)?`${v.requested_quality}p ${t("notOfferedHere")}`:`${t("resolution_choice")}.`;
  return offered.length?`${missing} ${t("availableResolutions")} ${resolutionList(offered)}.`:missing;
}
function pendingCard(v) {
  const label=jobStateLabel(v), waiting=awaitingResolution(v);
  const picture=v.preview_thumbnail;
  return `<article class="card pending-card ${v.state}${waiting?" awaiting":""}" data-video-id="${v.id}">${selectionCheckbox(v)}
    <div class="visual pending-visual" aria-label="${esc(`${jobTitle(v)} · ${label}`)}">
      ${picture?`<img src="${esc(picture)}" alt="" loading="lazy" referrerpolicy="no-referrer" data-hide-broken>`:""}
      ${v.duration?`<span class="timed">${duration(v.duration)}</span>`:""}
      <div class="pending-overlay">${v.state==="running"?jobProgress(v):`<span>${esc(label)}</span>`}</div>
    </div><div class="card-body"><div class="card-text"><h3>${esc(jobTitle(v))}</h3>
      <small>${esc(originName(v))}</small><span class="pending-state">${esc(label)}</span></div>
      ${btn("selectionMenu",t("moreOptions"),"more","flat icon-only",v.id)}</div>
    ${v.error?`<p class="pending-error" title="${esc(v.error)}">${esc(jobError(v))}</p>`:""}
    <div class="pending-actions">${waiting?btn("chooseResolution",t("chooseResolution"),"settings","",v.id):v.state==="failed"?btn("retry",t("retry"),"download","",v.id):""}
      ${v.state!=="cancelling"?btn("cancelDownload",t(v.state==="failed"?"removeDownload":"cancelDownload"),"trash","danger icon-only",v.id):""}</div>
  </article>`;
}
function jobTitle(v) {
  return v.title && v.title !== v.url && v.title !== v.id ? v.title : `${t("youtubeVideo")} · ${v.id}`;
}
function job(v) {
  const waiting=awaitingResolution(v);
  return `<article class="job${waiting?" awaiting":""}" data-video-id="${v.id}">${selectionCheckbox(v)}<div><strong>${esc(jobTitle(v))}</strong><small>${jobStateLabel(v)}</small>
    ${v.state==="running"?jobProgress(v):""}
    ${v.error?`<small title="${esc(v.error)}">${esc(jobError(v))}</small>`:""}</div><aside class="job-actions">
      ${btn("selectionMenu",t("moreOptions"),"more","flat icon-only",v.id)}
      ${waiting?btn("chooseResolution",t("chooseResolution"),"settings","",v.id):v.state==="failed"?`${btn("editRetry",t("editRetry"),"settings","",v.id)}${btn("retry",t("retry"),"","flat",v.id)}`:""}
      ${v.state!=="cancelling"?btn("cancelDownload",t(v.state==="failed"?"removeDownload":"cancelDownload"),"trash","danger",v.id):""}
    </aside></article>`;
}
function jobProgress(v) {
  const phases={prepare:"progressPrepare",video:"progressVideo",audio:"progressAudio",mux:"progressMux",
    thumbnail:"progressThumbnail",publish:"progressPublish"};
  const phase=t(phases[v.progress_phase]||"progressPrepare");
  const known=Number.isFinite(v.percent);
  const label=known?`${v.percent}%${v.progress_estimated?` (${t("progressEstimate")})`:""}`:"";
  return `<div class="job-progress"><div><small>${phase}</small>${known?`<span>${label}</span>`:""}</div>
    <progress max="100" ${known?`value="${v.percent}"`:""} aria-label="${phase}${label?` · ${label}`:""}"></progress></div>`;
}
function removedRow(v) {
  const missing = v.error === "external_media_missing";
  return `<article class="job" data-video-id="${v.id}">${selectionCheckbox(v)}<div><strong>${esc(v.title)}</strong>${missing?`<small>${t(v.error)}</small>`:""}</div><aside class="job-actions">
    ${btn("selectionMenu",t("moreOptions"),"more","flat icon-only",v.id)}
    ${missing?btn("retry",t("downloadAgain"),"download","",v.id):""}
    ${btn("restoreVideo",t("restoreVideo"),"","",v.id)}${btn("removeVideo",t("deleteMedia"),"","flat",v.id)}</aside></article>`;
}

function openSettings() {
  dialog(t("settings"),`<div class="dialog-body">
    <nav class="settings-tabs" aria-label="${t("settings")}">
      <button type="button" data-action="settingsTab" data-value="downloads" aria-pressed="true">${t("downloads")}</button>
      <button type="button" data-action="settingsTab" data-value="interface" aria-pressed="false">${t("interface")}</button>
      <button type="button" data-action="settingsTab" data-value="system" aria-pressed="false">${t("system")}</button>
    </nav>
    <form id="settings-downloads" class="stack"><h3>${t("defaults")}</h3>${prefs(state.settings,false)}
      <p role="alert"></p><button class="accent" type="submit">${t("save")}</button></form>
    <form id="settings-interface" class="stack" hidden><h3>${t("interface")}</h3>
      ${checked("hideShorts",t("hideShorts"),hideShorts)}${checked("hideLives",t("hideLives"),hideLives)}
      <label>${t("themeLabel")}<select name="theme"><option value="dark" ${theme==="dark"?"selected":""}>${t("themeDark")}</option><option value="light" ${theme==="light"?"selected":""}>${t("themeLight")}</option></select></label>
      <label>${t("cardDensity")}<select name="cardDensity"><option value="comfortable" ${cardDensity==="comfortable"?"selected":""}>${t("densityComfortable")}</option><option value="compact" ${cardDensity==="compact"?"selected":""}>${t("densityCompact")}</option></select></label>
      <p class="note">${t("visibilityHelp")}</p><p role="alert"></p><button class="accent" type="submit">${t("save")}</button></form>
    <div id="settings-system" class="stack" hidden>
      <section class="system-card"><h3>${t("backupTitle")}</h3><p class="note">${t("backupHelp")}</p>
        <div class="system-actions"><a class="accent" href="/api/system/backup" download>${t("exportBackup")}</a>
          <button id="restore-backup" type="button">${t("restoreBackup")}</button></div>
        <input id="backup-file" type="file" accept=".jsonl" aria-label="${t("importBackup")}" hidden>
        <label class="check"><input id="backup-redownload" type="checkbox">${t("redownloadMissing")}</label>
        <p class="note">${t("backupRestoreHelp")}</p><p class="note">${t("restoreWarning")}</p>
        <p id="backup-preview"></p><p id="backup-error" role="alert"></p>
        <p id="system-change-status" role="status"></p></section>
      <section class="system-card" id="full-backup-card"><h3>${t("fullBackupTitle")}</h3>
        <p class="note">${t("fullBackupHelp")}</p><p class="note" id="full-backup-location"></p>
        <div class="system-actions">${btn("createFullBackup",t("createFullBackup"),"","accent")}${btn("cancelFullBackup",t("cancelDownload"),"","flat")}</div>
        <div id="full-backup-progress" class="job-progress" hidden><div><small></small><span></span></div><progress max="100"></progress></div>
        <p id="full-backup-status" role="status"></p><p id="full-backup-error" role="alert"></p>
        <ul id="full-backup-list" class="full-backup-list"></ul></section>
      <section class="system-card" id="takeout-card"><h3>${t("takeoutTitle")}</h3>
        <p class="note">${t("takeoutHelp")}</p>
        <div class="system-actions"><button id="takeout-choose" type="button">${t("takeoutChoose")}</button></div>
        <input id="takeout-files" type="file" multiple accept=".zip,.csv,.json,.html" aria-label="${t("takeoutChoose")}" hidden>
        <form id="takeout-form" class="stack" hidden></form>
        <p id="takeout-status" role="status"></p><p id="takeout-error" role="alert"></p></section>
      <section class="system-card"><h3>${t("libraryCheck")}</h3><p class="note">${t("libraryCheckHelp")}</p>
        <form id="library-check-form" class="stack">
          <label class="check"><input type="checkbox" name="repair" checked>${t("libraryRepair")}</label>
          <div id="library-check-progress" class="library-check-progress" hidden><progress max="100" value="0"></progress><span></span></div>
          <p id="library-check-result" role="status"></p><p role="alert"></p>
          <button type="submit">${t("libraryCheck")}</button>
        </form></section>
      <details class="system-card"><summary>${t("resetTitle")}</summary><form id="reset-data-form" class="stack">
        <p class="note">${t("resetHelp")}</p>${checked("disk",t("resetDisk"),false)}
        <label>${t("resetConfirmInput")} <code id="reset-word">RESET</code><input name="confirmation" required maxlength="11" autocomplete="off"></label>
        <p role="alert"></p><button type="submit" class="danger danger-solid">${icon("trash")} ${t("resetTitle")}</button>
      </form></details>
      <section class="system-card"><h3>yt-dlp</h3><p class="note">${t("dependencyHelp")}</p>
        <p id="dependency-status" role="status"></p><p id="dependency-error" role="alert"></p>
        <div class="system-actions">${btn("updateDependency",t("updateDependency"),"","accent")}
        ${btn("restartDependency",t("restartDependency"))}</div></section>
      <section class="system-card"><h3>${t("activityLog")}</h3><div id="system-events"></div></section>
    </div></div>`);
  bind("settings-downloads",async data=>{await api("/settings","PUT",readPrefs(data));await finish();});
  bind("settings-interface",async data=>{
    hideShorts=data.has("hideShorts");hideLives=data.has("hideLives");
    theme=data.get("theme")==="light"?"light":"dark";cardDensity=data.get("cardDensity")==="compact"?"compact":"comfortable";
    localStorage.setItem("gridtube.hideShorts",String(hideShorts));localStorage.setItem("gridtube.hideLives",String(hideLives));
    localStorage.setItem("gridtube.theme",theme);localStorage.setItem("gridtube.cardDensity",cardDensity);
    applyTheme();document.documentElement.dataset.density=cardDensity;
    page=1;prior="";
    if (!visibleKinds().includes(contentKind)) contentKind="videos";
    if (!watchPath()) rememberLibrary();
    await finish();
    if (watchVideo&&get("player")) await loadNext(watchVideo,get("player"));
  });
  // The check runs on the server; this page follows it, also after being reopened.
  const showLibraryCheck = async (status, wasRunning=false) => {
    const form = get("library-check-form");
    if (!form) return;
    const output = get("library-check-result"), bar = get("library-check-progress"), button = form.querySelector("button[type=submit]");
    const running = status.state==="running";
    button.disabled = running;
    bar.hidden = !running;
    if (running) {
      const percent = status.total ? Math.floor(status.done*100/status.total) : 0;
      bar.querySelector("progress").value = percent;
      bar.querySelector("span").textContent = status.total
        ? t("libraryCheckProgress").replace("{done}",status.done).replace("{total}",status.total).replace("{percent}",percent)
        : t("libraryChecking");
      output.textContent = "";
      clearTimeout(libraryCheckTimer);
      libraryCheckTimer = setTimeout(async()=>{ try { await showLibraryCheck(await api("/system/library/check"), true); } catch {} }, 1000);
      return;
    }
    if (status.state==="failed") { output.textContent = t(status.error||"library_check_failed"); return; }
    if (status.state!=="done" || !wasRunning) return;
    const result = status.counts||{};
    const labels = {moved:"libraryMoved",missing:"libraryMissing",restored:"libraryRestored",ambiguous:"libraryAmbiguous",incomplete:"libraryIncomplete",repairing:"libraryRepairing"};
    output.textContent = Object.entries(labels).filter(([key])=>result[key])
      .map(([key,label])=>`${result[key]} ${t(label)}`).join(" · ") || t("libraryCheckEmpty");
    await refresh();
  };
  bind("library-check-form",async data=>{
    get("library-check-result").textContent = "";
    await showLibraryCheck(await api("/system/library/check","POST",{repair:data.has("repair")}), true);
  });
  api("/system/library/check").then(status=>showLibraryCheck(status, status.state==="running")).catch(()=>{});
  const backupFile = get("backup-file"), restoreButton = get("restore-backup");
  const changeStatus = get("system-change-status"), backupError = get("backup-error");
  const storedRestore = sessionStorage.getItem("gridtube.restoreToken");
  if (storedRestore) {
    get("settings-system").dataset.restoreToken = storedRestore;
    restoreButton.disabled = true;
    changeStatus.textContent = t("backupVerifying");
  }
  restoreButton.onclick = () => backupFile.click();
  backupFile.onchange = async () => {
    const file = backupFile.files[0];
    if (!file) return;
    restoreButton.disabled = backupFile.disabled = true;
    backupError.textContent = "";
    changeStatus.textContent = t("backupValidating");
    get("backup-preview").textContent = "";
    try {
      const data = new FormData();
      data.append("backup",file);
      const preview = await api("/system/backup/preview","POST",data);
      if (get("backup-file") !== backupFile) return;
      const summary = `${preview.channel} ${t("channels").toLowerCase()} · ${preview.playlist} ${t("playlists").toLowerCase()} · ${preview.video} ${t("videos").toLowerCase()}`;
      get("backup-preview").textContent = preview.missing ? `${summary}. ${preview.missing} ${t("backupMissingFiles")}.` : summary;
      changeStatus.textContent = t("backupRestoring");
      await applySystemChange("/system/backup/restore",{token:preview.token,redownload_missing:get("backup-redownload").checked});
    } catch (error) {
      changeStatus.textContent = "";
      backupError.textContent = t(error.message);
    } finally {
      backupFile.disabled = false;
      backupFile.value = "";
      restoreButton.disabled = Boolean(sessionStorage.getItem("gridtube.restoreToken"));
    }
  };
  bindFullBackups();
  bindTakeout();
  const reset = get("reset-data-form");
  reset.elements.disk.onchange = () => {
    get("reset-word").textContent = reset.elements.disk.checked ? "RESET MEDIA" : "RESET";
    reset.elements.confirmation.value = "";
  };
  bind("reset-data-form",data=>applySystemChange("/system/reset",{disk:data.has("disk"),confirmation:data.get("confirmation")}));
  const panel = get("settings-system");
  panel.querySelector('[data-action="updateDependency"]').disabled = true;
  panel.querySelector('[data-action="restartDependency"]').hidden = true;
}

async function applySystemChange(path, data) {
  const result = await api(path,"POST",data);
  const panel = get("settings-system");
  if (path === "/system/backup/restore") {
    sessionStorage.setItem("gridtube.restoreToken",data.token);
    sessionStorage.setItem("gridtube.restoreDeadline",String(Date.now()+180000));
    if (panel) panel.dataset.restoreToken = data.token;
  }
  if (!panel) return;
  panel.dataset.maintenance = "1";
  get("system-change-status").textContent = t(result.restarting?"restarting":"maintenanceManual");
  get("restore-backup").disabled = true;
  get("reset-data-form").reset();
  get("reset-word").textContent = "RESET";
  get("system-change-status").scrollIntoView({block:"nearest"});
}

function formatSize(bytes) {
  if (!Number.isFinite(bytes)) return "";
  const units = ["B","KB","MB","GB","TB"];
  let value = bytes, unit = 0;
  while (value >= 1024 && unit < units.length-1) { value /= 1024; unit += 1; }
  return `${new Intl.NumberFormat(locale,{maximumFractionDigits:unit>2?1:0}).format(value)} ${units[unit]}`;
}

function bindFullBackups() {
  const card = get("full-backup-card");
  card.querySelector('[data-action="cancelFullBackup"]').hidden = true;
  card.addEventListener("click", async event => {
    const button = event.target.closest("button[data-full]");
    const action = event.target.closest("[data-action]")?.dataset.action;
    const error = get("full-backup-error");
    try {
      if (action === "createFullBackup") {
        if (!window.confirm(t("fullBackupConfirm"))) return;
        event.stopPropagation();
        error.textContent = "";
        await api("/system/full-backups","POST",{});
      } else if (action === "cancelFullBackup") {
        event.stopPropagation();
        await api("/system/full-backups/cancel","POST",{});
      } else if (button?.dataset.full === "restore") {
        if (!window.confirm(t("fullRestoreConfirm"))) return;
        error.textContent = "";
        sessionStorage.setItem("gridtube.fullRestore",button.dataset.name);
        await api(`/system/full-backups/${encodeURIComponent(button.dataset.name)}/restore`,"POST",{});
      } else if (button?.dataset.full === "delete") {
        if (!window.confirm(t("fullBackupDeleteConfirm"))) return;
        await api(`/system/full-backups/${encodeURIComponent(button.dataset.name)}`,"DELETE",{});
      } else return;
    } catch (failure) {
      if (button?.dataset.full === "restore") sessionStorage.removeItem("gridtube.fullRestore");
      error.textContent = t(failure.message);
    }
    await pollFullBackups();
  }, true);
  pollFullBackups();
}

async function pollFullBackups() {
  const card = get("full-backup-card");
  if (!card || card.dataset.fetching) return;
  card.dataset.fetching = "1";
  try {
    const status = await api("/system/full-backups");
    if (!card.isConnected) return;
    const {job} = status, running = job.state === "running";
    get("full-backup-location").textContent = `${t("fullBackupFolder")} ${status.location}`
      + (Number.isFinite(status.free_bytes) ? ` · ${t("freeSpace")} ${formatSize(status.free_bytes)}` : "");
    card.querySelector('[data-action="createFullBackup"]').disabled = running;
    card.querySelector('[data-action="cancelFullBackup"]').hidden = !running;
    const progress = get("full-backup-progress");
    progress.hidden = !running;
    if (running) {
      const phase = t(job.phase === "copying" ? job.kind === "restore" ? "fullRestoreCopying" : "fullBackupCopying"
        : job.phase === "checking" ? "backupValidating" : "fullBackupPreparing");
      progress.querySelector("small").textContent = phase;
      progress.querySelector("span").textContent = job.total ? `${formatSize(job.done)} / ${formatSize(job.total)}` : "";
      const bar = progress.querySelector("progress");
      if (job.total) bar.value = Math.min(100, Math.floor(job.done*100/job.total)); else bar.removeAttribute("value");
    }
    const pendingRestore = sessionStorage.getItem("gridtube.fullRestore");
    get("full-backup-status").textContent = running ? "" : job.state === "failed" ? "" :
      job.state === "cancelled" ? t("fullBackupCancelled") : job.state === "done" && job.kind === "backup" ? t("full_backup_created") : "";
    get("full-backup-error").textContent = job.state === "failed" ? t(job.error || "full_backup_failed") : get("full-backup-error").textContent;
    if (pendingRestore && job.kind === "restore" && job.name === pendingRestore && job.state !== "running") {
      sessionStorage.removeItem("gridtube.fullRestore");
      if (job.state === "done" && job.preview) {
        const preview = job.preview;
        const summary = `${preview.channel} ${t("channels").toLowerCase()} · ${preview.playlist} ${t("playlists").toLowerCase()} · ${preview.video} ${t("videos").toLowerCase()}`;
        get("backup-preview").textContent = preview.missing ? `${summary}. ${preview.missing} ${t("backupMissingFiles")}.` : summary;
        get("system-change-status").textContent = t("backupRestoring");
        await applySystemChange("/system/backup/restore",{token:preview.token,redownload_missing:get("backup-redownload").checked});
      }
    }
    const signature = JSON.stringify([status.backups,running]);
    const list = get("full-backup-list");
    if (list.dataset.rendered !== signature) {
      const date = new Intl.DateTimeFormat(locale,{dateStyle:"short",timeStyle:"medium"});
      list.innerHTML = status.backups.length ? status.backups.map(item=>`<li><div><strong>${esc(date.format((item.created||0)*1000))}</strong>
        <small>${item.videos} ${t("videos").toLowerCase()} · ${formatSize(item.bytes)}</small></div>
        <div class="system-actions"><button type="button" data-full="restore" data-name="${esc(item.name)}" ${running?"disabled":""}>${t("restoreBackup")}</button>
        <button type="button" class="flat danger" data-full="delete" data-name="${esc(item.name)}" ${running?"disabled":""}>${t("deleteBackup")}</button></div></li>`).join("")
        : `<li class="note">${t("fullBackupNone")}</li>`;
      list.dataset.rendered = signature;
    }
  } catch {
    /* The regular system poll reports when GridTube is unavailable. */
  } finally {
    delete card.dataset.fetching;
  }
}

function bindTakeout() {
  const files = get("takeout-files"), form = get("takeout-form");
  const status = get("takeout-status"), error = get("takeout-error");
  get("takeout-choose").onclick = () => files.click();
  files.onchange = async () => {
    if (!files.files.length) return;
    const data = new FormData();
    for (const file of files.files) data.append("files",file);
    files.value = "";
    error.textContent = "";
    form.hidden = true;
    status.textContent = t("takeoutReading");
    try {
      const preview = await api("/takeout/preview","POST",data);
      status.textContent = "";
      const playlistRows = preview.playlists.map(item=>`<label class="check"><input type="checkbox" name="playlist" value="${esc(item.key)}" checked>
        ${esc(item.title)} <small>${t("takeoutCount").replace("{total}",item.total).replace("{present}",item.present)}</small></label>`).join("");
      form.innerHTML = `<fieldset><legend>${t("takeoutChannels")}</legend>
          ${preview.subscriptions.total ? `${checked("channels",t("takeoutAddChannels").replace("{count}",preview.subscriptions.new).replace("{total}",preview.subscriptions.total),preview.subscriptions.new>0)}
          ${checked("auto",t("auto"),true)}<p class="note">${t("takeoutChannelsHelp")}</p>` : `<p class="note">${t("takeoutNothing")}</p>`}</fieldset>
        <fieldset><legend>${t("playlists")}</legend>${playlistRows || `<p class="note">${t("takeoutNothing")}</p>`}
          ${preview.playlists.length ? `<p class="note">${t("takeoutPlaylistsHelp")}</p>` : ""}</fieldset>
        <fieldset><legend>${t("takeoutHistory")}</legend>
          ${preview.history.total ? `<p class="note">${t("takeoutCount").replace("{total}",preview.history.total).replace("{present}",preview.history.present)}</p>
          ${checked("history_watched",t("takeoutMarkWatched"),true)}${checked("history_download",t("takeoutDownloadHistory").replace("{count}",preview.history.total-preview.history.present),false)}
          <p class="note">${t("takeoutHistoryHelp")}</p>` : `<p class="note">${t("takeoutNothing")}</p>`}</fieldset>
        <p role="alert"></p><button class="accent" type="submit">${t("takeoutImport")}</button>`;
      form.hidden = false;
      form.onsubmit = async event => {
        event.preventDefault();
        const values = new FormData(form);
        const submit = form.querySelector('button[type="submit"]');
        submit.disabled = true;
        try {
          const result = await api("/takeout/import","POST",{token:preview.token,channels:values.has("channels"),auto:values.has("auto"),
            playlists:values.getAll("playlist"),history_watched:values.has("history_watched"),history_download:values.has("history_download")});
          form.hidden = true;
          status.textContent = t("takeoutDone").replace("{channels}",result.channels).replace("{playlists}",result.playlists)
            .replace("{queued}",result.queued).replace("{present}",result.present).replace("{watched}",result.watched);
          await refresh();
        } catch (failure) {
          form.querySelector('[role="alert"]').textContent = t(failure.message);
          submit.disabled = false;
        }
      };
    } catch (failure) {
      status.textContent = "";
      error.textContent = t(failure.message);
    }
  };
}

function settingsTab(panel) {
  get("settings-downloads").hidden = panel!=="downloads";
  get("settings-interface").hidden = panel!=="interface";
  get("settings-system").hidden = panel!=="system";
  for (const tab of modal.querySelectorAll('[data-action="settingsTab"]')) {
    tab.setAttribute("aria-pressed",String(tab.dataset.value===panel));
  }
  if (panel==="system") { pollSystem(); pollFullBackups(); }
}

async function pollSystem() {
  const panel = get("settings-system");
  if (document.hidden || !modal.open || !panel || panel.hidden || panel.dataset.fetching) return;
  panel.dataset.fetching = "1";
  const status = get("dependency-status"), alert = get("dependency-error"), history = get("system-events");
  const restart = panel.querySelector('[data-action="restartDependency"]');
  const update = panel.querySelector('[data-action="updateDependency"]');
  const restartUntil = Number(panel.dataset.restartUntil || 0);
  try {
    const result = await api("/system");
    if (!panel.isConnected) return;
    const {active,bundled,pending,problem,updating,can_restart} = result.yt_dlp;
    const waiting = restartUntil>Date.now() && pending;
    if (!waiting) delete panel.dataset.restartUntil;
    update.disabled = updating || Boolean(waiting);
    restart.disabled = update.disabled;
    restart.hidden = !(pending && can_restart);
    status.textContent = [t("activeVersion")+" "+active, t("bundledVersion")+" "+bundled,
      pending && t("dependencyReady")+" "+pending, waiting && t("restarting"),
      updating && !waiting && t("dependencyChecking"), pending && !can_restart && t("restartPending")].filter(Boolean).join(" · ");
    const lastUpdate = result.events.find(event=>event.area==="dependency");
    alert.textContent = t(problem || (lastUpdate?.severity==="error" ? lastUpdate.code : "")) || "";
    const restoreToken = panel.dataset.restoreToken;
    if (restoreToken) {
      const restored = await api(`/system/backup/status/${encodeURIComponent(restoreToken)}`);
      if (!panel.isConnected) return;
      const expired = Date.now() > Number(sessionStorage.getItem("gridtube.restoreDeadline") || 0);
      if (["verified","failed"].includes(restored.status) || expired && restored.status === "unknown") {
        get("system-change-status").textContent = t(restored.status === "verified" ? "backup_restored"
          : restored.status === "failed" ? "backup_restore_failed" : "backup_result_unknown");
        sessionStorage.removeItem("gridtube.restoreToken");
        sessionStorage.removeItem("gridtube.restoreDeadline");
        delete panel.dataset.restoreToken;
        delete panel.dataset.maintenance;
        get("restore-backup").disabled = false;
        refresh().catch(()=>{});
      } else {
        get("system-change-status").textContent = t(restored.status === "pending"
          ? can_restart ? "restarting" : "maintenanceManual" : "backupVerifying");
      }
    } else if (panel.dataset.maintenance && !result.maintenance_pending) {
      delete panel.dataset.maintenance;
      const event = result.events.find(entry=>entry.area==="system");
      get("system-change-status").textContent = t(event?.code || "done");
      get("restore-backup").disabled = false;
      refresh().catch(()=>{});
    }
    if (get("full-backup-card")) pollFullBackups();
    const signature = JSON.stringify(result.events);
    if (history.dataset.rendered!==signature) {
      const date = new Intl.DateTimeFormat(locale,{dateStyle:"short",timeStyle:"medium"});
      history.innerHTML = result.events.length ? `<ul class="system-events">${result.events.map(event=>
        `<li class="${event.severity==="error"?"system-error":event.severity==="warning"?"system-warning":""}"><time>${date.format(event.timestamp*1000)}</time>
        <strong>${esc(t(event.code))}</strong>${event.code==="download_failed"&&explainError(event.detail)?`<span class="event-explained">${esc(explainError(event.detail))}</span>`:""}${event.detail&&!["backup_restored","backup_restore_failed"].includes(event.code)?`<pre>${esc(event.detail)}</pre>`:""}</li>`).join("")}</ul>` :
        `<p class="note">${t("noActivity")}</p>`;
      history.dataset.rendered = signature;
    }
  } catch {
    alert.textContent = t(restartUntil>Date.now()?"restarting":"systemUnavailable");
  } finally {
    delete panel.dataset.fetching;
  }
}

async function runMaintenance(restart) {
  const panel = get("settings-system"), alert = get("dependency-error");
  if (!panel || (restart && !window.confirm(t("restartConfirm")))) return;
  const buttons = [...panel.querySelectorAll("button")];
  buttons.forEach(button=>button.disabled=true);
  try {
    await api(`/system/yt-dlp${restart?"/restart":""}`,"POST",{});
    if (restart) panel.dataset.restartUntil = String(Date.now()+45000);
    await pollSystem();
  } catch (error) {
    alert.textContent=t(error.message);
    buttons.forEach(button=>button.disabled=false);
  }
}
function dialog(title, html, css="") {
  closeSelectionMenu();
  catalog = null;
  if (modal.open) modal.close();
  modal.className = css;
  modal.innerHTML = `<header class="dialog-head"><h2>${esc(title)}</h2>${btn("close",t("close"),"close","flat icon-only")}</header>${html}`;
  modal.showModal();
}
function bind(id, handler) {
  get(id).onsubmit = async event => {
    event.preventDefault();
    const submit = event.submitter, form = event.currentTarget, alert = form.querySelector("[role=alert]");
    if (submit) submit.disabled = true;
    if (alert) alert.textContent = "";
    try { await handler(new FormData(form)); }
    catch (error) { if (alert) alert.textContent = t(error.message); else flash(t(error.message)); }
    finally {
      if (submit) submit.disabled = false;
      if (catalog && form.id==="catalog-form") selection();
    }
  };
}
const field = (key,value="",attrs="") => `<label>${t(key)}<input name="${key}" value="${esc(value)}" ${attrs}></label>`;
const option = (key,name,selected) => `<option value="${esc(key)}" ${key===selected?"selected":""}>${esc(name)}</option>`;
const select = (key,name,items,selected) => `<label>${name}<select name="${key}" aria-label="${esc(name)}">${items.map(([k,n])=>option(k,n,selected)).join("")}</select></label>`;
const checked = (key,name,value) => `<label class="check"><input name="${key}" type="checkbox" ${value?"checked":""}>${name}</label>`;
function simple(title,html,action,handler) {
  dialog(t(title),`<form id="simple" class="dialog-body">${html}<p role="alert"></p><button class="accent" type="submit">${t(action)}</button></form>`);
  bind("simple",handler);
}
// Languages YouTube offers for audio and subtitles; names come from the browser in the interface language.
const LANGUAGE_CODES = ["af","sq","am","ar","hy","az","eu","be","bn","bs","bg","my","ca","ceb","zh-Hans","zh-Hant","co","hr","cs","da","nl","en","eo","et","fil","fi","fr","gl","ka","de","el","gu","ht","ha","haw","he","hi","hmn","hu","is","ig","id","ga","it","ja","jv","kn","kk","km","rw","ko","ku","ky","lo","la","lv","lt","lb","mk","mg","ms","ml","mt","mi","mr","mn","ne","no","ny","or","ps","fa","pl","pt-BR","pt-PT","pa","ro","ru","sm","gd","sr","st","sn","sd","si","sk","sl","so","es","su","sw","sv","tg","ta","tt","te","th","tr","tk","uk","ur","ug","uz","vi","cy","fy","xh","yi","yo","zu"];
function languageChoices(...current) {
  const codes=[...new Set([...LANGUAGE_CODES,...current.filter(code=>typeof code==="string"&&code&&!["original","none","both"].includes(code))])];
  return codes.map(code=>[code,languageName(code)]).sort((a,b)=>a[1].localeCompare(b[1],locale));
}
function prefs(values,local,{single=false,inherited={},inheritLabel=t("inherit")}={}) {
  const languages=languageChoices(values.audio,values.subtitles,inherited.audio,inherited.subtitles);
  const choices = {
    download_mode:[["compact",t("compact")],["original",t("originalQuality")]],
    quality:["360","480","720","1080","1440","2160","best"].map(q=>[q,q==="best"?t(q):`${q}p`]),
    shorts:["include","exclude","only"].map(k=>[k,t(k)]),
    lives:[["include",t("includeLives")],["exclude",t("excludeLives")],["only",t("onlyLives")]],
    audio:[["original",t("original")],...languages],
    subtitles:[["none",t("none")],["both",t("both")],...languages],
    auto_subtitles:[["true",t("yes")],["false",t("no")]],
    quality_fallback:[["ask","resolutionAsk"],["below","resolutionBelow"],["above","resolutionAbove"]].map(([k,label])=>[k,t(label)])
  };
  if (single) { delete choices.shorts;delete choices.lives; }
  // Channels have no rule of their own; a single download can pick one, starting from the global preference.
  if (local&&!single) delete choices.quality_fallback;
  const numericField=(key,label,placeholder,help)=>`<label>${t(label)}<input type="number" min="0" max="1000000" step="1"
    name="pref_${key}" value="${esc(local?(values[key]??""):(values[key]||""))}" placeholder="${esc(placeholder)}"><small class="note">${help}</small></label>`;
  const durationDefault=local?`${inheritLabel} · ${inherited.max_duration?`${inherited.max_duration} min`:t("noLimit")}`:t("noLimit");
  const numericFields=single?"":numericField("max_duration","maxDuration",durationDefault,t("durationHelp"))+
    (local?"":numericField("auto_delete_days","autoDeleteDays",t("never"),t("autoDeleteHelp"))+
      numericField("new_badge_days","newBadgeDays",t("untilOpened"),t("newBadgeHelp")));
  return `<div class="cols prefs-grid">${Object.entries(choices).map(([key,items])=>{
    const inheritedChoice = items.find(([value])=>value===String((key==="quality_fallback"?state.settings:inherited)[key]))?.[1];
    const baseLabel = key==="quality_fallback" ? t("inherit") : inheritLabel;
    const inheritedOption = inheritedChoice ? `${baseLabel} · ${inheritedChoice}` : baseLabel;
    // The per-download rule is sent apart from the capture preferences.
    if (key==="quality_fallback"&&single) return select("quality_fallback",t("qualityFallbackLabel"),[["",inheritedOption],...items],"");
    return select(`pref_${key}`,t(key==="auto_subtitles"?"autoSub":key==="quality_fallback"?"qualityFallbackLabel":key),
      local?[["",inheritedOption],...items]:items,String(values[key]??""));
  }).join("")}${numericFields}</div>${single?`<small class="note">${t("resolutionHelp")}</small>`:
    `<details class="prefs-help"><summary>${t("downloadPreferencesHelp")}</summary><p class="note">${t("resolutionHelp")} ${t("livesHelp")}</p></details>`}`;
}
function readPrefs(data) {
  return Object.fromEntries([...data].filter(([k,v])=>k.startsWith("pref_")&&v!=="")
    .map(([k,v])=>[k.slice(5),k==="pref_auto_subtitles"?v==="true":
      ["pref_max_duration","pref_auto_delete_days","pref_new_badge_days"].includes(k)?Number(v):v]));
}
function channels(inbox=t("inbox")) { return [["",inbox],...state.channels.map(c=>[c.id,c.name])]; }

function videoCaptureFields(channelId, values={}) {
  const channel = channelOf(channelId);
  const inherited = {...state.settings,...channel?.overrides};
  return prefs(values,true,{single:true,inherited,inheritLabel:t(channel?"useChannel":"inherit")});
}
// Resolutions YouTube offers, kept for the page session so a selection is not looked up twice.
const knownResolutions = new Map();
const watchUrl = id => `https://www.youtube.com/watch?v=${id}`;
async function lookupResolutions(url) {
  const {id,resolutions} = await api("/resolutions","POST",{url});
  knownResolutions.set(id,resolutions);
  return resolutions;
}
function lacksResolution(quality, offered) {
  return /^\d+$/.test(quality)&&offered.length>0&&!offered.includes(Number(quality));
}
const qualityLabel = quality => quality==="best"?t("best"):`${quality}p`;
const resolutionNotes = `<p class="note resolution-status" role="status" hidden></p><p class="resolution-warning" role="status" hidden></p>`;
function showNote(element, text) { element.textContent=text; element.hidden=!text; }
// Only limits that work are listed. When the default or an earlier pick would not work,
// nothing is selected and the download stays blocked until the user chooses.
function resolutionOptions(control, {inheritLabel, inheritWorks, values, picked}) {
  const choices=[...(inheritWorks?[["",inheritLabel]]:[]),...values.map(value=>[String(value),`${value}p`]),["best",t("best")]];
  const selected=picked?(choices.some(([value])=>value===picked)?picked:"choose"):inheritWorks?"":"choose";
  const placeholder=selected==="choose"?`<option value="choose" disabled selected>${esc(t("pickResolution"))}</option>`:"";
  control.innerHTML=placeholder+choices.map(([value,label])=>option(value,label,selected)).join("");
}
const commonResolutions = lists => lists.length?lists.reduce((common,list)=>common.filter(value=>list.includes(value))):[];
// Replaces a download form's fixed resolution list with what the pasted video actually offers.
function resolutionPicker(form, channelId, address, picked="") {
  let offered=null, url="", sequence=0, checking=false;
  const status=form.querySelector(".resolution-status"), warning=form.querySelector(".resolution-warning");
  const submit=form.querySelector('[type="submit"]');
  const youtube=/^https?:\/\/([\w-]+\.)?(youtube\.com|youtu\.be)\/./i;
  const paint=()=>{
    const control=form.elements.pref_quality;
    if (!control) return;
    const channel=channelOf(channelId()), inherited=String({...state.settings,...channel?.overrides}.quality);
    const lacking=Boolean(offered)&&lacksResolution(inherited,offered);
    // Until the video has been listed, nothing is known to be missing.
    const values=offered||[...new Set([360,480,720,1080,1440,2160,Number(picked)||360])].sort((a,b)=>a-b);
    resolutionOptions(control,{inheritLabel:`${t(channel?"useChannel":"inherit")} · ${qualityLabel(inherited)}`,
      inheritWorks:!lacking,values,picked});
    const missing=control.value==="choose";
    showNote(warning,missing?`${lacking?`${inherited}p ${t("notOfferedHere")} `:""}${t("pickToRelease")}`:"");
    submit.disabled=missing||checking&&(control.value||inherited)!=="best";
  };
  const check=async()=>{
    const next=address().trim();
    if (next===url) return paint();
    url=next; offered=null; checking=youtube.test(next); const current=++sequence;
    showNote(status,checking?t("checkingResolutions"):"");
    paint();
    if (!checking) return;
    let failure="";
    try {
      const resolutions=await lookupResolutions(next);
      if (current!==sequence||!form.isConnected) return;
      offered=resolutions.length?resolutions:null;
    } catch (error) {
      if (current!==sequence||!form.isConnected) return;
      failure=error.message==="invalid_url"?"":t("resolutions_unavailable");
    }
    checking=false;
    showNote(status,failure);
    paint();
  };
  const later=debounced(check);
  const input=()=>{
    const next=address().trim();
    if (next!==url&&youtube.test(next)) submit.disabled=true;
    later();
  };
  form.addEventListener("change",event=>{
    if (event.target.name!=="pref_quality") return;
    picked=event.target.value;
    paint();
  });
  return {check,paint,input};
}
function downloadByLink() {
  const channel = scope.startsWith("channel:") ? scope.slice(8) : "";
  let preview = null;
  simple("addLink",`<fieldset class="link-kind"><legend>${t("linkKind")}</legend>
      <label><input type="radio" name="linkKind" value="video" checked><span>${icon("play")} ${t("linkVideo")}</span></label>
      <label><input type="radio" name="linkKind" value="playlist"><span>${icon("list")} ${t("linkPlaylist")}</span></label></fieldset>
    ${field("url","","type=url required")}
    <p class="note" id="link-kind-note">${t("linkVideoNote")}</p>
    ${select("channel",t("channel"),channels(),channel)}
    <fieldset class="capture-options"><legend>${t("videoOptions")}</legend>
      <p class="note">${t("videoOptionsNote")}</p>
      <div id="link-options">${videoCaptureFields(channel)}</div>${resolutionNotes}
    </fieldset>
    <section id="playlist-preview" class="playlist-preview" aria-live="polite" hidden></section>`,"addLink",async data=>{
      const url=data.get("url"), target=data.get("channel"), overrides=readPrefs(data);
      if (data.get("linkKind")!=="playlist") {
        const {queued} = await api("/downloads","POST",{url,channel:target,overrides,quality_fallback:data.get("quality_fallback")||null});
        return finish(t(queued?"queued":"saved"));
      }
      // The first press lists the playlist; the second one downloads only what is missing.
      if (!preview || preview.url!==url.trim()) {
        paintPreview(null);
        preview = {...await api("/playlist-downloads/preview","POST",{url}), url:url.trim()};
        return paintPreview(preview);
      }
      const result = await api("/playlist-downloads","POST",{url,channel:target,overrides,
        quality_fallback:data.get("quality_fallback")||null});
      await finish([fill(result.created?"playlistCreated":"playlistUpdated",{name:result.playlist.name}),
        result.queued?`${result.queued} ${t("queued")}`:t("playlistNothingMissing"),
        result.blocked?`${t("blockedDownloads")} · ${result.blocked}`:""].filter(Boolean).join(" · "));
    });
  const form = get("simple");
  const submit = form.querySelector('[type="submit"]');
  const kind = () => form.elements.linkKind.value;
  const picker = resolutionPicker(form,()=>form.elements.channel.value,()=>kind()==="video"?form.elements.url.value:"");
  const stateLabel = {ready:"playlistStateReady",queued:"playlistStateQueued",removed:"playlistStateRemoved",missing:"playlistStateMissing"};
  function paintPreview(data) {
    const box = get("playlist-preview");
    box.hidden = kind()!=="playlist" || !data;
    submit.textContent = !data ? t(kind()==="playlist"?"checkPlaylist":"addLink")
      : data.missing ? fill("downloadPlaylistMissing",{count:data.missing}) : t(data.playlist?"updatePlaylist":"createPlaylist");
    if (!data) { box.replaceChildren(); return; }
    box.innerHTML = `<h3>${esc(data.title)}</h3>
      <p class="note">${esc(fill("playlistSummary",{total:data.total,present:data.ready+data.queued,missing:data.missing}))}
        ${data.removed?` · ${esc(fill("playlistRemovedCount",{count:data.removed}))}`:""}</p>
      ${data.playlist?`<p class="note">${esc(fill("playlistLinked",{name:data.playlist.name}))}</p>`:""}
      <ol class="playlist-preview-list"></ol>`;
    paintResolutions(data);
  }
  function paintResolutions(data) {
    if (preview!==data) return;
    get("playlist-preview").querySelector(".playlist-preview-list").innerHTML=data.entries.map(entry=>
      `<li class="${entry.state}"><span>${esc(entry.title)}</span><small>${entry.duration?`${duration(entry.duration)} · `:""}${t(stateLabel[entry.state])}</small></li>`).join("");
  }
  const changeKind = () => {
    const playlist = kind()==="playlist";
    get("link-kind-note").textContent = t(playlist?"linkPlaylistNote":"linkVideoNote");
    preview = null;
    paintPreview(null);
    picker.input();
  };
  for (const radio of form.elements.linkKind) radio.onchange = changeKind;
  form.elements.url.oninput = event => {
    // A link to a playlist page can only mean the playlist.
    if (/[?&]list=/.test(form.elements.url.value) && /\/playlist\b/.test(form.elements.url.value) && kind()!=="playlist") {
      form.elements.linkKind.value = "playlist";
      return changeKind();
    }
    if (preview) { preview = null; paintPreview(null); }
    picker.input(event);
  };
  form.elements.channel.onchange = event=>{
    const values = readPrefs(new FormData(form));
    get("link-options").innerHTML = videoCaptureFields(event.target.value,values);
    picker.paint();
  };
}
function editRetry(item) {
  if (!item || item.state!=="failed") return;
  simple("editRetry",`<strong class="wrap">${esc(jobTitle(item))}</strong>
    <fieldset class="capture-options"><legend>${t("videoOptions")}</legend>
      <p class="note">${t("videoOptionsNote")}</p>${videoCaptureFields(item.channel_id,item.capture_overrides)}${resolutionNotes}
    </fieldset>`,"retry",async data=>{
      await api(`/videos/${item.id}/retry`,"POST",{overrides:readPrefs(data),quality_fallback:data.get("quality_fallback")||null});
      await finish(t("queuedState"));
    });
  resolutionPicker(get("simple"),()=>item.channel_id,()=>watchUrl(item.id),item.capture_overrides?.quality||"").check();
}
function redownloadWithOptions(item) {
  if (!item || item.state!=="ready") return;
  simple("redownloadOptions",`<strong class="wrap">${esc(item.title)}</strong>
    <p class="note">${t("redownloadOptionsNote")}</p>
    <fieldset class="capture-options"><legend>${t("videoOptions")}</legend>
      ${videoCaptureFields(item.channel_id,item.capture_overrides||{})}${resolutionNotes}
    </fieldset>`,"redownload",async data=>{
      await api(`/videos/${item.id}/redownload`,"POST",{overrides:readPrefs(data),quality_fallback:data.get("quality_fallback")||null});
      await finish(t("redownloadQueued"));
    });
  resolutionPicker(get("simple"),()=>item.channel_id,()=>watchUrl(item.id),item.capture_overrides?.quality||"").check();
}
// One video or many: offer what they really have and requeue them with the new limit.
function changeResolution(items, everything=false) {
  const targets=items.filter(canChangeResolution);
  if (!targets.length) return;
  const single=targets.length===1&&!everything;
  simple("changeResolution",`<strong class="wrap">${esc(single?jobTitle(targets[0]):everything?t("awaitingBanner"):selectionCount(targets.length))}</strong>
    ${single&&awaitingResolution(targets[0])?`<p class="resolution-warning">${esc(jobError(targets[0]))}</p>`:""}
    <label>${t("newResolution")}<select name="quality" required disabled></select></label>
    <p class="note resolution-status" role="status" hidden></p>`,"save",async data=>{
      const quality=data.get("quality");
      const {changed,skipped}=await api("/videos/resolution","POST",
        everything?{all:true,quality}:{ids:targets.map(v=>v.id),quality});
      selectedVideos.clear();
      await finish(single&&changed?t("queuedState"):[`${changed} ${t("changedCount")}`,
        skipped?`${skipped} ${t("skippedUnchanged")}`:""].filter(Boolean).join(" · "));
    });
  const form=get("simple"), control=form.elements.quality, status=form.querySelector(".resolution-status");
  const submit=form.querySelector('[type="submit"]');
  submit.disabled=true;
  const stored=v=>awaitingResolution(v)&&v.offered_resolutions?.length?v.offered_resolutions:null;
  // A single video is listed again, because YouTube may have finished processing more resolutions.
  const offeredOf=v=>single?knownResolutions.get(v.id)??stored(v):stored(v)??knownResolutions.get(v.id);
  if (single) knownResolutions.delete(targets[0].id);
  (async()=>{
    const unchecked=(single?targets:targets.filter(v=>!offeredOf(v))).slice(0,resolutionLookupLimit);
    for (const [index,video] of unchecked.entries()) {
      showNote(status,`${t("checkingResolutions")} ${index+1}/${unchecked.length}`);
      try { await lookupResolutions(watchUrl(video.id)); } catch { /* Listed below as not checked. */ }
      if (!form.isConnected) return;
    }
    const lists=targets.map(offeredOf).filter(list=>list?.length);
    const common=commonResolutions(lists);
    const choices=common.map(value=>[String(value),`${value}p`]);
    const relative=!single&&targets.every(awaitingResolution);
    if (relative) choices.unshift(["below",t("highestBelow")],["above",t("closestAbove")]);
    choices.push(["best",t("best")]);
    const requested=Number(targets[0].requested_quality);
    const preferred=relative?"below":single&&common.length&&requested?String(common.includes(requested)?requested:
      common.filter(value=>value<requested).at(-1)??common.find(value=>value>requested)):"best";
    control.innerHTML=choices.map(([value,label])=>option(value,label,preferred)).join("");
    control.disabled=false; submit.disabled=false;
    const missed=targets.length-lists.length;
    showNote(status,missed?`${missed} ${t("notChecked")}`:"");
  })();
}
async function finish(message=t("done")) {
  modal.close();
  flash(message);
  await refresh();
}
function editChannel(channel, videoId) {
  let createdId = null;
  const organization = `<fieldset class="channel-section"><legend>${t("channelOrganization")}</legend>
    <p class="note">${t("channelOrganizationHelp")}</p>${field("name",channel?.name,"required maxlength=100")}
    <small class="note">${t("channelNameHelp")}</small>
    <label>${t("tags")}<input name="tags" maxlength="960" value="${esc((channel?.tags||[]).join(", "))}" placeholder="${t("tagsPlaceholder")}"></label>
    <small class="note">${t("tagsHelp")}</small>
    ${checked("listed",t("showInSidebar"),channel?channel.listed!==0:true)}<small class="note">${t("showInSidebarHelp")}</small></fieldset>`;
  const source = channel?.source ? `<fieldset class="channel-section"><legend>${t("channelSource")}</legend>
    <p class="note">${t("channelSourceHelp")}</p>${field("channelUrl",channel.source,"type=url")}
    ${checked("auto",t("auto"),channel.auto)}<small class="note">${t("autoNote")}</small></fieldset>` : "";
  const presentation = `<fieldset class="channel-section"><legend>${t("channelPresentation")}</legend>
    <p class="note">${t("channelPresentationHelp")}</p>
    <label>${t("channelDescription")}<textarea name="description" maxlength="5000" rows="3">${esc(channel?.custom_description||"")}</textarea></label>
    ${!channel?.source?`<small class="note">${t("channelAppearanceHelp")}</small>${collectionFields(channel,"folder")}`:""}</fieldset>`;
  const titleFilter = channel?.source ? `<label>${t("titleFilter")}<input name="titleFilter" maxlength="120" value="${esc(channel.title_filter||"")}" placeholder="${t("titleExample")}"></label><small class="note">${t("titleFilterHelp")}</small>` : "";
  const downloads = `<fieldset class="channel-section"><legend>${t("channelDownloadSection")}</legend>
    <p class="note">${t("channelDownloadHelp")} ${t("resolutionWaitNote")}</p>${titleFilter}
    ${prefs(channel?.overrides||{},true,{inherited:state.settings})}</fieldset>`;
  simple(channel?"edit":"localChannel",organization+source+presentation+downloads,"save",async data=>{
    const result=createdId?{id:createdId}:await api(channel?`/channels/${channel.id}`:"/channels",channel?"PUT":"POST",
      {name:data.get("name"),overrides:readPrefs(data),auto:data.has("auto"),description:data.get("description"),
        title_filter:data.get("titleFilter") ?? channel?.title_filter ?? "",
        ...(!channel?.source?{appearance:readAppearance(data)}:{}),
        tags:data.get("tags").split(",").map(tag=>tag.trim()).filter(Boolean),
        listed:data.has("listed"),...(channel?{source:data.get("channelUrl")}:{})});
    if (videoId) {
      createdId=result.id;
      if (Array.isArray(videoId)) { await api("/videos/move","POST",{ids:videoId,channel:createdId}); selectedVideos.clear(); }
      else await api(`/videos/${videoId}/move`,"POST",{channel:createdId});
    }
    await finish();
  });
  if (channel) get("simple").insertAdjacentHTML("afterend",`<div class="dialog-body channel-delete-action">
    ${btn("deleteChannel",t("deleteChannel"),"trash","",channel.id)}</div>`);
}
function collectionFields(collection, fallback="list") {
  const style = collection?.appearance || {icon:fallback,color:"#bebebe"};
  const glyph = collectionIcons.some(([name])=>name===style.icon) ? style.icon : fallback;
  const color = /^#[a-f\d]{6}$/i.test(style.color) ? style.color : "#bebebe";
  return `<fieldset class="collection-picker" style="--collection-color:${color}"><legend>${t("collectionAppearance")}</legend>
    <div class="collection-icons">${collectionIcons.map(([name,label])=>`<label title="${t(label)}">
      <input type="radio" name="collectionIcon" value="${name}" aria-label="${t(label)}" ${name===glyph?"checked":""}>
      <span>${icon(name)}</span></label>`).join("")}</div>
    <label class="collection-color">${t("collectionColor")}<input type="color" name="collectionColor" value="${color}"></label>
  </fieldset>`;
}
function readAppearance(data) {
  return {icon:data.get("collectionIcon"),color:data.get("collectionColor")};
}
function editPlaylist(playlist, videoId) {
  const organization=`<fieldset class="channel-section"><legend>${t("playlistOrganization")}</legend>
    <p class="note">${t("playlistOrganizationHelp")}</p>${field("playlistName",playlist?.name||"","required maxlength=100")}
    <small class="note">${t("playlistNameHelp")}</small>
    <label>${t("playlistTags")}<input name="playlistTags" maxlength="960" value="${esc((playlist?.tags||[]).join(", "))}" placeholder="${t("playlistTagsPlaceholder")}"></label>
    <small class="note">${t("playlistTagsHelp")}</small></fieldset>`;
  const presentation=`<fieldset class="channel-section"><legend>${t("playlistPresentation")}</legend>
    <p class="note">${t("playlistDescriptionHelp")}</p>
    <label>${t("playlistDescription")}<textarea name="playlistDescription" maxlength="5000" rows="3">${esc(playlist?.description||"")}</textarea></label>
    <small class="note">${t("playlistAppearanceHelp")}</small>${collectionFields(playlist)}</fieldset>`;
  simple(playlist?"customizeCollection":"addPlaylist",organization+presentation,
    "save",async data=>{
      const result=await api(playlist?`/playlists/${playlist.id}`:"/playlists",playlist?"PUT":"POST",
        {name:data.get("playlistName"),tags:data.get("playlistTags").split(",").map(tag=>tag.trim()).filter(Boolean),
          description:data.get("playlistDescription"),...(!playlist&&videoId&&!Array.isArray(videoId)?{video:videoId}:{}),appearance:readAppearance(data)});
      if (!playlist&&Array.isArray(videoId)&&videoId.length) { await api(`/playlists/${result.id}/videos`,"PUT",{ids:videoId}); selectedVideos.clear(); }
      await finish();
    });
}
function scanURL(source) { return `/scans?${new URLSearchParams({source})}`; }
function catalogParams(session, mode={}) {
  const local=get("catalog-form")?readPrefs(new FormData(get("catalog-form"))):{};
  const policies={...state.settings,...session.channel?.overrides,...local};
  return new URLSearchParams({
    q:mode.whole?"":get("catalog-q").value,
    kind:mode.whole?"all":get("catalog-kind").value,
    playlist:mode.whole?"":get("catalog-playlist").value,
    rule:session.channel?.title_filter || get("catalog-rule")?.value || "",
    channel:session.channel?.id||"",shorts:policies.shorts||"include",lives:policies.lives||"include",max_duration:policies.max_duration||0,
    limit:session.limit,...(mode.ids?{ids:"1"}:{})
  });
}
function openCatalog(source,channel,playlist=null) {
  dialog(channel?.name||t("addChannel"),`<form id="catalog-form"><div class="dialog-body">
    ${channel?`<p class="note">${channel.title_filter?`${t("titleFilter")} · ${esc(channel.title_filter)}`:""}</p>`:
      `${field("name","","maxlength=100")}<label>${t("titleFilter")}<input id="catalog-rule" name="title_filter" placeholder="${t("titleExample")}" maxlength="120"></label>
      <details><summary>${t("overrides")}</summary><div class="stack">
      ${prefs({},true,{inherited:state.settings})}${checked("auto",t("auto"),false)}<small>${t("autoNote")}</small></div></details>`}
    <div class="catalog-tools"><input type="search" id="catalog-q" aria-label="${t("scanSearch")}" placeholder="${t("scanSearch")}">
    <select id="catalog-kind" aria-label="${t("catalogFilter")}">${["all","videos","shorts","streams"].map(k=>option(k,t(k),"")).join("")}</select>
    ${btn("scan",t("refresh"),"","",source)}</div>
    <div class="catalog-playlists"><select id="catalog-playlist" aria-label="${t("playlistFilter")}"><option value="">${t("allPlaylists")}</option></select>
    <small id="playlist-status" role="status"></small></div>
    <div class="catalog-bulk"><p id="catalog-status" class="note" role="status"></p>
      <button id="catalog-all" type="button">${t("selectResults")}</button>
      <button id="catalog-clear" class="flat" type="button">${t("clearSelection")}</button>
    </div>
    <div id="catalog-results"></div><p role="alert"></p></div>
    <div class="dialog-actions catalog-actions">
      <div id="catalog-resolution" class="catalog-resolution" hidden>
        <label id="catalog-quality-pick" hidden>${t("selectedResolution")}<select id="catalog-quality" name="catalog_quality"></select></label>
        ${select("quality_fallback",t("qualityFallbackLabel"),[["",`${t("inherit")} · ${t({ask:"resolutionAsk",below:"resolutionBelow",above:"resolutionAbove"}[state.settings.quality_fallback]||"resolutionAsk")}`],["ask",t("resolutionAsk")],["below",t("resolutionBelow")],["above",t("resolutionAbove")]],"")}
        <progress id="catalog-progress" class="resolution-progress" hidden aria-label="${esc(t("checkingResolutions"))}"></progress>${resolutionNotes}</div>
      <span class="count" id="selection"></span><button type="submit" class="accent" id="catalog-submit">${t(channel?"queueSelection":"saveChannel")}</button></div></form>`,"catalog-dialog");
  const session = {source,channel,picks:new Set(),limit:60,last:"",seq:0,pending:true,busy:false,selectable:0,total:0,
    resolutionKey:"",resolutionRun:0,unreadable:new Set(),quality:"",blocked:false};
  catalog = session;
  if (playlist) get("catalog-playlist").innerHTML=option("",t("allPlaylists"),playlist.id)+option(playlist.id,playlist.title,playlist.id);
  get("catalog-quality").onchange = event=>{ session.quality=event.target.value; paintCatalogResolutions(session); };
  const channelQuality = get("catalog-form").elements.pref_quality;
  if (channelQuality) channelQuality.onchange = ()=>paintCatalogResolutions(session);
  function changed() {
    session.limit=60;
    pollCatalog(session);
  }
  get("catalog-q").oninput = debounced(changed);
  get("catalog-kind").onchange = changed;
  for (const control of get("catalog-form").querySelectorAll('[name="pref_max_duration"],[name="pref_shorts"],[name="pref_lives"]')) {
    control.onchange=async()=>{
      try {
        const {ids}=await api(`${scanURL(source)}&${catalogParams(session,{whole:true,ids:true})}`);
        const allowed=new Set(ids);session.picks=new Set([...session.picks].filter(id=>allowed.has(id)));
        session.limit=60;session.last="";await pollCatalog(session);selection();
      } catch(error) {flash(t(error.message));}
    };
  }
  get("catalog-playlist").onchange = async () => {
    const playlist = get("catalog-playlist").value;
    session.limit=60;
    try {
      if (playlist) await api("/scans/playlists","POST",{source,playlist});
      await pollCatalog(session);
    } catch (error) { flash(t(error.message)); }
  };
  if (get("catalog-rule")) get("catalog-rule").oninput = debounced(async()=>{
    if (catalog!==session || !modal.open) return;
    try {
      const params=catalogParams(session,{whole:true,ids:true});
      const filter=params.get("rule");
      const {ids}=await api(`${scanURL(source)}&${params}`);
      if (catalog!==session || !modal.open || get("catalog-rule").value!==filter) return;
      if (filter.trim()) {
        const allowed=new Set(ids);
        session.picks=new Set([...session.picks].filter(id=>allowed.has(id)));
      }
      changed();
    } catch(error) { flash(t(error.message)); }
  });
  get("catalog-all").onclick = async event=>{
    const button=event.currentTarget;
    const params=catalogParams(session,{ids:true});
    button.disabled=true;
    try {
      const {ids}=await api(`${scanURL(source)}&${params}`);
      if (catalog!==session || !modal.open || String(catalogParams(session,{ids:true}))!==String(params)) return;
      ids.forEach(id=>session.picks.add(id));
      selection();
    } catch(error) { flash(t(error.message)); }
    finally { if (catalog===session && modal.open) selection(); }
  };
  get("catalog-clear").onclick = ()=>{
    session.picks.clear();
    selection();
  };
  get("catalog-results").onchange = event => {
    if (event.target.type!=="checkbox") return;
    const {value,checked} = event.target;
    if (checked) session.picks.add(value); else session.picks.delete(value);
    selection();
  };
  bind("catalog-form",async data=>{
    if (session.busy || session.blocked) return;
    session.busy = true;
    try {
      const selected = [...session.picks];
      const quality = data.get("catalog_quality");
      const captured = {...(quality ? {capture_overrides:{quality}} : {}), ...(data.get("quality_fallback") ? {quality_fallback:data.get("quality_fallback")} : {})};
      const result = channel ? await api(`/channels/${channel.id}/queue`,"POST",{selected,...captured}) :
        await api("/channels","POST",{source,selected,...captured,name:data.get("name"),overrides:readPrefs(data),
          auto:data.has("auto"),title_filter:data.get("title_filter")});
      await finish([result.queued?`${t("queued")} · ${result.queued}`:t("done"),
        result.blocked?`${t("blockedDownloads")} · ${result.blocked}`:""].filter(Boolean).join(" · "));
    } finally { session.busy = false; }
  });
  api("/scans/playlists","POST",{source}).catch(()=>{});
  selection();
  pollCatalog(session);
}
function selection() {
  const count = catalog.picks.size;
  get("selection").textContent = `${count} ${t("selection")}`;
  get("catalog-all").disabled = catalog.pending || !catalog.selectable;
  get("catalog-clear").disabled = !count;
  for (const box of get("catalog-results").querySelectorAll('input[type="checkbox"]')) box.checked=catalog.picks.has(box.value);
  checkCatalogResolutions(catalog);
  syncCatalogSubmit(catalog);
}
function syncCatalogSubmit(session) {
  get("catalog-submit").disabled = session.busy || session.blocked || Boolean(session.channel && !session.picks.size);
}
// Videos are looked up one at a time; a larger selection is still checked when each download starts.
const resolutionLookupLimit = 20;
const debouncedCatalogLookup = debounced(()=>lookupCatalogResolutions(catalog));
function checkCatalogResolutions(session) {
  const key=[...session.picks].join();
  if (key===session.resolutionKey) return;
  session.resolutionKey=key;
  paintCatalogResolutions(session);
  debouncedCatalogLookup();
}
async function lookupCatalogResolutions(session) {
  if (!session||catalog!==session||!modal.open) return;
  const run=++session.resolutionRun;
  for (const id of [...session.picks].slice(0,resolutionLookupLimit)) {
    if (knownResolutions.has(id)||session.unreadable.has(id)) continue;
    try { await lookupResolutions(watchUrl(id)); }
    catch { session.unreadable.add(id); }
    if (catalog!==session||!modal.open||run!==session.resolutionRun) return;
    paintCatalogResolutions(session);
  }
}
function paintCatalogResolutions(session) {
  if (catalog!==session||!modal.open) return;
  const box=get("catalog-resolution"), picks=[...session.picks];
  box.hidden=!picks.length;
  session.blocked=false;
  if (!picks.length) return syncCatalogSubmit(session);
  const checked=picks.slice(0,resolutionLookupLimit);
  const lists=checked.map(id=>knownResolutions.get(id)).filter(list=>list?.length);
  const unread=checked.filter(id=>session.unreadable.has(id)).length;
  const waiting=checked.filter(id=>!knownResolutions.has(id)&&!session.unreadable.has(id)).length;
  const form=get("catalog-form"), control=get("catalog-quality");
  const local=form.elements.pref_quality?.value;
  const inherited=String(local||{...state.settings,...session.channel?.overrides}.quality);
  const lacking=lists.filter(list=>lacksResolution(inherited,list)).length;
  resolutionOptions(control,{inheritLabel:`${t(session.channel||local?"useChannel":"inherit")} · ${qualityLabel(inherited)}`,
    inheritWorks:!lacking,values:commonResolutions(lists),picked:session.quality});
  const missing=control.value==="choose";
  // The picker only appears when a choice is needed; while videos are being checked there is just a progress bar,
  // and otherwise the channel default applies.
  const choose=Boolean(missing||lacking||session.quality);
  box.hidden=!(choose||waiting);
  get("catalog-quality-pick").hidden=!choose;
  const progress=get("catalog-progress");
  progress.hidden=!waiting;
  progress.max=checked.length;
  progress.value=checked.length-waiting;
  // "Best available" always works, so it does not have to wait for the listing.
  session.blocked=missing||waiting>0&&(control.value||inherited)!=="best";
  showNote(box.querySelector(".resolution-warning"),missing?
    `${lacking?`${lacking} ${t("ofCount")} ${lists.length} ${t("lacking")} ${inherited}p. `:""}${t("pickToRelease")}`:"");
  showNote(box.querySelector(".resolution-status"),[
    waiting?`${t("checkingResolutions")} ${checked.length-waiting}/${checked.length}`:"",
    unread?`${unread} ${t("notChecked")}`:"",
    picks.length>checked.length?fill("checkedFirst",{count:checked.length}):""].filter(Boolean).join(" · "));
  syncCatalogSubmit(session);
}
async function pollCatalog(session) {
  if (!modal.open || catalog!==session) return;
  const seq = ++session.seq;
  try {
    const query = catalogParams(session);
    const data = await api(`${scanURL(session.source)}&${query}`);
    if (catalog!==session || seq!==session.seq || !modal.open) return;
    if (data.state==="stale"&&!session.refreshing) {
      session.refreshing=true;
      session.pending=true;
      await api("/scans","POST",{url:session.source});
      return pollCatalog(session);
    }
    const listState = data.playlists_state;
    session.pending = data.playlist ? (data.playlist.state==="loading"||data.playlist.state==="idle") : data.state==="loading";
    session.autoPoll = session.pending || listState==="loading" || listState==="idle";
    session.selectable=data.selectable;
    session.total=data.total;
    const name = get("catalog-form").elements.namedItem("name");
    if (name&&data.name&&!session.named) {
      if (!name.value) name.value=data.name.slice(0,100);
      session.named=true;
    }
    const playlistControl=get("catalog-playlist");
    const playlistSignature=JSON.stringify(data.playlists);
    if (session.playlists!==playlistSignature) {
      session.playlists=playlistSignature;
      const current=playlistControl.value;
      playlistControl.innerHTML=option("",t("allPlaylists"),current)+data.playlists.map(p=>option(p.id,p.title,current)).join("");
    }
    get("playlist-status").textContent = listState==="loading"||listState==="idle"?t("loadingPlaylists"):
      listState==="error"?t("playlistError"):`${data.playlists.length} ${t("playlists").toLowerCase()}`;
    const error=data.playlist?.error || (!data.playlist&&data.error);
    const count=`${data.entries.length} ${t("ofCount")} ${data.total} ${t("videos").toLowerCase()}`;
    get("catalog-status").textContent = session.pending?`${count} · ${t("scanning")}`:error?t(error):count;
    const signature = JSON.stringify([data.total,data.entries]);
    if (session.last!==signature) {
      session.last=signature;
      const list=data.entries.map(item=>`<label class="catalog-item"><input type="checkbox" value="${item.id}" ${item.saved?"disabled":""}>
        <span>${esc(item.title)}</span><small>${item.saved?t(item.saved==="removed"?"removed":"saved"):[item.kind!=="videos"?t(item.kind):"",duration(item.duration)].filter(Boolean).join(" · ")}</small></label>`).join("");
      const results=get("catalog-results"), priorOffset=results.querySelector(".catalog-items")?.scrollTop||0;
      const more=data.entries.length<data.total?`<div class="pages">${btn("catalogMore",t("loadMore"))}${btn("catalogAll",t("loadAll"))}</div>`:"";
      results.innerHTML=list?`<div class="catalog-items">${list}</div>${more}`:`<p class="empty">${t("emptyCatalog")}</p>`;
      if (list) results.querySelector(".catalog-items").scrollTop=priorOffset;
    }
    selection();
  } catch(error) {
    if (catalog===session&&modal.open) get("catalog-status").textContent=t(error.message);
  }
}


function automaticRetryLabel(at, now) {
  if (at<=now) return t("autoRetrySoon");
  const when=new Date(at*1000), time={hour:"2-digit",minute:"2-digit"};
  const sameDay=when.toDateString()===new Date(now*1000).toDateString();
  return `${t("autoRetryAt")} ${sameDay?when.toLocaleTimeString(locale,time):when.toLocaleString(locale,{day:"2-digit",month:"2-digit",...time})}`;
}

// One formatter per interface language; building one per name made the long language menus slow.
const languageNames = new Map();
function languageName(code) {
  const name = tag => {
    try {
      if (!languageNames.has(locale)) languageNames.set(locale,new Intl.DisplayNames([locale],{type:"language"}));
      const label=languageNames.get(locale).of(tag) || tag;
      return label.charAt(0).toLocaleUpperCase(locale)+label.slice(1);
    } catch { return tag; }
  };
  // Tracks saved before 0.7.40 may carry YouTube's "<target>-<source>" translation codes.
  const translation = /^(.+?)-([a-z]{2,3}(?:-(?:[A-Z]{2}|\d{3}|Han[st]))?)$/.exec(code);
  if (!translation) return name(code);
  const [, target, source] = translation;
  return target.split("-")[0]===source.split("-")[0] ? name(target) : `${name(target)} (${t("translatedFrom")} ${name(source)})`;
}

function watch(item, initialJobs=[], autoplay=false) {
  watchVideo = item;
  const playbackRates = [0.25,0.5,0.75,1,1.25,1.5,1.75,2];
  const storedRate = Number(localStorage.getItem("gridtube.playbackRate"));
  let playbackRate = playbackRates.includes(storedRate) ? storedRate : 1;
  const playbackRateLabel = rate => rate===1 ? `${t("normalSpeed")} (1×)`
    : `${new Intl.NumberFormat(locale,{maximumFractionDigits:2}).format(rate)}×`;
  const speedSummary = rate => rate===1 ? t("normalSpeed") : playbackRateLabel(rate);
  const menuHeader = title => `<button type="button" class="menu-back" data-menu-back>${icon("chevronLeft")}<span>${title}</span></button>`;
  if (item.is_new) api(`/videos/${item.id}/opened`,"POST",{}).catch(error=>flash(t(error.message)));
  const chapters = (item.chapters||[]).map(c=>btn("seek",`${duration(c.start_time)||"0:00"} · ${c.title}`,"","",Number(c.start_time))).join(" ");
  const theater = (localStorage.getItem("gridtube.theater") ?? localStorage.getItem("untube.theater")) === "true";
  app.querySelector(".shell").classList.toggle("cinema",theater);
  get("library").innerHTML = `<div class="watch-topline">${btn("back",t("back"),"back","flat")}</div>
    <div id="watch-layout" class="watch-layout ${theater?"theater":""}">
      <div class="watch-primary">
        <div class="watch-frame ${item.kind==="shorts"?"portrait":""}">
          <video id="player" playsinline preload="metadata" aria-label="${esc(item.title)}"
            ${item.thumbnail?`poster="${asset(item.id,item.thumbnail)}"`:""} src="${asset(item.id,item.filename)}"></video>
        <div class="watch-controls">
          <input id="player-seek" class="player-seek" type="range" min="0" max="1000" value="0" step="1" aria-label="${t("seekPosition")}">
          <div class="player-controls-row">
            <div class="player-control-group player-controls-left">
              <button type="button" id="player-play" class="player-control player-pill" aria-label="${t("play")}" title="${t("play")}">${icon("play")}</button>
              <div class="player-volume-group player-pill">
                <button type="button" id="player-volume-toggle" class="player-control" aria-label="${t("unmute")}" title="${t("unmute")}">${icon("volume")}</button>
                <input id="player-volume" class="player-volume" type="range" min="0" max="1" value="1" step="0.05" aria-label="${t("volume")}">
              </div>
              <span id="player-time" class="player-time player-pill">0:00 / --:--</span>
            </div>
            <div class="player-control-group player-controls-right player-pill">
              <button type="button" id="autoplay-toggle" class="player-control autoplay-control" data-action="toggleAutoAdvance" role="switch" aria-checked="${autoAdvance}" aria-label="${t(autoAdvance?"autoplayOn":"autoplayOff")}" title="${t(autoAdvance?"autoplayOn":"autoplayOff")}"><span class="autoplay-switch" aria-hidden="true"><span>${icon(autoAdvance?"play":"pause")}</span></span></button>
              <button type="button" id="captions-toggle" class="player-control captions-control" aria-label="${t("captions")}" title="${t("captions")}" aria-pressed="false" disabled>${icon("subtitles")}</button>
              <details class="track-settings" id="track-settings">
                <summary class="player-control" aria-label="${t("playerSettings")}" title="${t("playerSettings")}">
                  ${icon("gear")}<span class="player-quality" id="player-quality" hidden aria-hidden="true"></span>
                </summary>
                <section class="track-settings-panel" aria-label="${t("playerSettings")}">
                  <div class="settings-view" data-view="main" role="menu">
                    <button type="button" class="menu-row" id="theater-mode" role="menuitemcheckbox" aria-checked="${theater}" aria-pressed="${theater}">
                      <span class="menu-icon">${icon("theater")}</span><span class="menu-label">${t("theater")}</span><span class="menu-switch" aria-hidden="true"></span></button>
                    <button type="button" class="menu-row" data-menu-open="audio" role="menuitem">
                      <span class="menu-icon">${icon("audioTrack")}</span><span class="menu-label">${t("audioTrack")}</span><span class="menu-value" id="audio-value"></span><span class="menu-chevron">${icon("chevronRight")}</span></button>
                    <button type="button" class="menu-row" data-menu-open="subtitles" role="menuitem">
                      <span class="menu-icon">${icon("subtitles")}</span><span class="menu-label">${t("subtitlesCC")}</span><span class="menu-value" id="subtitle-value"></span><span class="menu-chevron">${icon("chevronRight")}</span></button>
                    <button type="button" class="menu-row" data-menu-open="speed" role="menuitem">
                      <span class="menu-icon">${icon("speed")}</span><span class="menu-label">${t("playbackSpeed")}</span><span class="menu-value" id="playback-speed-value">${speedSummary(playbackRate)}</span><span class="menu-chevron">${icon("chevronRight")}</span></button>
                    <div class="menu-row menu-static" id="quality-row" hidden>
                      <span class="menu-icon">${icon("quality")}</span><span class="menu-label">${t("qualityLabel")}</span><span class="menu-value" id="quality-value"></span></div>
                    <button type="button" class="menu-row" data-menu-open="tracks" role="menuitem">
                      <span class="menu-icon">${icon("download")}</span><span class="menu-label">${t("moreLanguages")}</span><span class="menu-value menu-alert" id="tracks-value"></span><span class="menu-chevron">${icon("chevronRight")}</span></button>
                    <button type="button" class="menu-row" data-menu-open="shortcuts" role="menuitem">
                      <span class="menu-icon">${icon("keyboard")}</span><span class="menu-label">${t("keyboardShortcuts")}</span><span class="menu-chevron">${icon("chevronRight")}</span></button>
                  </div>
                  <div class="settings-view" data-view="audio" hidden>
                    ${menuHeader(t("audioTrack"))}<div id="audio-options" role="menu"></div>
                    <p id="audio-provenance" class="menu-note" hidden></p>
                    <p id="audio-fallback" class="menu-note" hidden>${t("audioFallback")}</p>
                  </div>
                  <div class="settings-view" data-view="subtitles" hidden>
                    ${menuHeader(t("subtitlesCC"))}<div id="subtitle-options" role="menu"></div>
                  </div>
                  <div class="settings-view" data-view="speed" hidden>
                    ${menuHeader(t("playbackSpeed"))}
                    <div class="playback-speed-options" id="playback-speed-options" role="menu">${playbackRates.map(rate=>
                      `<button type="button" class="menu-option" role="menuitemradio" data-playback-rate="${rate}" aria-pressed="${rate===playbackRate}" aria-checked="${rate===playbackRate}"><span class="menu-check">${icon("check")}</span><span>${playbackRateLabel(rate)}</span></button>`).join("")}</div>
                  </div>
                  <div class="settings-view" data-view="tracks" hidden>
                    ${menuHeader(t("moreLanguages"))}
                    <div class="menu-section"><button id="discover-tracks" type="button">${t("loadTracks")}</button>
                      <p id="discovery-status" class="menu-note" role="status"></p>
                      <div id="offered-tracks"></div>
                      <div id="track-jobs" aria-live="polite"></div></div>
                  </div>
                  <div class="settings-view" data-view="shortcuts" hidden>
                    ${menuHeader(t("keyboardShortcuts"))}
                    <dl class="menu-shortcuts">${[[`${esc(t("keySpace"))} / K`,"scPlay"],["← / →","scSeek5"],["J / L","scSeek10"],
                      ["Shift + &lt; / &gt;","scSpeed"],["R","scNormal"],["M","scMute"],["F","scFullscreen"],
                      ["T","scTheater"],["C","scCaptions"]].map(([keys,key])=>`<div><dt><kbd>${keys}</kbd></dt><dd>${t(key)}</dd></div>`).join("")}</dl>
                  </div>
                </section>
              </details>
              <button type="button" id="theater-toggle" class="player-control" aria-label="${t("theater")}" title="${t("theater")}" aria-pressed="${theater}">${icon("theater")}</button>
              <button type="button" id="fullscreen-toggle" class="player-control" aria-label="${t("fullscreen")}" title="${t("fullscreen")}">${icon("fullscreen")}</button>
            </div>
          </div>
        </div>
        </div>
        <div class="player-meta">
          <h1 id="watch-title">${esc(item.title)}</h1>
          <p id="media-incomplete" class="media-incomplete" role="status" hidden><span></span>${btn("redownload",t("redownload"),"download","flat",item.id)}</p>
          <div class="watch-bar">
            <div id="watch-channel" class="watch-channel"></div>
            ${btn("organize",t("organize"),"more","watch-pill",item.id)}
          </div>
          <div class="watch-info">
            <div class="watch-date note" id="watch-date"></div>
            <div id="watch-description" hidden><p id="description-text"></p>
              <button id="expand-description" class="flat description-toggle" type="button" aria-expanded="false">${t("showDescription")}</button></div>
            ${youtubeLink(item)}
          </div>
          ${chapters?`<details><summary>${t("chapters")}</summary><div class="watch-chapters">${chapters}</div></details>`:""}
        </div>
      </div>
      <aside id="watch-next" class="watch-next" hidden></aside>
    </div>`;

  const player = get("player");
  const playerFrame = player.closest(".watch-frame");
  const endpoint = `/videos/${item.id}/tracks`;
  const settingsMenu = get("track-settings");
  const settingsButton = settingsMenu.querySelector("summary");
  const settingsPanel = settingsMenu.querySelector(".track-settings-panel");
  const audioOptions = get("audio-options"), subtitleOptions = get("subtitle-options");
  const playToggle=get("player-play"), volumeToggle=get("player-volume-toggle"), volumeControl=get("player-volume");
  const seekControl=get("player-seek"), playerTime=get("player-time"), captionsToggle=get("captions-toggle");
  const theaterToggle=get("theater-toggle"), fullscreenToggle=get("fullscreen-toggle");
  const speedValue = get("playback-speed-value");
  let settingsView = "main";
  const showSettingsView = (name, focus=true) => {
    const previous = settingsView;
    settingsView = name;
    for (const view of settingsPanel.querySelectorAll(".settings-view")) view.hidden = view.dataset.view!==name;
    if (!focus) return;
    const target = name==="main"
      ? settingsPanel.querySelector(`[data-menu-open="${previous}"]`) || settingsPanel.querySelector(".menu-row")
      : settingsPanel.querySelector(`[data-view="${name}"] [aria-checked="true"]`) || settingsPanel.querySelector(`[data-view="${name}"] .menu-back`);
    target?.focus({preventScroll:true});
  };
  const description = get("watch-description");
  let video = item, jobs = initialJobs, offered = null;
  let audio = "", subtitle = "", signature = "", trackSignature = "", availableSignature = "";
  let last = item.position || 0, requestedTime = last, resume = autoplay, initialized = false;
  let polling = false, closed = false, loadingNext = false, lastPoll = performance.now();
  let controlsTimer=0;
  const showPlayerControls=()=>{
    clearTimeout(controlsTimer);
    playerFrame.classList.add("controls-visible");
    if (!player.paused && !player.ended && !settingsMenu.open)
      controlsTimer=setTimeout(()=>playerFrame.classList.remove("controls-visible"),2200);
  };
  const pinPlayerControls=()=>{
    clearTimeout(controlsTimer);
    playerFrame.classList.add("controls-visible");
  };
  const onSettingsToggle=()=>{
    if (settingsMenu.open) pinPlayerControls();
    else { showSettingsView("main",false); showPlayerControls(); }
  };
  const onPlaybackPlaying=showPlayerControls;
  const onPlaybackStopped=pinPlayerControls;
  const onVideoSurfaceClick=event=>{
    const cameFromControls=event.composedPath().some(node=>node instanceof Element&&node.matches(".watch-controls"));
    if (event.button!==0 || cameFromControls) return;
    showPlayerControls();
    if (player.ended) player.currentTime=0;
    if (player.paused) player.play().catch(()=>{}); else player.pause();
  };
  playerFrame.classList.toggle("controls-visible",player.paused || player.ended);
  playerFrame.addEventListener("pointerenter",showPlayerControls);
  playerFrame.addEventListener("pointermove",showPlayerControls);
  playerFrame.addEventListener("focusin",showPlayerControls);
  playerFrame.addEventListener("click",onVideoSurfaceClick);
  settingsMenu.addEventListener("toggle",onSettingsToggle);
  player.addEventListener("playing",onPlaybackPlaying);
  for (const event of ["pause","ended","waiting","stalled"]) player.addEventListener(event,onPlaybackStopped);

  function setPlaybackRate(rate,announce=false) {
    if (!playbackRates.includes(rate)) return;
    playbackRate = rate;
    player.playbackRate = rate;
    localStorage.setItem("gridtube.playbackRate",String(rate));
    speedValue.textContent = speedSummary(rate);
    for (const button of settingsPanel.querySelectorAll("[data-playback-rate]")) {
      const selected = String(Number(button.dataset.playbackRate)===rate);
      button.setAttribute("aria-pressed",selected);
      button.setAttribute("aria-checked",selected);
    }
    if (announce) flash(`${t("playbackSpeed")}: ${playbackRateLabel(rate)}`);
  }
  player.playbackRate = playbackRate;

  const active = () => !closed && get("player") === player;
  const videoUrl = () => audio
    ? `/playback/${encodeURIComponent(item.id)}/${encodeURIComponent(audio)}`
    : asset(item.id,video.filename);
  const update = (position,keepalive=false) => {
    if (!initialized || position===last) return;
    last=position;
    fetch(`/api/videos/${item.id}/progress`,{method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({position}),keepalive}).catch(()=>{});
  };
  const sessionToken=Array.from(crypto.getRandomValues(new Uint8Array(12)),byte=>byte.toString(16).padStart(2,"0")).join("");
  const sessionStart=new Date();
  const sessionFields=()=>({session:sessionToken,video_id:item.id,hour:sessionStart.getHours(),weekday:(sessionStart.getDay()+6)%7,
    position:Number.isFinite(player.currentTime)?player.currentTime:0});
  let watchAnchor=null, watchMillis=0, watchNormalMillis=0, watchSessionMillis=0, watchRate=player.playbackRate, watchViewDay="", watchViewPending=false;
  let watchCompletionDay="", watchCompletionPending=false;
  const recordWatchedVideo = (completed=false,keepalive=false) => {
    const day=localDay(new Date());
    if(completed){if(watchCompletionDay===day||watchCompletionPending)return;watchCompletionPending=true;}
    else if(watchViewDay===day||watchViewPending)return;
    if(!completed)watchViewPending=true;
    fetch("/api/watch-video",{method:"POST",headers:{"Content-Type":"application/json"},
      body:JSON.stringify({day,video_id:item.id,completed,...sessionFields()}),keepalive})
      .then(response=>{if(response.ok){watchViewDay=day;if(completed)watchCompletionDay=day;}}).catch(()=>{})
      .finally(()=>{if(completed)watchCompletionPending=false;else watchViewPending=false;});
  };
  const flushWatchTime = (keepalive,continuePlayback=false) => {
    if (watchAnchor===null) return;
    const elapsed=performance.now()-watchAnchor;
    watchMillis+=elapsed;
    watchNormalMillis+=elapsed*watchRate;
    watchSessionMillis+=elapsed;
    watchAnchor=continuePlayback&&!player.paused&&!player.ended?performance.now():null;
    if(watchAnchor!==null) watchRate=player.playbackRate;
    if (watchSessionMillis>=30000) recordWatchedVideo(false,keepalive);
    let seconds=Math.floor(watchMillis/1000);
    let normalSeconds=Math.floor(watchNormalMillis/1000);
    const day=localDay(new Date());
    while (seconds>0||normalSeconds>0) {
      const batch=Math.min(60,seconds), normalBatch=Math.min(120,normalSeconds);
      if(batch===0&&normalBatch===0) break;
      seconds-=batch;
      normalSeconds-=normalBatch;
      watchMillis-=batch*1000;
      watchNormalMillis-=normalBatch*1000;
      fetch("/api/watch-time",{method:"POST",headers:{"Content-Type":"application/json"},
        body:JSON.stringify({day,seconds:batch,normal_seconds:normalBatch,...sessionFields()}),keepalive}).catch(()=>{});
    }
  };
  const resumeWatchTime = () => { if (watchAnchor===null && !player.paused && !player.ended) {watchRate=player.playbackRate;watchAnchor=performance.now();} };
  const changeWatchRate = () => {
    if(watchAnchor!==null) flushWatchTime(false,true);
    else watchRate=player.playbackRate;
  };
  const pauseWatchTime = () => flushWatchTime(false);
  player.addEventListener("playing",resumeWatchTime);
  player.addEventListener("ratechange",changeWatchRate);
  for (const event of ["pause","waiting","emptied","seeking","ended"]) player.addEventListener(event,pauseWatchTime);
  player.addEventListener("seeked",resumeWatchTime);
  const positionedTracks = new WeakSet();
  const positionSubtitles = node => {
    const track = node.track;
    const cues = track.cues;
    if (!cues?.length || positionedTracks.has(node)) return;
    // A cue can retain the file's position anchor even when the browser omits its DOM setter.
    const originals = Array.from(cues);
    positionedTracks.add(node);
    for (const cue of originals) {
      const centered = new VTTCue(cue.startTime, cue.endTime, cue.text);
      centered.id = cue.id;
      centered.pauseOnExit = cue.pauseOnExit;
      centered.size = 90;
      track.removeCue(cue);
      track.addCue(centered);
    }
  };
  const subtitleCodes = () => Object.keys(video.subtitles||{});
  const syncCaptionsButton = () => {
    const available=subtitleCodes();
    captionsToggle.disabled=!available.length;
    captionsToggle.setAttribute("aria-pressed",String(Boolean(subtitle&&available.includes(subtitle))));
  };
  const toggleCaptions = () => {
    const next=subtitle?"":subtitleCodes()[0];
    if (next===undefined) return;
    subtitle=next;
    setSubtitle();
    renderChoices();
  };
  const setSubtitle = () => {
    for (const node of player.querySelectorAll("track")) {
      const selected = node.srclang === subtitle;
      node.track.mode = selected ? "showing" : "disabled";
      if (selected) positionSubtitles(node);
    }
    syncCaptionsButton();
  };
  const changeAudio = (next, position=initialized?player.currentTime:requestedTime,
                       playing=initialized?!player.paused:resume) => {
    audio = next;
    requestedTime = position;
    resume = playing;
    initialized = false;
    player.src = videoUrl();
    player.load();
  };
  player.onloadedmetadata = () => {
    player.playbackRate = playbackRate;
    if (requestedTime>0 && requestedTime<player.duration) player.currentTime=requestedTime;
    initialized = true;
    setSubtitle();
    if (resume) player.play().catch(()=>{});
    resume = false;
  };
  player.onerror = () => {
    if (!audio) {
      if (active()) flash(t("videoPlaybackError"));
      return;
    }
    flash(t("playbackError"));
    changeAudio("");
    renderChoices();
  };
  player.ontimeupdate = ()=>{if(Math.abs(player.currentTime-last)>=10) update(player.currentTime);};
  player.onseeked = ()=>update(player.currentTime);
  player.onpause = ()=>update(player.ended?0:player.currentTime);
  player.onended = ()=>{flushWatchTime(true);recordWatchedVideo(true,true);update(0,true);api(`/videos/${item.id}/watched`,"POST",{watched:true}).then(()=>{item.watched=true;}).catch(error=>flash(t(error.message)));if(autoAdvance){const next=get("watch-next")?.querySelector('a[data-action="watch"]');if(next)next.click();}};

  async function queue(kind,code,retry=false) {
    const result = await api(endpoint,"POST",{kind,code,retry});
    if (result.queued) flash(t("queuedState"));
    await poll();
  }

  const trackTrash = (kind, code, savedTrack) => {
    const title = t(savedTrack ? "deleteTrack" : "deleteTrackAttempt");
    return `<button type="button" class="flat danger track-trash" data-remove-track data-kind="${kind}" data-code="${esc(code)}"
      title="${title}" aria-label="${title}" ${savedTrack&&!code?"hidden":""}>${icon("trash")}</button>`;
  };
  async function deleteTrack(button, savedTrack) {
    const {kind,code} = button.dataset;
    await api(`${endpoint}/${kind}/${encodeURIComponent(code)}`,"DELETE",{saved:savedTrack});
    await poll();
  }

  const choiceRow = (kind, code, label, selected, removable) => `<div class="menu-choice">
      <button type="button" class="menu-option" role="menuitemradio" data-${kind}-choice="${esc(code)}" aria-checked="${selected}"><span class="menu-check">${icon("check")}</span><span>${esc(label)}</span></button>
      ${removable?trackTrash(kind,code,true):""}</div>`;
  function renderChoices() {
    const audioTracks = video.audio_tracks || {};
    const subtitles = video.subtitles || {};
    audioOptions.innerHTML = [["",t("originalSaved")],...Object.keys(audioTracks).map(tag=>[tag,languageName(tag)])]
      .map(([code,label])=>choiceRow("audio",code,label,code===audio,Boolean(code))).join("");
    subtitleOptions.innerHTML = [["",t("subtitlesOff")],...Object.keys(subtitles).map(tag=>[tag,languageName(tag)])]
      .map(([code,label])=>choiceRow("subtitle",code,label,code===subtitle,Boolean(code))).join("");
    get("audio-value").textContent = audio ? languageName(audio) : t("originalSaved");
    get("subtitle-value").textContent = subtitle ? languageName(subtitle) : t("subtitlesOff");
  }

  function render() {
    const date = published(video.upload_date);
    get("watch-date").innerHTML = date ? `${t("publication")} ${date}` : t("noDate");
    const channel = channelOf(video.channel_id);
    const origin = video.source_profile || {};
    const author = esc(originName(video));
    const sameChannel = channel && (channel.source === video.source_channel_url ||
      (origin.handle && channel.profile?.handle?.toLowerCase() === origin.handle.toLowerCase()) ||
      (!video.source_channel_url && channel.name === video.source_channel));
    const channelMarkup = origin.avatar
      ? `<img class="channel-avatar" src="/source-branding/${video.id}/${encodeURIComponent(origin.avatar)}" alt="">`
      : sameChannel ? channelAvatar(channel) : `<span class="channel-avatar placeholder">${icon("folder")}</span>`;
    // A loose video's channel opens like any other; it is kept out of the sidebar until the user shows it there.
    const channelHtml = sameChannel
      ? `<button type="button" class="source-channel flat" data-action="scope" data-value="channel:${channel.id}">${channelMarkup}${author}</button>`
      : video.source_channel_url
      ? `<button type="button" class="source-channel flat" data-action="sourceChannel" data-value="${video.id}">${channelMarkup}${author}</button>`
      : `${channelMarkup}<strong>${author}</strong>`;
    const channelSlot = get("watch-channel");
    if (channelSlot.dataset.markup !== channelHtml) {
      channelSlot.dataset.markup = channelHtml;
      channelSlot.innerHTML = channelHtml;
    }
    get("watch-title").textContent = video.title;
    document.title = video.title + " · " + appName;
    watchVideo = video;
    description.hidden = !video.description;
    get("description-text").textContent = video.description || "";

    const provenance = get("audio-provenance");
    const tag = video.audio_file_language;
    const reported = video.audio_reported;
    const conflict = tag && reported && tag.toLowerCase().split("-")[0] !== reported.toLowerCase().split("-")[0];
    const explanation = conflict ? `${t("sourceConflict")}: ${languageName(tag)} · ${t("sourceReported")}: ${languageName(reported)}`
      : video.audio_label_source === "youtube" ? t("languageReported") : "";
    provenance.textContent = explanation;
    provenance.hidden = !explanation;
    get("audio-fallback").hidden = !video.audio_fallback;
    const incomplete = get("media-incomplete");
    incomplete.hidden = !video.media_incomplete;
    incomplete.querySelector("span").textContent = video.media_incomplete ? t(video.media_incomplete==="source"?"mediaShortSource":"mediaIncompleteNotice") : "";
    incomplete.querySelector("button").hidden = video.media_incomplete!=="download";
    // A track YouTube simply does not have needs no attention; retrying cannot fix it.
    const failed = jobs.some(job=>job.state==="failed"&&job.error!=="track_unavailable");
    const videoHeight=Number(video.height)||0;
    const videoWidth=Number(video.width)||videoHeight;
    const resolution=Math.min(videoHeight,videoWidth);
    const quality=resolution>=2160?"4K":resolution>=1440?"2K":resolution>=1080?"FHD":resolution>=720?"HD":"";
    const qualityBadge=get("player-quality");
    qualityBadge.textContent=quality;
    qualityBadge.hidden=!quality;
    get("quality-row").hidden=!resolution;
    get("quality-value").textContent=resolution?`${resolution}p${quality?` ${quality}`:""}`:"";
    const tracksValue=get("tracks-value");
    tracksValue.textContent=failed?"!":"";
    tracksValue.title=failed?t("trackAttention"):"";
    tracksValue.hidden=!failed;
    settingsButton.setAttribute("aria-label",failed ? `${t("playerSettings")} · ${t("trackAttention")}` : t("playerSettings"));
    const audioTracks = video.audio_tracks || {};
    const subtitles = video.subtitles || {};
    const newSignature = JSON.stringify([video.audio,audioTracks,subtitles]);
    if (signature !== newSignature) {
      signature = newSignature;
      if (audio && !audioTracks[audio]) changeAudio("");
      if (subtitle && !subtitles[subtitle]) subtitle = "";
      renderChoices();
      for (const node of player.querySelectorAll("track")) {
        if (!subtitles[node.srclang]) node.remove();
      }
      for (const [tag,filename] of Object.entries(subtitles)) {
        if ([...player.querySelectorAll("track")].some(node=>node.srclang===tag)) continue;
        const track = document.createElement("track");
        track.kind = "subtitles";
        track.src = asset(video.id,filename);
        track.srclang = tag;
        track.label = languageName(tag);
        track.addEventListener("load", () => positionSubtitles(track));
        track.track.addEventListener("cuechange", () => positionSubtitles(track));
        player.append(track);
      }
      setSubtitle();
    }

    const now = Date.now()/1000;
    const waiting = job=>job.retry_at>now;
    const renderableJobs = jobs.map(job=>({...job,waiting:waiting(job)}));
    const newJobs = JSON.stringify(renderableJobs);
    if (newJobs !== trackSignature) {
      trackSignature = newJobs;
      get("track-jobs").innerHTML = jobs.filter(job=>job.state!=="ready").map(job=>`
        <div class="track-job"><span>${esc(languageName(job.code))} · ${t(job.kind==="audio"?"watchAudio":"subtitleDownload")}<small>${esc(t(job.error || (job.state==="queued"?"queuedState":job.state)))}</small>${job.auto_retry_at?`<small class="track-auto-retry">${esc(automaticRetryLabel(job.auto_retry_at,now))}</small>`:""}</span>
        ${job.state==="failed"?`<div class="track-actions">${waiting(job)?`<small>${t("retryAfter")} ${new Date(job.retry_at*1000).toLocaleTimeString(locale,{hour:"2-digit",minute:"2-digit"})}</small>`:`<button type="button" data-kind="${job.kind}" data-code="${esc(job.code)}">${t("retry")}</button>`}${trackTrash(job.kind,job.code,false)}</div>`:""}</div>`).join("");
    }

    const newAvailable = JSON.stringify([signature,trackSignature,offered]);
    if (offered && newAvailable !== availableSignature) {
      availableSignature = newAvailable;
      const busy = job=>job.state==="queued"||job.state==="running"||waiting(job);
      const choices = kind=>offered[kind].filter(option=>(
        !jobs.some(job=>job.kind===kind&&job.code===option.code&&busy(job)) &&
        (kind==="audio" ? option.code!==video.audio && !audioTracks[option.code] : !subtitles[option.code])
      )).map(option=>[option.code,kind==="subtitle"
        ? `${languageName(option.code)} · ${t(option.translated?"translated":option.automatic?"generated":"manual")}` : languageName(option.code)])
        .sort((a,b)=>a[1].localeCompare(b[1],locale));
      const rows = [["audio","additionalAudio"],["subtitle","additionalSubtitle"]].map(([kind,key])=>{
        const values = choices(kind);
        return values.length ? `<form id="extra-${kind}" class="add-track-row">${select("code",t(key),values,values[0][0])}
          <button type="submit">${t(key)}</button></form>` : "";
      }).filter(Boolean);
      get("offered-tracks").innerHTML = rows.join("") || `<p class="note">${t("trackEmpty")}</p>`;
      for (const kind of ["audio","subtitle"]) if(get(`extra-${kind}`)) bind(`extra-${kind}`,data=>queue(kind,data.get("code")));
    }
  }

  function ensureSuggestions() {
    if (loadingNext || !get("watch-next").hidden) return;
    loadingNext = true;
    loadNext(item,player).catch(()=>{}).finally(()=>{loadingNext=false;});
  }

  async function poll() {
    if (!active()||polling) return;
    ensureSuggestions();
    polling = true;
    lastPoll = performance.now();
    try {
      const result = await api(endpoint);
      if (!active()) return;
      video = result.video;
      jobs = result.jobs;
      render();
    } catch (error) {
      if (active()) get("discovery-status").textContent = t(error.message);
    } finally { polling = false; }
  }
  get("discover-tracks").onclick = async event=>{
    const button = event.currentTarget;
    const status = get("discovery-status");
    status.textContent = t("downloadingTracks");
    button.disabled = true;
    try {
      offered = await api(`${endpoint}/discover`,"POST");
      if (active()) {
        status.textContent = "";
        await poll();
        if (active()) render();
      }
    } catch(error) { status.textContent=t(error.message); }
    finally {button.disabled=false;}
  };
  settingsPanel.addEventListener("click", async event=>{
    const opener = event.target.closest("[data-menu-open]");
    // Move focus only for keyboard activation (detail 0), so pointer use shows no focus ring.
    const keyboard = event.detail===0;
    if (opener) { showSettingsView(opener.dataset.menuOpen,keyboard); return; }
    if (event.target.closest("[data-menu-back]")) { showSettingsView("main",keyboard); return; }
    const rate = event.target.closest("[data-playback-rate]");
    if (rate) { setPlaybackRate(Number(rate.dataset.playbackRate)); showSettingsView("main",keyboard); return; }
    const audioChoice = event.target.closest("[data-audio-choice]");
    if (audioChoice) {
      if (audioChoice.dataset.audioChoice!==audio) changeAudio(audioChoice.dataset.audioChoice);
      renderChoices(); showSettingsView("main",keyboard); return;
    }
    const subtitleChoice = event.target.closest("[data-subtitle-choice]");
    if (subtitleChoice) {
      subtitle = subtitleChoice.dataset.subtitleChoice; setSubtitle();
      renderChoices(); showSettingsView("main",keyboard); return;
    }
    const trash = event.target.closest(".menu-choice [data-remove-track]");
    if (!trash) return;
    trash.disabled = true;
    try { await deleteTrack(trash,true); }
    catch (error) { flash(t(error.message)); }
    finally { trash.disabled = false; }
  });
  get("track-jobs").onclick = async event=>{
    const button=event.target.closest("[data-code]");
    if(!button) return;
    button.disabled=true;
    try {
      if (button.hasAttribute("data-remove-track")) await deleteTrack(button,false);
      else await queue(button.dataset.kind,button.dataset.code,true);
    }
    catch(error) { flash(t(error.message)); }
    finally {button.disabled=false;}
  };
  function toggleTheater() {
    const layout = get("watch-layout");
    const enabled = layout.classList.toggle("theater");
    app.querySelector(".shell").classList.toggle("cinema",enabled);
    localStorage.setItem("gridtube.theater",String(enabled));
    get("theater-mode").setAttribute("aria-pressed",String(enabled));
    get("theater-mode").setAttribute("aria-checked",String(enabled));
    theaterToggle.setAttribute("aria-pressed",String(enabled));
  }
  get("theater-mode").onclick = toggleTheater;
  theaterToggle.onclick=toggleTheater;
  function syncPlayerControls() {
    const playing=!player.paused&&!player.ended;
    playToggle.innerHTML=icon(playing?"pause":"play");
    playToggle.setAttribute("aria-label",t(playing?"pause":"play"));
    playToggle.title=t(playing?"pause":"play");
    const muted=player.muted||player.volume===0;
    volumeToggle.innerHTML=icon(muted?"mute":"volume");
    volumeToggle.setAttribute("aria-label",t(muted?"unmute":"mute"));
    volumeToggle.title=t(muted?"unmute":"mute");
    volumeControl.value=String(player.volume);
    const total=Number.isFinite(player.duration)?player.duration:0;
    playerTime.textContent=`${duration(player.currentTime)||"0:00"} / ${duration(total)||"--:--"}`;
    const progress=total>0?Math.min(1,player.currentTime/total):0;
    seekControl.value=String(Math.round(progress*1000));
    seekControl.style.setProperty("--seek-progress",`${progress*100}%`);
    const fullscreen=document.fullscreenElement===playerFrame||document.webkitFullscreenElement===playerFrame||player.webkitDisplayingFullscreen;
    fullscreenToggle.innerHTML=icon(fullscreen?"exitFullscreen":"fullscreen");
    fullscreenToggle.setAttribute("aria-label",t(fullscreen?"exitFullscreen":"fullscreen"));
    fullscreenToggle.title=t(fullscreen?"exitFullscreen":"fullscreen");
    syncCaptionsButton();
  }
  playToggle.onclick=()=>player.paused?player.play().catch(()=>{}):player.pause();
  volumeToggle.onclick=()=>{
    if (player.muted||player.volume===0) {if(player.volume===0)player.volume=.5;player.muted=false;}
    else player.muted=true;
    syncPlayerControls();
  };
  volumeControl.oninput=()=>{player.volume=Number(volumeControl.value);player.muted=player.volume===0;syncPlayerControls();};
  seekControl.oninput=()=>{if(Number.isFinite(player.duration)&&player.duration>0)player.currentTime=player.duration*Number(seekControl.value)/1000;};
  captionsToggle.onclick=toggleCaptions;
  fullscreenToggle.onclick=()=>{
    if (document.fullscreenElement||document.webkitFullscreenElement) (document.exitFullscreen||document.webkitExitFullscreen)?.call(document)?.catch?.(()=>{});
    else if (playerFrame.requestFullscreen) playerFrame.requestFullscreen().catch(()=>{});
    else if (player.webkitEnterFullscreen) player.webkitEnterFullscreen();
  };
  for (const event of ["play","playing","pause","ended","timeupdate","durationchange","loadedmetadata","volumechange","seeking","seeked","progress"])
    player.addEventListener(event,syncPlayerControls);
  document.addEventListener("fullscreenchange",syncPlayerControls);
  document.addEventListener("webkitfullscreenchange",syncPlayerControls);
  syncPlayerControls();
  get("expand-description").onclick = event=>{
    const expanded = description.classList.toggle("expanded");
    event.currentTarget.setAttribute("aria-expanded",String(expanded));
    event.currentTarget.textContent = t(expanded?"hideDescription":"showDescription");
  };

  function closeSettings(event) {
    // The path survives menu rows being re-rendered by the click that opened them.
    if (settingsMenu.open && !event.composedPath().includes(settingsMenu)) settingsMenu.open = false;
  }
  document.addEventListener("click",closeSettings);
  function activateShortcut(event) {
    if (event.key==="Escape" && settingsMenu.open && settingsView!=="main" && !modal.open) {
      showSettingsView("main");
      event.preventDefault();
      return;
    }
    if (event.key==="Escape" && settingsMenu.open && !modal.open) {
      settingsMenu.open=false;
      settingsButton.focus();
      event.preventDefault();
      return;
    }
    if (!active() || modal.open || event.altKey || event.ctrlKey || event.metaKey ||
        (event.target instanceof Element && event.target.closest("input, textarea, select, button, summary, a, [contenteditable]"))) return;
    const key = event.key.toLowerCase();
    const limits = {arrowleft:-5,arrowright:5,j:-10,l:10};
    const rateIndex = playbackRates.indexOf(playbackRate);
    if (event.shiftKey && key==="<") {
      setPlaybackRate(playbackRates[Math.max(0,rateIndex-1)],true);
    } else if (event.shiftKey && key===">") {
      setPlaybackRate(playbackRates[Math.min(playbackRates.length-1,rateIndex+1)],true);
    } else if (key==="r") {
      setPlaybackRate(1,true);
    } else if (key===" " || key==="k") {
      if (player.paused) player.play().catch(()=>{});
      else player.pause();
    } else if (key in limits && Number.isFinite(player.duration)) {
      player.currentTime = Math.min(player.duration,Math.max(0,player.currentTime+limits[key]));
    } else if (key==="m") {
      player.muted = !player.muted;
    } else if (key==="f") {
      if (document.fullscreenElement) document.exitFullscreen().catch(()=>{});
      else if (playerFrame.requestFullscreen) playerFrame.requestFullscreen().catch(()=>{});
      else if (player.webkitEnterFullscreen) player.webkitEnterFullscreen();
    } else if (key==="t") {
      toggleTheater();
    } else if (key==="c") {
      if (captionsToggle.disabled) return;
      toggleCaptions();
    } else return;
    event.preventDefault();
  }
  window.addEventListener("keydown",activateShortcut);
  render();
  ensureSuggestions();
  const timer = setInterval(()=>{
    const pending = jobs.some(job=>job.state==="queued" || job.state==="running");
    if (!document.hidden && (pending || settingsMenu.open || performance.now()-lastPoll>=15000)) poll();
  },2500);
  const watchTimer=setInterval(()=>flushWatchTime(false,true),10000);
  const onHide = ()=>{flushWatchTime(true);update(player.ended?0:player.currentTime,true);};
  window.addEventListener("pagehide",onHide);
  watchCleanup = ()=>{
    closed = true;
    clearInterval(timer);
    clearInterval(watchTimer);
    clearTimeout(controlsTimer);
    flushWatchTime(true);
    player.pause();
    onHide();
    player.removeEventListener("playing",resumeWatchTime);
    player.removeEventListener("ratechange",changeWatchRate);
    playerFrame.removeEventListener("pointerenter",showPlayerControls);
    playerFrame.removeEventListener("pointermove",showPlayerControls);
    playerFrame.removeEventListener("focusin",showPlayerControls);
    playerFrame.removeEventListener("click",onVideoSurfaceClick);
    settingsMenu.removeEventListener("toggle",onSettingsToggle);
    player.removeEventListener("playing",onPlaybackPlaying);
    for (const event of ["pause","ended","waiting","stalled"]) player.removeEventListener(event,onPlaybackStopped);
    for (const event of ["play","playing","pause","ended","timeupdate","durationchange","loadedmetadata","volumechange","seeking","seeked","progress"])
      player.removeEventListener(event,syncPlayerControls);
    document.removeEventListener("fullscreenchange",syncPlayerControls);
    document.removeEventListener("webkitfullscreenchange",syncPlayerControls);
    for (const event of ["pause","waiting","emptied","seeking","ended"]) player.removeEventListener(event,pauseWatchTime);
    player.removeEventListener("seeked",resumeWatchTime);
    window.removeEventListener("pagehide",onHide);
    window.removeEventListener("keydown",activateShortcut);
    document.removeEventListener("click",closeSettings);
  };
}

function organize(item) {
  if (!item) return;
  dialog(t("organize"),`<div class="dialog-body"><strong class="organize-title">${esc(item.title)}</strong>
    ${youtubeLink(item)}
    <div class="organize-quick">
    ${!watchPath()?btn("selectVideo",t(selectedVideos.has(item.id)?"deselectVideo":"selectVideo"),"list","",item.id):""}
    ${btn("markWatched",t(item.watched?"markUnwatched":"markWatched"),"eye","",item.id)}
    ${btn("ignoreVideo",t(item.ignored?"unignoreVideo":"ignoreVideo"),"eyeOff","",item.id)}
    ${item.state==="ready"?btn("redownloadOptions",t("redownloadOptions"),"download","",item.id):""}
    </div>${!watchPath()&&orderable(scope)&&item.state==="ready"?`<div class="organize-order" role="group" aria-label="${t("orderPosition")}"><span>${t("orderPosition")}</span>
    ${[["start","orderStart"],["up","orderUp"],["down","orderDown"],["end","orderEnd"]].map(([to,label])=>btn("moveOrder",t(label),"","",`${to}:${item.id}`)).join("")}</div>`:""}<form id="move">${select("channel",t("move"),[...channels(t("unfiled")),["__new__",t("createChannelOption")]],item.channel_id||"")}
    <button>${t("moveAction")}</button></form>
    <form id="add-to">${select("playlist",t("addTo"),[["",t("choosePlaylist")],...state.playlists.map(p=>[p.id,p.name]),["__new__",t("createPlaylistOption")]],"")}<button>${t("addAction")}</button></form>
    <div class="organize-footer">
    ${scope.startsWith("playlist:")?btn("unplaylist",t("removeFrom"),"","flat",item.id):""}
    ${btn("removeVideo",t("removeVideo"),"trash","flat",item.id)}</div></div>`,"organize-dialog");
  get("move").elements.channel.onchange=event=>{if(event.target.value==="__new__") editChannel(undefined,item.id);};
  get("add-to").elements.playlist.required=true;
  get("add-to").elements.playlist.onchange=event=>{if(event.target.value==="__new__") editPlaylist(undefined,item.id);};
  bind("move",async data=>{
    if (data.get("channel")==="__new__") return editChannel(undefined,item.id);
    await api(`/videos/${item.id}/move`,"POST",{channel:data.get("channel")});await finish();
  });
  bind("add-to",async data=>{
    if (data.get("playlist")==="__new__") return editPlaylist(undefined,item.id);
    await api(`/playlists/${data.get("playlist")}/videos/${item.id}`,"PUT");await finish();
  });
}

function confirmRemove(item) {
  if (!item) return;
  const removed = item.state==="removed";
  dialog(t("removeVideo"),`<form id="remove-video" class="dialog-body"><strong>${esc(item.title)}</strong>
    <p class="note">${t(removed?"deleteMediaNote":"removeVideoNote")}</p><p role="alert"></p>
    <div class="system-actions">${removed?"":`<button type="submit" value="keep" class="danger">${icon("trash")} ${t("keepMedia")}</button>`}
    <button type="submit" value="disk" class="danger danger-solid">${icon("trash")} ${t("deleteMedia")}</button></div></form>`);
  get("remove-video").onsubmit = async event=>{
    event.preventDefault();
    const form = event.currentTarget, alert = form.querySelector('[role="alert"]');
    const buttons = [...form.querySelectorAll("button")];
    buttons.forEach(button=>button.disabled=true);
    try {
      const disk = event.submitter?.value==="disk";
      await api(`/videos/${item.id}`,"DELETE",{disk});
      if (watchPath()) showLibrary("");
      await finish();
    } catch (error) {
      alert.textContent=t(error.message);
      buttons.forEach(button=>button.disabled=false);
      await refresh().catch(()=>{});
    }
  };
}

async function confirmBulkRemove(kind, id) {
  const collection=kind?await api(`/${kind}s/${id}/delete-preview`):null;
  const videos=collection?null:[...selectedVideos.values()];
  const ids=collection?collection.ids:videos.map(v=>v.id);
  if (!collection&&!ids.length) return;
  const title=collection?t(kind==="channel"?"deleteChannel":"deletePlaylist"):t("deleteSelected");
  dialog(title,`<form id="remove-bulk" class="dialog-body">
    ${collection?`<strong>${esc(collection.name)}</strong>`:""}
    <strong>${selectionCount(ids.length)}</strong>
    ${videos?`<ul class="deletion-titles">${videos.slice(0,8).map(v=>`<li>${esc(jobTitle(v))}</li>`).join("")}${videos.length>8?"<li>…</li>":""}</ul>`:""}
    <p class="note">${t(collection?"collectionDeleteHelp":"removeVideoNote")}</p>
    <p class="note">${t("sharedDeleteHelp")}</p>
    ${collection?.shared?`<strong>${t("sharedVideos")}: ${collection.shared}</strong>`:""}
    ${collection?`<p class="note">${t("collectionKeepHelp")}</p>`:""}
    ${kind==="playlist"?`<p class="note">${t("playlistOnlyHelp")}</p>`:""}
    <p role="status"></p><p role="alert"></p><div class="system-actions">
    ${kind==="playlist"?`<button type="submit" value="playlist" class="accent">${icon("library")} ${t("deletePlaylistOnly")}</button>`:""}
    <button type="submit" value="keep" class="danger">${icon("trash")} ${t(collection?"keepCollectionFiles":"keepMedia")}</button>
    <button type="submit" value="disk" class="danger danger-solid">${icon("trash")} ${t(collection?"deleteCollectionFiles":"deleteMedia")}</button></div></form>`);
  get("remove-bulk").onsubmit=async event=>{
    event.preventDefault();
    const form=event.currentTarget, buttons=[...modal.querySelectorAll("button")];
    const alert=form.querySelector('[role="alert"]'), status=form.querySelector('[role="status"]');
    const disk=event.submitter?.value==="disk";
    const preventClose=event=>event.preventDefault();
    buttons.forEach(button=>button.disabled=true);
    modal.addEventListener("cancel",preventClose);
    alert.textContent="";
    try {
      let result;
      do {
        status.textContent=t(result?.pending?"cancellingForDelete":"deletingVideos");
        if (result?.pending) await new Promise(resolve=>setTimeout(resolve,1200));
        const playlistOnly=event.submitter?.value==="playlist";
        result=await api(collection?`/${kind}s/${id}`:"/videos/delete",collection?"DELETE":"POST",playlistOnly?{playlist_only:true}:{ids,disk});
      } while (result.pending);
      selectedVideos.clear();
      if (collection) showLibrary("");
      prior="";
      await finish();
    } catch (error) {
      status.textContent="";
      alert.textContent=t(error.message);
      await refresh().catch(()=>{});
    } finally {
      modal.removeEventListener("cancel",preventClose);
      buttons.forEach(button=>button.disabled=false);
    }
  };
}

function syncAutoplayToggle() {
  const toggle = get("autoplay-toggle");
  if (!toggle) return;
  const label = t(autoAdvance?"autoplayOn":"autoplayOff");
  toggle.setAttribute("aria-checked",String(autoAdvance));
  toggle.setAttribute("aria-label",label);
  toggle.title = label;
  toggle.querySelector(".autoplay-switch span").innerHTML = icon(autoAdvance?"play":"pause");
}
async function act(action,value) {
  const item = watchVideo?.id===value ? watchVideo : displayed.find(v=>v.id===value);
  switch (action) {
    case "home":
      if (!watchPath()&&!scope) location.reload();
      else showLibrary("");
      break;
    case "menu": app.querySelector(".shell").classList.toggle("menu"); break;
    case "scope":
      showLibrary(value);break;
    case "back":
      if (history.state?.watchFromApp) history.back(); else showLibrary("");
      break;
    case "page": page=Number(value);rememberLibrary();await loadLibrary();break;
    case "libraryFilter":
      if (value==="all") libraryFilters.clear();
      else if (["new","today","week","unwatched","progress"].includes(value)) {
        if (libraryFilters.has(value)) libraryFilters.delete(value);else libraryFilters.add(value);
      }
      page=1;rememberLibrary();await loadLibrary();break;
    case "moveOrder": {
      const split=value.indexOf(":");
      await moveInOrder({video_id:value.slice(split+1),to:value.slice(0,split)});
      await refresh();break;
    }
    case "markWatched":
      await api(`/videos/${value}/watched`,"POST",{watched:!item.watched});
      item.watched=!item.watched;selectedVideos.delete(value);closeSelectionMenu();if(modal.open)modal.close();await refresh();break;
    case "ignoreVideo":
      await api(`/videos/${value}/ignored`,"POST",{ignored:!item.ignored});
      item.ignored=!item.ignored;selectedVideos.delete(value);closeSelectionMenu();if(modal.open)modal.close();await refresh();break;
    case "contentKind":
      if (!["videos","shorts","streams","playlists",...scope==="watched"?["history"]:[]].includes(value)) break;
      contentKind=value;channelPlaylist="";page=1;prior="";rememberLibrary();await loadLibrary();break;
    case "channelPlaylists":
      channelPlaylist="";page=1;prior="";rememberLibrary();await loadLibrary();window.scrollTo(0,0);break;
    case "openChannelPlaylist":
      channelPlaylist=value;page=1;prior="";rememberLibrary();await loadLibrary();break;
    case "refreshChannelPlaylists":
      await api(`/channels/${value}/youtube-playlists/refresh`,"POST",{});prior="";await loadLibrary();break;
    case "pinPlaylist": case "unpinPlaylist": {
      const channelId=scope.slice(8);
      if (action==="pinPlaylist") await api(`/channels/${channelId}/youtube-playlists/${encodeURIComponent(value)}/pin`,"POST",{});
      else await api(`/channels/${channelId}/youtube-playlists/${encodeURIComponent(value)}/pin`,"DELETE",{});
      channelPlaylistCache={channel:"",data:null};prior="";
      flash(t(action==="pinPlaylist"?"playlistPinned":"playlistUnpinned"));
      await refresh();break;
    }
    case "downloadPlaylist": {
      const channel=channelOf(scope.slice(8));
      const item=channelPlaylistCache.data?.playlists.find(entry=>entry.id===value);
      if (!channel||!item) break;
      try { await api(scanURL(channel.source)); }
      catch { await api("/scans","POST",{url:channel.source}); }
      await api("/scans/playlists","POST",{source:channel.source,playlist:value});
      openCatalog(channel.source,channel,{id:value,title:item.title});break;
    }
    case "toggleTheme":
      theme=theme==="light"?"dark":"light";
      localStorage.setItem("gridtube.theme",theme);applyTheme();break;
    case "catalogMore": catalog.limit+=60;await pollCatalog(catalog);break;
    case "catalogAll": catalog.limit=catalog.total;await pollCatalog(catalog);break;
    case "scan": {
      const session=catalog;
      const playlist=get("catalog-playlist").value;
      if (playlist) await api("/scans/playlists","POST",{source:value,playlist,force:true});
      else { await api("/scans","POST",{url:value}); await api("/scans/playlists","POST",{source:value,force:true}); }
      if (session!==catalog || !modal.open) break;
      session.limit=60;session.pending=true;await pollCatalog(session);break;
    }
    case "addChannel":
      simple("addChannel",field("channelUrl","","required type=url"),"startScan",async data=>{
        const {source}=await api("/scans","POST",{url:data.get("channelUrl")});
        // A channel that is already in the library opens its own catalog instead of failing on save.
        openCatalog(source,state.channels.find(channel=>channel.source===source));
      });break;
    case "localChannel": editChannel();break;
    case "edit": editChannel(channelOf(value));break;
    case "sourceChannel": {
      const {id}=await api(`/videos/${value}/source-channel`,"POST",{});
      await refresh();
      showLibrary(`channel:${id}`);
      break;
    }
    case "profile":
      await api(`/channels/${value}/profile`,"POST",{force:true});
      pendingLocalizedProfile={key:`${value}:${locale}`,until:performance.now()+45000};
      flash(t("queuedState"));break;
    case "browse": {
      const channel = channelOf(value);
      try { await api(scanURL(channel.source)); }
      catch { await api("/scans","POST",{url:channel.source}); }
      openCatalog(channel.source,channel);break;
    }
    case "link": downloadByLink();break;
    case "settings": openSettings();break;
    case "toggleAutoAdvance":
      autoAdvance=!autoAdvance;
      localStorage.setItem("gridtube.autoAdvance",String(autoAdvance));
      syncAutoplayToggle();
      if (get("player") && watchVideo) loadNext(watchVideo,get("player")).catch(error=>flash(t(error.message)));
      break;
    case "settingsTab": settingsTab(value);break;
    case "updateDependency": await runMaintenance(false);break;
    case "restartDependency": await runMaintenance(true);break;
    case "addPlaylist": editPlaylist();break;
    case "editPlaylist": editPlaylist(state.playlists.find(p=>p.id===value));break;
    case "deleteChannel": await confirmBulkRemove("channel",value);break;
    case "deletePlaylist": await confirmBulkRemove("playlist",value);break;
    case "deleteSelected": await confirmBulkRemove();break;
    case "resolutionSelected": changeResolution([...selectedVideos.values()]);break;
    case "moveSelected": moveSelected([...selectedVideos.values()]);break;
    case "addSelectedTo": addSelectedToPlaylist([...selectedVideos.values()]);break;
    case "chooseForAll": {
      const waiting=displayed.filter(awaitingResolution);
      // The Downloads page covers every waiting video; a channel or playlist covers only its own.
      changeResolution(waiting,scope==="downloads");break;
    }
    case "chooseResolution": if (item) changeResolution([item]);break;
    case "redownloadOptions": closeSelectionMenu();redownloadWithOptions(item);break;
    case "clearSelection": selectedVideos.clear();updateSelection();break;
    case "selectionMenu": {
      const anchor=get("library").querySelector(`[data-action="selectionMenu"][data-value="${CSS.escape(value)}"]`);
      if (anchor) openSelectionMenu(item,anchor);
      break;
    }
    case "selectVideo":
      if (item) {
        if (selectedVideos.has(item.id)) selectedVideos.delete(item.id);
        else selectedVideos.set(item.id,item);
        lastSelectedVideo=item.id;
        updateSelection();
      }
      closeSelectionMenu(true);
      if (modal.open) modal.close();
      break;
    case "unplaylist": await api(`/playlists/${scope.slice(9)}/videos/${value}`,"DELETE");await finish();break;
    case "watch": openWatch(value);break;
    case "removeHistory": {
      const [day,videoId]=value.split("|");
      await api("/history/remove","POST",{day,video_id:videoId});prior="";await loadLibrary();break;
    }
    case "clearHistory":
      if (!window.confirm(t("historyClearConfirm"))) break;
      await api("/history/clear","POST",{});page=1;prior="";await loadLibrary();break;
    case "toggleHistory":
      await api("/history/setting","PUT",{enabled:value==="on"});prior="";await loadLibrary();break;
    case "organize": organize(item);break;
    case "removeVideo": confirmRemove(item);break;
    case "restoreVideo": await api(`/videos/${value}/restore`,"POST",{});await refresh();break;
    case "editRetry": editRetry(item);break;
    case "retry": await api(`/videos/${value}/retry`,"POST");await refresh();break;
    case "syncPlaylist": {
      const result=await api("/playlist-downloads","POST",{url:`https://www.youtube.com/playlist?list=${encodeURIComponent(value)}`});
      flash([fill("playlistUpdated",{name:result.playlist.name}),result.queued?`${result.queued} ${t("queued")}`:t("playlistNothingMissing")].join(" · "));
      await refresh();break;
    }
    case "redownload": await api(`/videos/${value}/redownload`,"POST",{});flash(t("redownloadQueued"));showLibrary("");break;
    case "pauseQueue": case "resumeQueue": {
      await api("/queue/pause","POST",{paused:action==="pauseQueue"});
      flash(t(action==="pauseQueue"?"queue_paused":"queue_resumed"));
      await refresh();break;
    }
    case "retryQueue": {
      const {retried} = await api("/queue/retry","POST",{});
      flash(fill("retriedCount",{count:retried}));
      await refresh();break;
    }
    case "cancelQueue": {
      if (!confirm(t("cancelQueueConfirm"))) break;
      const {cancelled,failed} = await api("/queue/cancel","POST",{});
      flash([fill("cancelledCount",{count:cancelled}),failed?t("cancel_cleanup_failed"):""].filter(Boolean).join(" · "));
      await refresh();break;
    }
    case "cancelDownload": {
      const button = document.querySelector(`[data-action="cancelDownload"][data-value="${CSS.escape(value)}"]`);
      if (button) button.disabled = true;
      try {
        const result = await api(`/downloads/${value}`,"DELETE",{});
        flash(t(result.cancelling?"cancelling":"download_cancelled"));
        await refresh();
      } catch (error) {
        await refresh();
        throw error;
      } finally { if (button) button.disabled = false; }
      break;
    }
    case "seek": get("player").currentTime=Number(value);break;
    case "close": modal.close();break;
  }
}
document.addEventListener("click",event=>{
  // The mobile drawer backdrop is the shell's ::after, so its clicks target the shell itself.
  if (event.target.matches?.(".shell.menu")) { event.target.classList.remove("menu"); return; }
  const checkbox=event.target.closest("[data-select-video]");
  if (checkbox) {
    const id=checkbox.dataset.selectVideo, checked=checkbox.checked;
    const index=displayed.findIndex(v=>v.id===id), previous=displayed.findIndex(v=>v.id===lastSelectedVideo);
    const videos=event.shiftKey&&previous>=0?displayed.slice(Math.min(index,previous),Math.max(index,previous)+1):[displayed[index]];
    videos.filter(Boolean).forEach(v=>checked?selectedVideos.set(v.id,v):selectedVideos.delete(v.id));
    lastSelectedVideo=id;
    updateSelection();
    return;
  }
  const target = event.target.closest("[data-action]");
  if (!target) return;
  if (target.matches("a")) {
    if (event.ctrlKey || event.metaKey || event.shiftKey || event.altKey || event.button!==0) return;
    event.preventDefault();
  }
  act(target.dataset.action,target.dataset.value||"").catch(error=>flash(t(error.message)));
});
document.addEventListener("change",event=>{
  if (event.target.id!=="select-page") return;
  displayed.forEach(v=>event.target.checked?selectedVideos.set(v.id,v):selectedVideos.delete(v.id));
  updateSelection();
});
document.addEventListener("contextmenu",event=>{
  if (modal.open||event.target.closest("input,textarea,select")) return;
  const card=event.target.closest("#library [data-video-id]");
  const item=card&&displayed.find(video=>video.id===card.dataset.videoId);
  if (!item) return;
  event.preventDefault();
  const anchor=card.querySelector('[data-action="organize"],[data-action="selectionMenu"]');
  const point=event.clientX||event.clientY?{x:event.clientX,y:event.clientY}:null;
  openSelectionMenu(item,anchor,point);
});
document.addEventListener("pointerdown",event=>{
  if (!event.target.closest("#video-context-menu")) closeSelectionMenu();
});
document.addEventListener("keydown",event=>{
  if (!get("video-context-menu")) return;
  if (event.key==="Escape") { event.preventDefault();closeSelectionMenu(true); }
  else if (event.key==="Tab") closeSelectionMenu(true);
});
window.addEventListener("scroll",()=>closeSelectionMenu(),true);
window.addEventListener("resize",()=>closeSelectionMenu());
window.addEventListener("popstate",()=>showLocation(false,true));
document.addEventListener("visibilitychange",()=>backgroundRefresh(true));
// Images from YouTube that fail to load are hidden; inline handlers would be blocked by the CSP.
document.addEventListener("error",event=>{ if (event.target.matches?.("img[data-hide-broken]")) event.target.hidden=true; },true);
document.addEventListener("input",event=>{
  if (event.target.matches('[name="collectionColor"]')) {
    event.target.closest(".collection-picker").style.setProperty("--collection-color",event.target.value);
  }
});
await loadLocale();
shell();
refresh().catch(error=>flash(t(error.message)));
setInterval(()=>{if(!document.hidden&&(catalog?.pending||catalog?.autoPoll)&&modal.open) pollCatalog(catalog);},1600);
setInterval(pollSystem,1800);
setInterval(backgroundRefresh,2000);
