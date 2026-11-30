#!/usr/bin/env bash
# SR-Source Net Plus : des photos des écrans du launcher (aucun jeu lancé), muet : l'écran titre (arcade), la
# fenêtre Online/LAN par-dessus (SRNP_ONLINE_DIALOG=1), la page Mods (SRNP_LAUNCHER_PAGE=mods : voix japonaises,
# textures HD). Un dossier utilisateur neuf dans le run : Sonic Riders et TE extraits (jonctions vers work), les
# mods HD reliés (jonctions vers les packs de work\textures), le mod des étiquettes, online.ini sur TE.
#   photos_launcher.sh   (EXE=<launcher>, ATTENTE=<s avant chaque photo, 10>) ; l'écran arcade :
#   EXE=/d/_SonicRidersSource/work/launcher_online/arcade/SR-Source.exe (Resources/title à côté)
set -uo pipefail
W=/d/_SonicRidersSource/work
L=$W/launcher_online
EXE="${EXE:-$L/SR-Source.exe}"
RUN="$L/runs/$(date +%Y%m%d-%H%M%S)-ecrans"
w() { cygpath -w "$1"; }
autres=$(tasklist.exe | grep -ciE "moderngekko|SR-Source")
if [[ "$autres" != 0 ]]; then echo "$autres processus SR-Source déjà ouverts : rien lancé"; exit 1; fi
U="$RUN/sr-source"
mkdir -p "$U/Logs" "$U/games" "$U/Mods"
cp -a "$W/userdir_modele/Config" "$U/Config"
sed -e 's/^music_volume=.*/music_volume=0/' -e 's/^game_volume=.*/game_volume=0/' \
    -e 's/^check_for_updates=.*/check_for_updates=false/' "$W/userdir_modele/config.ini" > "$U/config.ini"
w "$W/games/GXEE8P" > "$U/default-game.txt"
jonction() { powershell -NoProfile -Command "New-Item -ItemType Junction -Path '$(w "$1")' -Target '$(w "$2")' | Out-Null"; }
jonction "$U/games/GXEE8P" "$W/games/GXEE8P"
jonction "$U/games/GXSRTE" "$W/te/lad/sr-source/games/GXSRTE"
mkdir -p "$U/Mods/srnp_etiquettes"
printf 'name=srnp_etiquettes\ngame=GXEE8P\n' > "$U/Mods/srnp_etiquettes/mod.ini"
jonction "$U/Mods/srnp_etiquettes/files" "$W/etiquettes/mods/srnp_etiquettes/files"
for m in "srnp_textures_hd_GXEE8P:GXEE8P:HD textures (Sonic Riders):$W/textures/pack_hd/Vanilla(ECT_Optimized)" \
         "srnp_textures_hd_GXSRTE_base:GXSRTE:HD textures (Sonic Riders' pack, under the Sonic Riders Tournament Edition one):$W/textures/pack_hd/Vanilla(ECT_Optimized)" \
         "srnp_textures_hd_GXSRTE:GXSRTE:HD textures (Sonic Riders Tournament Edition):$W/textures/pack_hd_te/GXSRTE"; do
  IFS=: read -r id jeu nom pack <<< "$m"
  mkdir -p "$U/Mods/$id"
  printf 'name=%s\ngame=%s\n' "$nom" "$jeu" > "$U/Mods/$id/mod.ini"
  jonction "$U/Mods/$id/textures" "$pack"
  printf 'mod=%s\n' "$id" >> "$U/config.ini"
done
printf 'tag=GIBAX\nport=7850\ngame=GXSRTE\nstart_state_GXSRTE=%s\nstart_state=%s\n' \
  "$(w "$W/states/gxsrte_pret1p_metal_1tour_jit.sav")" "$(w "$W/states/gxee8p_pret1p_100pc_metal_1tour_jit.sav")" > "$U/online.ini"
photo() { powershell -NoProfile -ExecutionPolicy Bypass -File "$(w "$L/photo_pid.ps1")" -ProcessId "$1" -Png "$(w "$2")" > /dev/null; }
ecran() {  # ecran <nom> [variables...] : le launcher, ATTENTE s, une photo, fermé
  local nom=$1; shift
  (cd "$L" && env LOCALAPPDATA="$(w "$RUN")" "$@" "$EXE" --x11 "ecrans-$nom" > "$RUN/$nom.out" 2>&1) &
  sleep "${ATTENTE:-10}"
  local pid
  pid=$(powershell -NoProfile -Command "(Get-CimInstance Win32_Process -Filter \"name='SR-Source.exe'\" | Where-Object { \$_.CommandLine -like '*ecrans-$nom*' } | Select-Object -First 1).ProcessId" | tr -d '\r')
  if [[ -n "$pid" ]]; then photo "$pid" "$RUN/$nom.png"; taskkill.exe //F //PID "$pid" > /dev/null 2>&1; echo "$nom : $RUN/$nom.png"
  else echo "!! $nom : pas de launcher"; fi
  sleep 2
}
ecran 1_titre
ecran 2_online SRNP_ONLINE_DIALOG=1
ecran 3_mods SRNP_LAUNCHER_PAGE=mods
# L'écran titre arcade (Resources\title à côté du launcher) : le choix de X Netplay, avec Online / LAN.
ecran 4_netplay SRNP_NETPLAY_CHOICE=1
echo "RUN=$RUN"
