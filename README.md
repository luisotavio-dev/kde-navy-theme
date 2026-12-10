# KDE Navy

Tema para o **KDE Plasma 6** baseado no Breeze, com variantes **escura** e **clara** que alternam
sozinhas com o nascer e o pôr do sol. Os painéis e menus são translúcidos com blur, os cantos são
bem arredondados, o fundo é azul-marinho e há uma barra superior fina com uma dock embaixo.

![KDE Navy: tema claro e escuro](docs/preview.png)

Testado no CachyOS (Arch) com Plasma 6.8 no Wayland, em 1920x1080.

## O que vem no tema

| Peça | Escuro | Claro |
|---|---|---|
| Tema global | `local.navy.dark` (Navy Escuro) | `local.navy.light` (Navy Claro) |
| Tema do Plasma | `breeze-dark-dots` | `breeze-light-dots` |
| Esquema de cores | `BreezeNavy` | `BreezeNavyLight` |
| Ícones | `navy-dark` (Breeze Dark + seus ícones) | `navy-light` (Breeze + seus ícones) |
| Perfil do Konsole | `Navy` | `Navy Light` |
| Papel de parede | Adwaita (escuro) | Adwaita (claro) |

Nos dois:

- **Fontes:** Inter 10 no sistema e JetBrains Mono 10 no terminal, definidas no próprio tema global.
- **Estilo dos apps:** Darkly, um fork do Breeze com barra lateral e área de arquivos do Dolphin translúcidas.
- **Janelas:** decoração Breeze, cantos de 18px sem contorno (efeito `kwin-effect-rounded-corners`).
- **Painéis, popups e widgets da área de trabalho:**
  - cantos de 18px (12px nos painéis, para permitir uma barra superior de 24px)
  - sombra suave que acompanha a curva
  - fundo na cor do esquema de cores, translúcido com blur (dock e widgets 72%, menus e popups 80%), no mesmo estilo do Dolphin e do Konsole
  - barra superior sem fundo, sem sombra e sem blur: só texto e ícones brancos sobre o papel de parede
- **Dock:** 52px de altura, com folga igual em volta dos ícones, divisor, pasta Downloads (abre como pilha) e Lixeira no fim, como no macOS. Um ponto embaixo de cada app aberto, um traço no app em foco e um ponto laranja quando o app pede atenção. O indicador continua visível com o mouse em cima.
- **Widget `local.topstats`:** uso de CPU e de RAM e temperatura em texto, na barra superior.
- **Widget `local.navyclock`:** data e hora no formato "Qui. 10 de dez. 11:30" (o relógio padrão do Plasma não deixa a primeira letra maiúscula), com o calendário do Plasma ao clicar.
- **Layout da área de trabalho**, aplicado quando o tema global é aplicado com a opção de layout marcada:
  - barra superior de 24px: menu iniciar e menu global da janela ativa (Arquivo, Editar...) à esquerda; sensores, bandeja e data/hora à direita
  - dock flutuante embaixo, com divisor, Downloads e Lixeira à direita (widget `local.navydivider`)
  - ícones da área de trabalho de 40px, em células de ~108px (17 colunas em FullHD; "Grand Theft Auto" numa linha, "VI" na de baixo), com rótulos em 9pt seminegrito, mais afastados do ícone, e sombras suaves

## Instalação

Dependências:

```sh
paru -S inter-font ttf-jetbrains-mono darkly kwin-effect-rounded-corners-git
```

Tema:

```sh
git clone https://github.com/luisotavio-dev/kde-navy-theme
cd kde-navy-theme
./install.sh
```

O `install.sh` faz o seguinte:

- instala os pacotes de tema em `~/.local/share`
- configura o Darkly, os cantos arredondados e o Konsole
- aplica o Navy Escuro e liga a alternância automática claro/escuro

Ele **não mexe no seu layout**. Para usar o layout do tema (barra superior, dock e widgets), vá em
*Configurações do Sistema → Cores e temas → Tema global → Navy*, marque **Layout da área de trabalho**
e aplique. Isso substitui os painéis atuais.

Opcional, recomendado. Requer sudo:

```sh
sudo ./hooks/install-hook.sh
```

## Ícones personalizados

Os temas de ícones `navy-dark` e `navy-light` são o Breeze Dark e o Breeze com uma camada opcional por cima, o tema `navy-custom`, gerado na sua máquina a partir dos **seus próprios ícones**. Sem essa camada, eles são exatamente o Breeze.

O repositório não traz nenhum ícone. Ícones no estilo macOS de apps e marcas (Discord, Steam, Firefox etc.) pertencem aos donos dessas marcas, então cada um usa os seus.

