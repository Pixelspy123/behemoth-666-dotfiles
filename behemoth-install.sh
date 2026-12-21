#!/usr/bin/env bash
#
# Behemoth-666 first-pass restoration installer
# Run from a local clone of Pixelspy123/behemoth-666-dotfiles:
#   bash ./behemoth-install.sh
#
# This script installs the repository's package manifests and applies the
# repository's chezmoi source. It deliberately does NOT partition disks,
# install/configure a bootloader, rewrite mkinitcpio, enable services, or
# download third-party assets whose provenance has not been reviewed.

set -Eeuo pipefail

REPO_URL="https://github.com/Pixelspy123/behemoth-666-dotfiles.git"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_PACKAGES="${SCRIPT_DIR}/docs/packages-repo.txt"
AUR_PACKAGES="${SCRIPT_DIR}/docs/packages-aur.txt"

log()  { printf '\n\033[1;34m[Behemoth-666]\033[0m %s\n' "$*"; }
warn() { printf '\n\033[1;33m[WARNING]\033[0m %s\n' "$*" >&2; }
die()  { printf '\n\033[1;31m[ERROR]\033[0m %s\n' "$*" >&2; exit 1; }
confirm() {
    local answer
    read -r -p "$1 [y/N] " answer
    [[ "$answer" == [yY] || "$answer" == [yY][eE][sS] ]]
}
[[ -f /etc/arch-release ]] || die "This installer is intended for Arch Linux."
[[ "$(id -u)" -ne 0 ]] || die "Do not run this installer as root; it will call sudo when needed."
command -v sudo >/dev/null 2>&1 || die "sudo is required."
[[ -f "$REPO_PACKAGES" && -f "$AUR_PACKAGES" ]] || \
    die "Run this script from the root of the cloned dotfiles repository."

log "Repository: $SCRIPT_DIR"
log "This installer will install the package manifests and offer to apply dotfiles."
warn "Review the package manifests before continuing. AUR packages are third-party build recipes."
warn "This is not a disk installer. It will not format or repartition any drive."

if ! confirm "Continue with Behemoth-666 package installation?"; then
    log "Cancelled without making changes."
    exit 0
fi

log "Enabling the official multilib repository if it is currently disabled."
if ! awk '
    /^\[multilib\]/ { in_multilib=1; found=1; next }
    /^\[/ && in_multilib { in_multilib=0 }
    in_multilib && /^Include[[:space:]]*=/ { include=1 }
    END { exit !(found && include) }
' /etc/pacman.conf; then
    sudo cp -a /etc/pacman.conf "/etc/pacman.conf.behemoth-backup.$(date +%Y%m%d-%H%M%S)"
    sudo sed -i '/^[[:space:]]*#\[multilib\]/,/^[[:space:]]*#Include = \/etc\/pacman.d\/mirrorlist/s/^[[:space:]]*#//' /etc/pacman.conf
fi

log "Refreshing system databases and installing bootstrap tools."
sudo pacman -Syu --needed git base-devel chezmoi

mapfile -t repo_pkgs < <(grep -Ev '^[[:space:]]*(#|$)' "$REPO_PACKAGES")
((${#repo_pkgs[@]} > 0)) || die "The official package manifest is empty."

log "Installing ${#repo_pkgs[@]} official repository packages."
sudo pacman -S --needed "${repo_pkgs[@]}"

if ! command -v paru >/dev/null 2>&1; then
    log "Bootstrapping paru from the AUR."
    build_dir="$(mktemp -d -t behemoth-paru.XXXXXX)"
    trap 'rm -rf "${build_dir:-}"' EXIT
    git clone https://aur.archlinux.org/paru.git "$build_dir/paru"
    (cd "$build_dir/paru" && makepkg -si)
    rm -rf "$build_dir"
    trap - EXIT
fi

mapfile -t aur_pkgs < <(grep -Ev '^[[:space:]]*(#|$)' "$AUR_PACKAGES")
((${#aur_pkgs[@]} > 0)) || die "The AUR package manifest is empty."

log "Installing ${#aur_pkgs[@]} AUR packages. Review build prompts carefully."
paru -S --needed "${aur_pkgs[@]}"

log "Package installation phase finished."

warn "Before applying, inspect the diff. The repository contains machine-specific settings."
if confirm "Show the chezmoi diff now?"; then
    chezmoi --source-path "$SCRIPT_DIR" diff || true
fi

if confirm "Apply this repository's chezmoi configuration to your home directory?"; then
    chezmoi --source-path "$SCRIPT_DIR" apply
    log "Dotfiles applied."
else
    warn "Dotfiles were not applied. You can apply them later with:"
    printf 'chezmoi --source-path %q apply\n' "$SCRIPT_DIR"
fi

cat <<'EOF'

Behemoth-666 first-pass installer finished.

Still requires separate review/setup:
  - systemd-boot, partitions, Btrfs subvolumes and mount configuration
  - NVIDIA/kernel compatibility and initramfs verification
  - greetd/login configuration and default-session verification
  - enabling and testing user/system services
  - external desktop-widget-control project
  - Modern Minimal UI Sounds audio asset pack
  - Obsidian vault path and other external storage paths
  - wallpaper and other assets not tracked in this repository

Do not wipe or repartition a disk using this script. Review the machine-specific
settings and verify that you can reach a working TTY before switching sessions.
EOF
