#!/usr/bin/env bash
# Execute dentro da pasta Frontend em uma máquina com acesso à internet.
# URLs fornecidas pelo Figma para exportação dos ativos em 29/11/2026.
# São temporárias; o site usa apenas os arquivos locais, nunca estas URLs.
set -u
cd "$(dirname "$0")"
mkdir -p assets
HOME_ASSETS='https://www.figma.com/api/mcp/asset/4242da68-ebbd-4d53-962c-092846402ae2'
UI_ASSETS='https://www.figma.com/api/mcp/asset/8dc374a5-98df-44bd-bbd8-18c9c1c5b958'
LOGIN_ASSETS='https://www.figma.com/api/mcp/asset/7088ca24-656c-4b6a-bb61-182dab549961'
fail=0
fetch_asset(){
 local url="$1" name="$2" tmp="assets/$2.part"
 if [ -s "assets/$name" ]; then echo "Já existe: $name"; return; fi
 if curl --fail --location --silent --show-error --connect-timeout 15 --max-time 120 "$url" -o "$tmp" && python3 - "$tmp" <<'PY'
import sys
with open(sys.argv[1],'rb') as f: b=f.read(12)
if not (b.startswith(b'\x89PNG\r\n\x1a\n') or b.startswith(b'\xff\xd8\xff') or b.startswith(b'GIF8') or b.startswith(b'RIFF') and b[8:12]==b'WEBP'): sys.exit(1)
PY
 then mv "$tmp" "assets/$name"; echo "OK: $name"; else rm -f "$tmp"; echo "Falhou: $name (exporte manualmente se o link expirou)" >&2; fail=1; fi
}
fetch_asset "$UI_ASSETS/b4e5a.png" logo.png
fetch_asset "$LOGIN_ASSETS/68ab9.png" onca.png
fetch_asset "$HOME_ASSETS/ffc34.png" mapa.png
fetch_asset "$HOME_ASSETS/1bfc0.png" animal1.png
fetch_asset "$HOME_ASSETS/6437b.png" animal2.png
fetch_asset "$HOME_ASSETS/b7e36.png" animal3.png
fetch_asset "$HOME_ASSETS/acf70.png" rotina.png
fetch_asset "$HOME_ASSETS/93ed1.png" exposicao.png
fetch_asset "$HOME_ASSETS/d9ffc.png" palestra.png
fetch_asset "$HOME_ASSETS/d3d6d.png" trilha.png
exit "$fail"
