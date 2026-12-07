# Zenonia 5 en iPhone 6 (iOS 12.5.8, jailbreak) — estado y receta

**Estado (2026-11-11): JUGABLE.** IPA 1.1.3 (`com.gamevil.zenonia5free`), slice arm64.

Base del teléfono (ver `~/Downloads/iPhone6-instalar-juegos.md`): checkra1n + AppSync Unified +
`/var/root/resign.sh` (re-firma ad-hoc con ldid). **Substrate no inyecta en apps** (el sandbox niega
`cy:com.saurik.substrated`), así que los tweaks se cargan con `LC_LOAD_DYLIB` + dylib dentro del `.app`.

## Problema
Al iniciar sale una ventana "crear ID (Español/Números 6-12)" que vuelve a aparecer al aceptar.
Gamevil Live (`live.gamevil.com`) está muerto; el servidor `npk.gamevil.com:26380` sigue vivo pero
responde "identificación no reconocida".

## Lo que quedó aplicado (no quitar)
1. **Parche estático** `-[GamevilNeo isLogined]` → `mov w0,#1; ret`
   (arm64 vaddr `0x1001c11dc`, offset en el fat `0x4111dc`; original `fd7bbfa9fd030091`).
2. **Tweak `z5nolive.dylib`** (`tools/iphone/z5nolive.m`) dentro de `Zenonia5.app/`, cargado con
   `LC_LOAD_DYLIB @executable_path/z5nolive.dylib`. Anula GamevilNeo/gamevilLive (checkLogin, requestLogin,
   NeoGoLive, OpenGamevilLive:, ShowWebView, setVisible:, IsLiveDlg/IsDlg → NO, isLogined → YES,
   getLoginId/getLoginString → `jugador01`). También registra pilas al crear `UITextField`/abrir alertas.
3. **`/etc/hosts` del iPhone** (respaldo en `/var/root/hosts.orig`):
   ```
   192.168.3.35 npk.gamevil.com      # apuntaba al proxy de la Mac; el juego no llegó a conectarse
   127.0.0.1 nb.gamevil.com
   127.0.0.1 advance-service.gamevil.com
   ```
Con esto el juego aceptó un ID nuevo y entró. **No está confirmado cuál de los tres lo destrabó**: el proxy
(`npk_proxy.py`) no registró tráfico, así que probablemente fue que el juego no alcanzó el servidor.
Backup del binario original en el teléfono: `/var/root/Zenonia5.orig`.

## Datos de ingeniería inversa
- Login Gamevil Live = `NSUserDefaults` `_GVLive3` con largo ≥ 6 (`getLoginString`), pero el juego lo
  reescribe desde el llavero al arrancar → no sirve editar la preferencia.
- Con firma ad-hoc, los datos del juego viven en **otro container** (identificador = nombre del ejecutable).
- Textos: `zn5/data/StrUI_*.zt1` = zlib tras cabecera de 8 bytes; tabla `u16 n` + `n×u16 offsets`.
  213 = "Español/Números 6-12", 214 = "ID" (PvP/Raid). El byte global `+0x8378` es el **idioma**, no el ID.

## Rehacer desde cero
```
lipo / python: parchear isLogined (ver arriba) en una copia del binario
python3 -I add_dylib.py Zenonia5 @executable_path/z5nolive.dylib
xcrun --sdk iphoneos clang -target arm64-apple-ios12.0 -dynamiclib -O2 -fobjc-arc \
  -framework Foundation -framework UIKit -framework CoreGraphics -o z5nolive.dylib z5nolive.m
scp binario + dylib a Zenonia5.app/ ; ssh 'sh /var/root/resign.sh <ruta>/Zenonia5.app'
agregar las líneas de /etc/hosts
```
`tools/iphone/add_dylib.py` agrega un `LC_LOAD_DYLIB` al slice arm64 usando el relleno del header (sin herramientas externas).

## Archivos
- `tools/iphone/z5nolive.m` — tweak.
- `tools/iphone/add_dylib.py`, `tools/iphone/resign.sh` — inyección de dylib y re-firma.
- `tools/iphone/npk_proxy.py` — proxy con log hex hacia `npk.gamevil.com:26380` (diagnóstico).
