#!/usr/bin/env bash
# Instala o tema Navy (claro/escuro) do KDE Plasma 6 para o usuário atual.
# Requisitos: inter-font, ttf-jetbrains-mono, darkly e kwin-effect-rounded-corners-git
#   paru -S inter-font ttf-jetbrains-mono darkly kwin-effect-rounded-corners-git
set -euo pipefail
D="$(cd "$(dirname "$0")" && pwd)"; L="$HOME/.local/share"

# Pacotes de tema (tudo que um tema do KDE consegue carregar)
mkdir -p "$L/plasma/desktoptheme" "$L/plasma/look-and-feel" "$L/color-schemes" "$L/konsole" \
         "$L/plasma/plasmoids" "$HOME/.local/bin" "$HOME/.config/autostart"
cp -r "$D"/desktoptheme/* "$L/plasma/desktoptheme/"
rm -rf "$HOME/.cache/ksvg-elements"   # o Plasma guarda os SVGs antigos em cache
cp -r "$D"/look-and-feel/* "$L/plasma/look-and-feel/"
cp "$D"/color-schemes/* "$L/color-schemes/"
cp "$D"/konsole/* "$L/konsole/"
cp -r "$D"/plasmoids/* "$L/plasma/plasmoids/"
# Temas de ícones navy-dark/navy-light: Breeze + seus ícones pessoais (navy-custom), se houver
mkdir -p "$L/icons"
cp -r "$D"/icons/* "$L/icons/"

# Papel de parede Adwaita claro/escuro (GNOME Design Team, CC BY-SA 3.0), se ainda não existir
W="$L/wallpapers/Adwaita"
if [ ! -d "$W/contents/images" ]; then
    G=https://gitlab.gnome.org/GNOME/gnome-backgrounds/-/raw/main/backgrounds
    mkdir -p "$W/contents/images" "$W/contents/images_dark"
    printf '{\n    "KPlugin": {\n        "Id": "Adwaita",\n        "Name": "Adwaita",\n        "Authors": [{ "Name": "GNOME Design Team" }],\n        "License": "CC-BY-SA-3.0"\n    }\n}\n' > "$W/metadata.json"
    curl -fsSL -H 'Accept: */*' "$G/adwaita-l.jxl" -o "$W/contents/images/4096x4096.jxl" &&
    curl -fsSL -H 'Accept: */*' "$G/adwaita-d.jxl" -o "$W/contents/images_dark/4096x4096.jxl" ||
        { echo "Aviso: não foi possível baixar o papel de parede Adwaita." >&2; rm -rf "$W"; }
fi

# Auto-correção após atualizações (override 9pt + verificação no login)
install -m755 "$D"/bin/navy-desktop-override "$D"/bin/navy-theme-check "$HOME/.local/bin/"
install -m644 "$D"/autostart/navy-theme-check.desktop "$HOME/.config/autostart/"
"$HOME/.local/bin/navy-desktop-override" || true

# Ícones pessoais (opcional): gera navy-custom se existir ~/.config/kde-navy-theme/icons.map
install -m755 "$D"/bin/navy-icons "$HOME/.local/bin/"
[ -f "$HOME/.config/kde-navy-theme/icons.map" ] && { "$HOME/.local/bin/navy-icons" || true; }

# Configurações de programas que não fazem parte de um tema
cp "$D/config/darklyrc" "$HOME/.config/darklyrc"
while IFS='=' read -r k v; do
    [[ "$k" =~ ^[A-Za-z] ]] && kwriteconfig6 --file kwinrc --group Round-Corners --key "$k" "$v"
done < "$D/config/kwinrc-rounded-corners.ini"
kwriteconfig6 --file kwinrc --group Plugins --key kwin4_effect_shapecornersEnabled true
kwriteconfig6 --file konsolerc --group "Desktop Entry" --key DefaultProfile Navy.profile
kwriteconfig6 --file konsolerc --group LightDarkTheme --key DarkThemeProfile Navy
kwriteconfig6 --file konsolerc --group LightDarkTheme --key LightThemeProfile "Navy Light"
kwriteconfig6 --file konsolerc --group LightDarkTheme --key SyncProfileWithSystemTheme true

# Valores definidos direto no sistema têm prioridade sobre o tema global; removê-los
# para que cores, ícones, estilo e fontes venham sempre do tema aplicado.
for k in ColorScheme font menuFont toolBarFont smallestReadableFont fixed; do
    kwriteconfig6 --file kdeglobals --group General --key "$k" --delete
done
kwriteconfig6 --file kdeglobals --group KDE --key widgetStyle --delete
kwriteconfig6 --file kdeglobals --group Icons --key Theme --delete
kwriteconfig6 --file kdeglobals --group WM --key activeFont --delete
kwriteconfig6 --file plasmarc --group Theme --key name --delete
kwriteconfig6 --file kcminputrc --group Mouse --key cursorTheme --delete

# Temas claro/escuro com alternância automática (nascer/pôr do sol)
kwriteconfig6 --file kdeglobals --group KDE --key DefaultDarkLookAndFeel local.navy.dark
kwriteconfig6 --file kdeglobals --group KDE --key DefaultLightLookAndFeel local.navy.light
plasma-apply-lookandfeel -a local.navy.dark
# plasma-apply-lookandfeel desliga a alternância automática; religar e recarregar o alternador
kwriteconfig6 --file kdeglobals --group KDE --key AutomaticLookAndFeel true
qdbus6 org.kde.kded6 /kded org.kde.kded6.unloadModule lookandfeelautoswitcher >/dev/null 2>&1 || true
qdbus6 org.kde.kded6 /kded org.kde.kded6.loadModule lookandfeelautoswitcher >/dev/null 2>&1 || true
qdbus6 org.kde.KWin /KWin reconfigure >/dev/null 2>&1 || true

# Reinicia o Plasma sem o cache de SVGs, para os fundos translúcidos novos valerem já
kquitapp6 plasmashell >/dev/null 2>&1 || true; sleep 2
rm -rf "$HOME/.cache/ksvg-elements"
(setsid plasmashell >/dev/null 2>&1 &)

echo "Pronto. Para o layout (barra superior, dock, widgets): Configurações > Tema global > Navy > marcar 'Layout da área de trabalho'."
echo "Opcional, regenera o override após atualizações do Plasma: sudo ./hooks/install-hook.sh"
