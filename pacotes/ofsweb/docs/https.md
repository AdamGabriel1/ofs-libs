# HTTPS com proxy reverso

O ofsweb fala HTTP/1.1 puro e não implementa TLS. Em produção, coloque um proxy
reverso na frente que termina o HTTPS e encaminha para o ofsweb em
`127.0.0.1`.

Por padrão `serve` escuta em `127.0.0.1` (ver `listen_host` em
`lib/ofsweb.ofs`), então o ofsweb só aceita conexões locais. O proxy, rodando
na mesma máquina, é o único ponto exposto à rede.

```
Internet --HTTPS:443--> proxy (Caddy ou nginx) --HTTP:8080--> ofsweb (127.0.0.1)
```

Não use `listen_host(app, "0.0.0.0")` para isso: sem o proxy, o tráfego
seria HTTP em texto puro, exposto na rede.

## Caddy

Caddy obtém e renova o certificado automaticamente (Let's Encrypt) quando o
domínio aponta para o servidor e as portas 80 e 443 estão livres.

`/etc/caddy/Caddyfile`:

```
exemplo.com {
    reverse_proxy 127.0.0.1:8080
}
```

Recarregue: `sudo systemctl reload caddy`.

## nginx

nginx não obtém certificado sozinho. Use certbot ou um certificado próprio.

`/etc/nginx/sites-available/exemplo.com`:

```nginx
server {
    listen 80;
    server_name exemplo.com;
    return 301 https://$host$request_uri;
}

server {
    listen 443 ssl http2;
    server_name exemplo.com;

    ssl_certificate     /etc/letsencrypt/live/exemplo.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/exemplo.com/privkey.pem;

    add_header Strict-Transport-Security "max-age=31536000" always;

    location / {
        proxy_pass http://127.0.0.1:8080;
        proxy_http_version 1.1;
        proxy_set_header Host              $host;
        proxy_set_header X-Real-IP         $remote_addr;
        proxy_set_header X-Forwarded-For   $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

Ative com `sudo nginx -t && sudo systemctl reload nginx`.

## Observações

- `X-Forwarded-Proto` e `X-Forwarded-For` são enviados pelo proxy. O ofsweb
  não os interpreta; a aplicação decide se confia neles.
- O limite de corpo do ofsweb é 64 KiB por padrão (`limits(app, cabecalhos,
  corpo)`). Se a aplicação aumentar esse limite, aumente também
  `client_max_body_size` no nginx; no Caddy não há limite por padrão.
- HSTS é responsabilidade do proxy; o exemplo acima define `max-age` de um ano.
  Só adicione `includeSubDomains` ou `preload` depois de confirmar que todos os
  subdomínios servem HTTPS.
- Não exponha a porta 8080 no firewall. Com o padrão `127.0.0.1` ela nem
  chega à rede.
