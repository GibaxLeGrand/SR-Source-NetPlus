#!/usr/bin/env bash
# Phase 3, étape 4 : rollback forcé sur le vrai chemin du netplay (mode racers, relais local à 1 siège).
# Le runner joue en lockstep avec le relais ; après chaque pas du relais (entrées officielles appliquées par
# DriveRacers), l'état est copié avec la somme RacersHash, puis retour de 1 à 12 frames et rejeu avec les
# entrées notées (sans repasser par le relais). Au retour : RacersHash et la mémoire comparés au premier passage.
#   rollback_racers_test.sh [durée max en s]   ; ROLLBACK="1:1-12", ETAT, RANGES (@plages_g_us.txt),
#   ENTREE (course), WARMUP (120 frames de course avant le premier rollback), VITESSE (0 : sans limite),
#   JEU=TE : Tournament Edition (runner work/te/runner, module work/te/module, plages_g_racers_te.txt)
set -uo pipefail
DUREE="${1:-900}"
W=/d/_SonicRidersSource/work
PY="/c/Program Files/Python313/python.exe"
RELAIS=/d/_SonicRidersSource/SR-Source-NetPlus/tools/srnp/relais.py
if [[ "${JEU:-US}" == TE ]]; then
  CHASSIS="${CHASSIS:-$W/te/runner}"
  JEU_DIR="$W/te/lad/sr-source/games/GXSRTE"
  MODULE="${MODULE_TE:-$W/te/module/gGXSRTE_recomp_te.dll}"
  ETAT="${ETAT:-$W/states/gxsrte_pret1p_metal_1tour_jit.sav}"
  PLAGES="$W/phase3/plages_g_racers_te.txt"
  JEU_TAG=-te
else
  CHASSIS="${CHASSIS:-/d/_SonicRidersSource/SR-Source-NetPlus/build/chassis}"
  JEU_DIR="$W/games/GXEE8P"
  MODULE="$CHASSIS/gGXEE8P_recomp.dll"
  ETAT="${ETAT:-$W/states/gxee8p_pret1p_100pc_metal_1tour_jit.sav}"
  PLAGES="$W/phase3/plages_g_racers_us.txt"
  JEU_TAG=
fi
RUN="$W/runs/$(date +%Y%m%d-%H%M%S)-rollback-racers$JEU_TAG${ETIQUETTE:+-$ETIQUETTE}"
mkdir -p "$RUN/auto/commands"
w() { cygpath -w "$1"; }
autres=$(tasklist.exe | grep -ci moderngekko)
[[ "$autres" != 0 ]] && { echo "!! $autres runner(s) déjà ouverts : rien lancé"; exit 3; }
cp -a "$W/userdir_modele" "$RUN/userdir"
sed -i 's/^\[Interface\]$/[Interface]\nUsePanicHandlers = False/' "$RUN/userdir/Config/Dolphin.ini"
sed -i "s/^\[Core\]\$/[Core]\nEmulationSpeed = ${VITESSE:-0.0}/" "$RUN/userdir/Config/Dolphin.ini"
grep -q "^\[Core\]" "$RUN/userdir/Config/Dolphin.ini" || printf '[Core]\nEmulationSpeed = %s\n' "${VITESSE:-0.0}" >> "$RUN/userdir/Config/Dolphin.ini"
# GFX=Null : le backend vidéo sans rendu (mesure du coût du dessin)
GFXOPT=(); [[ -n "${GFX:-}" ]] && GFXOPT=(--graphics "$GFX")
"$PY" -I "$RELAIS" --sieges 1 --port 7845 --journal "$(w "$RUN/relais.log")" > "$RUN/relais.out" 2>&1 &
RPID=$!
sleep 1
RANGES_DEF="@$(w "$PLAGES")"  # G + le drapeau d arrivée et les structures des sièges
RB="${ROLLBACK:-1:1-12}"; [[ "$RB" == non ]] && RB=""   # ROLLBACK=non : le témoin, sans rollback
(cd "$CHASSIS" && SRNP_RELAY=127.0.0.1:7845 SRNP_SEAT=0 SRNP_SEATS=1 SRNP_RACERS=1 SRNP_TOUS_CPU=1 \
   SRNP_INPUT="${ENTREE:-course}" SRNP_COURSE_FRAMES="${CONDUITE:-2400}" SRNP_CHECK=60 SRNP_CK_LOG=1 \
   SRNP_PERSOS="${PERSOS:-0/0,10/0,1/0,3/0,7/0,14/0,13/0,6/0}" \
   SRNP_ROLLBACK_TEST="$RB" SRNP_ROLLBACK_RANGES="${RANGES:-$RANGES_DEF}" \
   SRNP_ROLLBACK_MARKS="$(w "$RUN/marques.tsv")" SRNP_ROLLBACK_WARMUP="${WARMUP:-120}" MODERNGEKKO_STATICRECOMP=1 \
   ./moderngekko-run.exe --game "$(w "$JEU_DIR")" --user-dir "$(w "$RUN/userdir")" \
   --automation-dir "$(w "$RUN/auto")" "${GFXOPT[@]}" --mute --no-mods --load-state "$(w "$ETAT")" \
   --module "$(w "$MODULE")" > "$RUN/runner.log" 2>&1) &
