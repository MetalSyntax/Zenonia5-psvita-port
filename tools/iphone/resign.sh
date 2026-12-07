#!/bin/sh
# Re-firma ad-hoc (ldid) un .app instalado, conservando entitlements. Uso: resign.sh /ruta/X.app
APP="$1"; EXE=$(plutil -key CFBundleExecutable "$APP/Info.plist" 2>/dev/null)
[ -z "$EXE" ] && EXE=$(basename "$APP" .app)
for f in $(find "$APP" -type f \( -name '*.dylib' -o -path '*.framework/*' \) ) "$APP/$EXE"; do
  file "$f" 2>/dev/null | grep -q Mach-O || [ "$f" = "$APP/$EXE" ] || continue
  ldid -e "$f" > /tmp/ent.xml 2>/dev/null
  if [ -s /tmp/ent.xml ]; then ldid -S/tmp/ent.xml "$f"; else ldid -S "$f"; fi && echo "ok $(basename "$f")"
done
