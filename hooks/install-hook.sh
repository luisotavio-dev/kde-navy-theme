#!/bin/sh
# Instala o gancho do pacman (precisa de sudo): sudo ./hooks/install-hook.sh
set -e
D="$(cd "$(dirname "$0")" && pwd)"
install -Dm755 "$D/pacman-post.sh" /usr/local/lib/kde-navy-theme/pacman-post.sh
install -Dm644 "$D/kde-navy-theme.hook" /etc/pacman.d/hooks/kde-navy-theme.hook
echo "Gancho instalado em /etc/pacman.d/hooks/kde-navy-theme.hook"
