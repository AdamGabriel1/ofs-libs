#!/usr/bin/env bash
set -euo pipefail

version=3.0.11
asset="ofs-debian-ubuntu-x64-installer-v${version}.deb"
release="https://github.com/Samwns/Obsidian-Fault-Script/releases/download/v${version}"
script_dir=$(cd "$(dirname "$0")" && pwd)
pin="$script_dir/ofs-upstream.sha256"
temp_dir=$(mktemp -d)
trap 'rm -rf "$temp_dir"' EXIT
cd "$temp_dir"

# Referência primária: hash fixado no repositório. CHECKSUMS da release é só segunda conferência.
[ -f "$pin" ] || { echo "erro: $pin ausente" >&2; exit 1; }
pin_line=$(awk -v asset="$asset" '$2 == asset || $2 == "*" asset' "$pin")
[ -n "$pin_line" ] || { echo "erro: $asset não está em ofs-upstream.sha256" >&2; exit 1; }

curl -fsSL --retry 3 -O "$release/$asset" -O "$release/CHECKSUMS.sha256"
printf '%s\n' "$pin_line" | sha256sum -c -
awk -v asset="$asset" '$2 == asset || $2 == "*" asset' CHECKSUMS.sha256 | sha256sum -c -
sudo apt-get install -y "./$asset"
command -v ofs

# O wrapper de 3.0.11 procura ofscc/ofscc.ofs, que o pacote instala em ofscc-src.
source_tree=$(mktemp -d "$RUNNER_TEMP/ofs-source.XXXXXX")
ln -s /usr/share/ofs/ofscc-src "$source_tree/ofscc"
ln -s /usr/share/ofs/tools "$source_tree/tools"
ln -s /usr/share/ofs/stdlib "$source_tree/stdlib"
printf 'OFS_SOURCE=%s\n' "$source_tree" >> "$GITHUB_ENV"