1. Copie o exemplo e aponte `source` para a pasta com seus ícones (`.icns`, `.png` ou `.svg`):
   ```
   mkdir -p ~/.config/kde-navy-theme
   cp examples/icons.map ~/.config/kde-navy-theme/icons.map
   ```
2. Ligue cada arquivo ao nome de ícone que o KDE procura. Um arquivo pode ter vários nomes:
   ```
   source = ~/Imagens/icones
   system/terminal.icns  = utilities-terminal org.kde.konsole
   folders/downloads.png = folder-download
   apps/steam.icns       = steam
   ```
   Para descobrir o nome que um app usa: `grep '^Icon=' /usr/share/applications/<app>.desktop`.
3. Gere o tema com `navy-icons` (o `install.sh` também roda esse comando se o mapa existir). Para a dock e o menu pegarem os ícones novos, reinicie o Plasma: `kquitapp6 plasmashell && plasmashell &`.

Como funciona:

- Nenhum arquivo `.desktop` é alterado, então atualizações dos apps não quebram nada.
- A margem transparente embutida nos ícones (comum no estilo macOS) é cortada, e um fundo quadrado opaco em volta do ícone é removido. Assim eles ficam do mesmo tamanho visual dos ícones do Breeze.
- Pastas, lixeira e ícones de sistema também podem ser trocados, não só apps.
- Ícones que não estão no mapa continuam vindo do Breeze, inclusive os monocromáticos que trocam entre claro e escuro.
- Lançadores com caminho absoluto em `Icon=` (por exemplo, atalhos de jogos criados por launchers) não são afetados.
- Ícones de bandeja que o app pede pelo nome viram monocromáticos e seguem a cor do texto no claro e no escuro (hoje: Cachy-Update). São gerados a partir dos arquivos que o próprio app instala. Apps que enviam uma imagem pronta (Discord, Telegram, ZapZap...) não podem ser trocados pelo tema; alguns têm uma opção de ícone monocromático nas próprias configurações.

## Por que as configurações ficam no tema

Tudo que o KDE permite colocar num tema global está no tema global: cores, tema do Plasma, ícones,
cursor, decoração, estilo dos apps, fontes e layout. Assim, depois de uma atualização, vale o tema
aplicado, e não configurações soltas.

O `install.sh` remove os valores definidos diretamente no sistema (cor, fonte, ícones e afins).
No KDE, esses valores têm prioridade sobre o tema global e impediriam a troca automática entre
claro e escuro.

Quatro peças não podem ficar dentro de um tema. Para elas há auto-correção:

| Peça | Risco numa atualização | O que acontece |
|---|---|---|
| Ícones da área de trabalho: 40px, rótulos em 9pt, espaço maior entre ícone e rótulo e sombras suaves (override do `org.kde.desktopcontainment`) | A cópia fica defasada quando o `plasma-desktop` atualiza | O gancho do pacman e a verificação no login recriam o override a partir da versão nova. Se o ajuste não encaixar mais, o override é removido e a área de trabalho volta ao padrão |
| Barra superior com texto e ícones brancos e sem blur (override do `Panel.qml` do shell `org.kde.plasma.desktop`) | Idem | Idem. Sem o override, a barra continua transparente, mas com texto na cor do tema e com blur |
| Cantos arredondados (efeito compilado do KWin) | Deixa de carregar quando o KWin atualiza | Uma notificação no login pede para rodar `paru -S kwin-effect-rounded-corners-git` |
| Darkly (estilo compilado) | Pode deixar de carregar quando o Qt/KDE atualiza | Uma notificação no login pede para rodar `paru -S darkly` |

Arquivos envolvidos:

- `bin/navy-desktop-override`: gera os dois overrides (ícones e rótulos da área de trabalho; cores complementares, ícones pintados na cor do texto e blur desligado na barra superior). Aceita `--check` (só regenera se a versão do Plasma mudou) e `--restart`. Os tamanhos podem ser trocados com `NAVY_DESKTOP_FONT_PT` (rótulo, padrão 9) , `NAVY_DESKTOP_ICON_PX` (ícone, padrão 40) e `NAVY_DESKTOP_CELL_PX` (largura mínima da célula, padrão 108).
- `bin/navy-theme-check` + `autostart/navy-theme-check.desktop`: verificação ao entrar na sessão.
- `hooks/`: gancho do pacman que roda o `navy-desktop-override` para cada usuário do tema depois de atualizar o `plasma-desktop`.

## Estrutura

