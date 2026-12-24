Name:           fparu
Version:        0.1.0
Release:        1%{?dist}
Summary:        Fedora paru-style helper for DNF, COPR, Flatpak, and Nix

License:        MIT
URL:            https://github.com/lijunyuan/fparu
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildArch:      noarch
BuildRequires:  bash
Requires:       bash
Requires:       curl
Requires:       dnf
Requires:       jq
Recommends:     fzf
Recommends:     flatpak

%description
fparu is a paru-style command-line helper for Fedora. It searches DNF,
COPR projects, Flatpak, and Nix, and can install from those sources.

It is not an AUR helper and does not install Arch packages onto Fedora.
Nix and Home Manager support is used only when those tools are already
present on the system.

%prep
%autosetup -n %{name}-v%{version}

%build

%install
install -Dpm0755 fparu %{buildroot}%{_bindir}/fparu
install -Dpm0644 fparu.1 %{buildroot}%{_mandir}/man1/fparu.1

%check
bash -n fparu
./fparu -V | grep -F '%{version}'

%files
%license LICENSE
%doc README.md
%{_bindir}/fparu
%{_mandir}/man1/fparu.1*

%changelog
* Thu Dec 24 2026 lijunyuan <lijunyuan@fedoraproject.org> - 0.1.0-1
- Initial package
