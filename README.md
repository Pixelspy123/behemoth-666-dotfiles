# Behemoth-666 — Arch Linux Dotfiles

Personal Arch Linux desktop configuration, managed with [chezmoi](https://www.chezmoi.io/) and Git.

This repository contains the configuration, scripts, themes, and package manifests for my main desktop: **Behemoth-666**.

The desktop is built around Hyprland and Caelestia, with a minimal, Nothing OS-inspired aesthetic, dynamic wallpaper-based colors, and a customized workflow.

> **Status:** Personal configuration. Review before applying to another machine. Some components depend on specific hardware, installed applications, and external projects.

## System specifications

| Component        | Configuration                               |
| ---------------- | ------------------------------------------- |
| OS               | Arch Linux                                  |
| Desktop          | Hyprland                                    |
| Shell            | Fish                                        |
| Terminal         | Kitty                                       |
| Launcher / Shell | Caelestia                                   |
| CPU              | Intel Core i5-13400                         |
| GPU              | NVIDIA GeForce RTX 3050 8GB + Intel UHD 730 |
| RAM              | 32 GB DDR4                                  |
| Motherboard      | MSI PRO B760M-E DDR4                        |
| Monitor          | MSI MP225, 1920×1080, 100Hz                 |
| Bootloader       | systemd-boot                                |
| Filesystem       | Btrfs (root), ext4 (games)                  |

## Desktop environment

- **Hyprland** — window management, animations, keybindings, rules, and monitor configuration.
- **Caelestia** — desktop shell, wallpaper-reactive colors, and desktop integration.
- **Quickshell** — custom desktop components and widgets.
- **Fish + Oh My Posh** — interactive shell and prompt.
- **Kitty** — terminal emulator.
- **Fastfetch** — system information with custom Pokémon artwork.
- **Zed** — code editor.
- **MPV + ModernZ** — customized media player interface.

## Repository contents

### Configuration — `dot_config/`

| Directory                 | Purpose                                    |
| ------------------------- | ------------------------------------------ |
| `hypr/`                   | Hyprland configuration and Hyprmod profile |
| `caelestia/`              | Caelestia shell and user settings          |
| `quickshell/`             | Custom Quickshell projects                 |
| `fish/`                   | Fish shell configuration and functions     |
| `kitty/`                  | Terminal configuration                     |
| `oh-my-posh/`             | Prompt theme                               |
| `fastfetch/`              | Fastfetch configuration and artwork        |
| `zed/`                    | Editor settings, keybindings, and theme    |
| `mpv/`                    | MPV and ModernZ configuration              |
| `cava/`                   | Audio visualizer configuration and shaders |
| `gtk-3.0/`, `gtk-4.0/`    | GTK styling                                |
| `btop/`, `nvtop/`         | System monitoring themes                   |
| `MangoHud/`               | Gaming overlay configuration               |
| `fuzzel/`                 | Application launcher                       |
| `dripfetch/`              | Custom system information presets          |
| `shelly/`                 | Shelly configuration                       |
| `systemd/`                | Custom user services and path units        |
| `uwsm/`                   | UWSM environment                           |
| `autostart/`              | Desktop autostart entries                  |
| `desktop-widget-control/` | Desktop widget control configuration       |

### Custom scripts — `dot_local/bin/`

Includes scripts for:

- Caelestia integration and color synchronization.
- Obsidian theme synchronization.
- Wallpaper and animation management.
- Fastfetch and Dripfetch utilities.
- Spotify Wayland integration.
- YouTube downloading and metadata fixes.
- Wallpaper contact sheets and scanning.
- Custom desktop controls.

### Package manifests — `docs/`

- `packages-repo.txt` — explicitly installed official repository packages.
- `packages-aur.txt` — explicitly installed foreign/AUR packages.

These are package snapshots, not a complete list of every dependency or package installed on the system.

## Installation and restoration

### 1. Install prerequisites

Install Arch Linux first, configure your user account, and install Git and chezmoi.

### 2. Clone the repository

Initialize chezmoi with this repository:

```fish
chezmoi init <repository-url>
```

### 3. Review the changes

Before applying anything:

```fish
chezmoi diff
chezmoi managed
```

Review machine-specific settings and external dependencies.

### 4. Apply configurations

```fish
chezmoi apply
```

Some applications and services may need to be installed or enabled separately.

### 5. Restore packages

From the repository root, review the package lists before installing.

Official repository packages:

```fish
sudo pacman -S --needed - < docs/packages-repo.txt
```

Foreign/AUR packages require an AUR helper, such as `yay`:

```fish
yay -S --needed - < docs/packages-aur.txt
```

## External dependencies and notes

Some configurations rely on projects or applications maintained separately.

- **desktop-widget-control:** [GitHub repository](https://github.com/lunanoir21/desktop-widget-control). The systemd service expects the project at `~/Downloads/desktop-widget-control`.
- **Free Download Manager:** the autostart entry expects `/opt/freedownloadmanager/fdm`.
- **Obsidian:** the Caelestia synchronization script defaults to `/games/obsidian vault`. Set `OBSIDIAN_VAULT` to use a different vault location.
- **Caelestia, Hyprland, Quickshell, and Hyprmod:** versions and integrations may need to match the original setup.

## Portability

Home-directory paths in selected configurations use chezmoi templates and resolve through the current user's home directory.

Some settings remain hardware- or machine-specific, including monitor configuration, Hyprland profile selection, and external storage paths.

Review these before applying the repository to another machine.

## Maintenance

Update package snapshots when the installed package inventory changes:

```fish
pacman -Qqen > docs/packages-repo.txt
pacman -Qqem > docs/packages-aur.txt
```

Review changes before committing:

```fish
git status
git diff --check
```

## License

Personal configuration repository. Individual projects and bundled assets may retain their own licenses. Check their respective upstream licenses before redistribution.

## Modern Minimal UI Sounds

The desktop uses [Modern Minimal UI Sounds](https://github.com/cadecomposer/modern-minimal-ui-sounds)
for system and window audio feedback.

### Dependency

Install the sound pack into:

`~/.local/share/sounds/modern-minimal-ui-sounds`

The audio files are not redistributed by this repository.

### Managed components

- `~/.local/bin/modern-sound` — Fish sound-event helper.
- `~/.local/bin/modern-usb-sounds.py` — USB connect/disconnect listener.
- `~/.local/bin/empty-trash` — Trash cleanup with sound feedback.
- `modern-sounds-session.service` — Login/logout sounds.
- `modern-usb-sounds.service` — USB sound listener.
- `~/.config/Thunar/uca.xml` — Thunar Empty Trash action.
- Hyprland `keybinds.lua` — Workspace, window, group, floating and volume sounds.
- Hyprland `execs.lua` — Window open/close sounds.

### Requirements

PipeWire, `paplay`, Fish, Python 3, `udevadm`, `gio`, and `trash-empty`.

Enable the services:

`systemctl --user enable --now modern-sounds-session.service modern-usb-sounds.service`

Caelestia notification and battery integrations and GTK sound-theme settings remain
separate live-system configurations; they are not managed by this repository.