echo "$(date +%T) relais et runner lancés ($RUN)"
# PROFIL=1 : l'échantillonneur (~1 kHz, scripts/run/echantillonneur.py) de la photo t20 à la photo t60
EPID=""
if [[ "${PROFIL:-0}" == 1 ]]; then
  "$PY" -I "$W/scripts/run/echantillonneur.py" "$(w "$RUN/auto")" t20 t60 "$(w "$RUN/echantillons")" > "$RUN/echantillons.log" 2>&1 &
  EPID=$!
fi
T0=$SECONDS
photo() { printf 'command=screenshot\npath=%s\n' "$(w "$RUN/$1.png")" > "$RUN/auto/$1.tmp"; mv "$RUN/auto/$1.tmp" "$RUN/auto/commands/$1.txt"; }
PHOTOS=" ${PHOTOS:-20 60 120} "
fin=0
while (( SECONDS - T0 < DUREE )); do
  sleep 1
  t=$((SECONDS - T0))
  # (une photo dès que son heure est passée : un tour de boucle prend parfois plus d'une seconde)
  for p in $PHOTOS; do
    (( t >= p )) && [[ ! -f "$RUN/t$p.png" && ! -f "$RUN/auto/commands/t$p.txt" && ! -f "$RUN/auto/processed/t$p.txt" ]] && photo "t$p"
  done
  if ! tasklist.exe | grep -qi moderngekko; then echo "!! le runner s'est arrêté"; break; fi
  # la course finie (les racers rendus au jeu) : encore quelques secondes, une photo, puis arrêt
  if (( fin == 0 )) && grep -q "race over\|the results may come" "$RUN/runner.log" 2>/dev/null; then
    fin=$t; echo "$(date +%T) fin de course vue à $t s"
  fi
  if (( fin > 0 && t == fin + 5 )); then photo "fin"; fi
  (( fin > 0 && t >= fin + 8 )) && break
done
printf 'command=stop\n' > "$RUN/auto/commands/zz.txt"
sleep 6
powershell -NoProfile -Command "Get-CimInstance Win32_Process | Where-Object { \$_.Name -match 'moderngekko' -and \$_.CommandLine -like '*$(basename "$RUN")*' } | ForEach-Object { taskkill /F /T /PID \$_.ProcessId | Out-Null }"
taskkill //F //T //PID "$RPID" > /dev/null 2>&1; kill "$RPID" 2>/dev/null
grep -h "srnp rollback\|srnp racers\|srnp relay" "$RUN/runner.log" 2>/dev/null | cut -c1-400 | tail -30
if [[ -n "$EPID" ]]; then
  wait "$EPID" 2>/dev/null; cat "$RUN/echantillons.log"
  CARTES=(--carte "moderngekko-run.exe=$(w "${CARTE_RUNNER:-$W/runner-map/moderngekko-run.map}")")
  [[ -n "${CARTE_MODULE:-}" ]] && CARTES+=(--carte "ggxee8p_recomp.dll=$(w "$CARTE_MODULE")")
  "$PY" -I "$W/scripts/run/analyse_echantillons.py" "$(w "$RUN/echantillons")" "${CARTES[@]}" --top 60 > "$RUN/profil_analyse.txt" 2>&1
  echo "profil : $RUN/profil_analyse.txt"
fi
echo "RUN=$RUN"
