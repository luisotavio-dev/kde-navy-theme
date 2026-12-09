#!/bin/sh
# Executado pelo pacman (root) após atualizar o plasma-desktop: regenera o override
# de cada usuário que usa o tema Navy. O plasmashell em execução pega na próxima sessão.
for home in /home/*; do
    [ -f "$home/.local/share/plasma/plasmoids/org.kde.desktopcontainment/.navy-override" ] || continue
    [ -x "$home/.local/bin/navy-desktop-override" ] || continue
    user=$(stat -c %U "$home")
    runuser -u "$user" -- env HOME="$home" "$home/.local/bin/navy-desktop-override" || true
done