```
look-and-feel/   temas globais (defaults + layout da área de trabalho)
desktoptheme/    temas do Plasma (painéis, popups, widgets, indicadores da dock)
color-schemes/   esquemas de cores
konsole/         perfis e esquemas do Konsole
plasmoids/       widgets local.topstats, local.navyclock e local.navydivider
icons/           temas de ícones navy-dark/navy-light (Breeze + navy-custom)
examples/        modelo do mapa de ícones pessoais
config/          configurações do Darkly e dos cantos arredondados
bin/, autostart/, hooks/   auto-correção após atualizações e navy-icons
scripts/         geradores dos SVGs (fundos, molduras, sombras)
```

## Ajustes

Os fundos e sombras são SVGs gerados pelos scripts em `scripts/`:

- `genframes.py <pasta-do-tema>`: molduras de popups e painéis a partir do tema `default` do Plasma.
- `genshadow.py <svg[,svg]> <margem> <inset>`: sombras que acompanham o raio.
- `genbg.py <opaco.svg> <translucido.svg>`: fundo dos widgets da área de trabalho.
- `set-opacity.py <pasta-do-tema> [--panels 0.72] [--widgets 0.72] [--popups 0.8]`: ajusta só a translucidez, sem regenerar nada.
- `transparent-top-panel.py <pasta-do-tema> [--undo]`: deixa só a barra superior sem fundo (elementos `north-*` do `panel-background`). Com `--undo`, ela volta a usar o mesmo fundo da dock. Rode de novo depois de regenerar os SVGs.

Por exemplo, para painéis mais transparentes nos dois temas:

```sh
for t in desktoptheme/breeze-*-dots; do scripts/set-opacity.py "$t" --panels 0.6; done
./install.sh
```

O raio é definido pela variável de ambiente `R` (padrão 18; os painéis usam `R=12`). A intensidade
da sombra é `A` em `genshadow.py`. Depois de gerar, limpe o cache e reinicie o Plasma:

```sh
rm -rf ~/.cache/ksvg-elements
kquitapp6 plasmashell && plasmashell &
```

Se a troca automática claro/escuro parar de funcionar depois de aplicar temas manualmente, recarregue o alternador:

```sh
qdbus6 org.kde.kded6 /kded org.kde.kded6.unloadModule lookandfeelautoswitcher
qdbus6 org.kde.kded6 /kded org.kde.kded6.loadModule lookandfeelautoswitcher
```

## Créditos

Este tema reúne e adapta o trabalho de outros projetos. Nenhum deles é afiliado a este repositório.

| Projeto | Autor | Licença | Uso aqui |
|---|---|---|---|
| [Papel de parede Adwaita](https://zebreus.github.io/all-gnome-backgrounds/wallpaper/02972f5d8868e0fe51a9f733c848ae5483597c9f), do [gnome-backgrounds](https://gitlab.gnome.org/GNOME/gnome-backgrounds) | GNOME Design Team | [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) | Papel de parede claro/escuro do layout (não incluído no repositório) |
| [Breeze](https://invent.kde.org/plasma/breeze) e o tema `default` do Plasma | KDE | LGPL-2.0-or-later | Base dos temas do Plasma, dos esquemas de cores e da decoração das janelas |
| [Breeze Icons](https://invent.kde.org/frameworks/breeze-icons) e cursores Breeze | KDE | LGPL-3.0-or-later | Ícones e cursor dos dois temas |
| [Darkly](https://github.com/Bali10050/darkly) | Bali10050 | GPL-2.0-or-later | Estilo dos aplicativos (dependência) |
| [KDE Rounded Corners](https://github.com/matinlotfali/KDE-Rounded-Corners) | Matin Lotfaliei | GPL-3.0 | Cantos arredondados das janelas (dependência) |
| [Inter](https://rsms.me/inter/) | Rasmus Andersson | SIL OFL 1.1 | Fonte do sistema (dependência) |
| [JetBrains Mono](https://www.jetbrains.com/lp/mono/) | JetBrains | SIL OFL 1.1 | Fonte do terminal (dependência) |
| [all-gnome-backgrounds](https://github.com/zebreus/all-gnome-backgrounds) | zebreus | — | Catálogo usado para identificar o papel de parede |

O papel de parede não faz parte do repositório. Se `~/.local/share/wallpapers/Adwaita/` ainda não existir,
o `install.sh` baixa as imagens `adwaita-l.jxl` (claro) e `adwaita-d.jxl` (escuro) do gnome-backgrounds e monta
um pacote de papel de parede do Plasma, com `contents/images/` e `contents/images_dark/`. Os créditos e a licença
ficam no `metadata.json` do pacote.

## Licença

Os arquivos deste repositório derivados do Breeze e do Plasma (temas do Plasma, esquemas de cores e
temas globais) seguem a licença original: LGPL-2.0-or-later. As dependências mantêm as licenças
listadas acima.
