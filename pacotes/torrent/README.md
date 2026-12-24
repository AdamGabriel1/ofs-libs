# torrent

Lê o conteúdo de um `.torrent` (arquivos, tamanhos, rastreadores, infohash) e monta ou lê links magnet.

## Uso

O exemplo abaixo é `exemplos/uso.ofs` e roda na suíte. Em um projeto com o pacote instalado, troque o
`attach` por `attach {torrent}`.

```ofs
attach {F:../lib/torrent.ofs}

core main() {
    forge m: Magnet = magnet_le("magnet:?xt=urn:btih:000102030405060708090a0b0c0d0e0f10111213&dn=distro.iso&tr=udp%3A%2F%2Ftracker.exemplo%3A80");
    echo(m.nome, " ", m.infohash);
    echo(m.rastreadores[0]);                       // udp://tracker.exemplo:80
    // de um arquivo: Torrent com nome, arquivos, tamanhos e infohash
    forge t: Torrent = torrent_abre("distro.torrent");
    if (!t.ok) { echo(t.erro); }                   // nao abriu distro.torrent
}
```

## API

| Função | O que faz |
|---|---|
| `torrent_le(dados: Array<stone>) -> Torrent` | Le os bytes de um .torrent. Arquivo com caminho que sairia da pasta ("..", "/") e recusado. |
| `torrent_abre(caminho: obsidian) -> Torrent` | Le um arquivo .torrent do disco. |
| `torrent_magnet(t: Torrent) -> obsidian` | Link magnet de um torrent. |
| `magnet_le(link: obsidian) -> Magnet` | Le um link magnet. ok e false se nao houver um infohash v1 valido. |

Tipos:

```ofs
monolith TorrentArq { caminho: obsidian  tamanho: stone }
monolith Torrent { ok: bool  erro: obsidian  nome: obsidian  infohash: obsidian  comentario: obsidian  privado: bool  tamanho_peca: stone  pecas: stone  total: stone  rastreadores: Array<obsidian>  arquivos: Array<TorrentArq> }
monolith Magnet { ok: bool  infohash: obsidian  nome: obsidian  rastreadores: Array<obsidian> }
```

## Limites

- Não baixa nem semeia.
- Só BitTorrent v1: torrents só v2 são recusados e, nos híbridos, vale a parte v1.
- Não confere os hashes das peças contra arquivos do disco.

## Testes

```bash
bash pacotes/torrent/tests/run.sh
```

## Dependências

- `bencode`
- `codificacao`
