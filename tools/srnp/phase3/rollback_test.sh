#!/usr/bin/env bash
# Phase 3, étape 1 : rollback forcé dans un runner, par instantanés (SRNP_ROLLBACK_TEST, srnp_rollback.hpp).
# Un runner muet, Sonic Riders US, depuis un state de course ; à chaque nouvelle frame, retour de 1 à 12
# frames (en cycle) et rejeu avec les mêmes entrées, puis comparaison de la mémoire avec le premier passage.
#   rollback_test.sh [durée en s]   ; ROLLBACK="1:1-12", ETAT, RANGES, INPUT (neutre), WARMUP
set -uo pipefail
DUREE="${1:-120}"
W=/d/_SonicRidersSource/work
CHASSIS="${CHASSIS:-/d/_SonicRidersSource/SR-Source-NetPlus/build/chassis}"
ETAT="${ETAT:-$W/states/gxee8p_course1p_metal_1tour_jit.sav}"
RUN="$W/runs/$(date +%Y%m%d-%H%M%S)-rollback${ETIQUETTE:+-$ETIQUETTE}"
mkdir -p "$RUN/auto/commands"
w() { cygpath -w "$1"; }
autres=$(tasklist.exe | grep -ci moderngekko)
[[ "$autres" != 0 ]] && { echo "!! $autres runner(s) déjà ouverts : rien lancé"; exit 3; }
cp -a "$W/userdir_modele" "$RUN/userdir"
sed -i 's/^\[Interface\]$/[Interface]\nUsePanicHandlers = False/' "$RUN/userdir/Config/Dolphin.ini"
# VITESSE (0 : sans limite, par défaut) : les frames rejouées ne sont pas bridées au temps réel.
sed -i "s/^\[Core\]\$/[Core]\nEmulationSpeed = ${VITESSE:-0.0}/" "$RUN/userdir/Config/Dolphin.ini"
grep -q "^\[Core\]" "$RUN/userdir/Config/Dolphin.ini" || printf '[Core]\nEmulationSpeed = %s\n' "${VITESSE:-0.0}" >> "$RUN/userdir/Config/Dolphin.ini"
(cd "$CHASSIS" && SRNP_ROLLBACK_TEST="${ROLLBACK:-1:1-12}" SRNP_ROLLBACK_RANGES="${RANGES:-}" \
   SRNP_ROLLBACK_MARKS="$(w "$RUN/marques.tsv")" \
   SRNP_ROLLBACK_INPUT="${INPUT:-}" SRNP_ROLLBACK_WARMUP="${WARMUP:-120}" MODERNGEKKO_STATICRECOMP=1 \
   ./moderngekko-run.exe --game "$(w "$W/games/GXEE8P")" --user-dir "$(w "$RUN/userdir")" \
   --automation-dir "$(w "$RUN/auto")" --mute --no-mods --load-state "$(w "$ETAT")" \
   --module "$(w "$CHASSIS/gGXEE8P_recomp.dll")" > "$RUN/runner.log" 2>&1) &
echo "$(date +%T) runner lancé ($RUN)"
T0=$SECONDS
photo() { printf 'command=screenshot\npath=%s\n' "$(w "$RUN/$1.png")" > "$RUN/auto/$1.tmp"; mv "$RUN/auto/$1.tmp" "$RUN/auto/commands/$1.txt"; }
PHOTOS=" ${PHOTOS:-10 20 35} "
while (( SECONDS - T0 < DUREE )); do
  sleep 1
  t=$((SECONDS - T0))
  [[ "$PHOTOS" == *" $t "* && ! -f "$RUN/t$t.png" && ! -f "$RUN/auto/commands/t$t.txt" ]] && photo "t$t"
  if ! tasklist.exe | grep -qi moderngekko; then echo "!! le runner s'est arrêté"; break; fi
done
printf 'command=stop\n' > "$RUN/auto/commands/zz.txt"
sleep 6
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { \$_.Name -match 'moderngekko' -and \$_.CommandLine -like '*$(basename "$RUN")*' } | ForEach-Object { taskkill /F /T /PID \$_.ProcessId | Out-Null }"
grep -h "srnp rollback\|frame_count" "$RUN/runner.log" "$RUN/auto/status.txt" 2>/dev/null | cut -c1-600 | tail -20
echo "RUN=$RUN"
