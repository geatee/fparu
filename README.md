# fparu

Fedora paru-style helper for DNF, COPR, Flatpak, and Nix.

This is not an AUR helper. It does not install Arch packages onto Fedora.

![fparu -Syu updating DNF, Flatpak, and Nix](screenshots/fparu-syu.jpg)

## Install from source

```bash
git clone https://github.com/lijunyuan/fparu.git
cd fparu
sudo install -m0755 fparu /usr/local/bin/fparu
```

Or build an RPM:

```bash
make rpm
sudo dnf install noarch/fparu-0.1.0-1.fc45.noarch.rpm
```

## Install from COPR

After the COPR project is published:

```bash
sudo dnf copr enable lijunyuan/fparu
sudo dnf install fparu
```

## Usage

```
fparu -Ss <query>          Search DNF, COPR, Flatpak, Nix
fparu -S <pkg...>          Install packages
fparu -R <pkg...>          Remove packages
fparu -Syu                 Update DNF, Flatpak, and Nix/Home Manager
fparu -Q [pkg]             List installed DNF packages
fparu -Si <pkg>            Show DNF package info
fparu [query]              Interactive search (fzf)

Prefixes:
  pkg                      DNF
  dnf:pkg                  DNF
  copr:owner/project[/pkg]
  flatpak:app.id
  nix:pkg
```

## License

MIT
