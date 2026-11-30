#!/usr/bin/env bash
# Étape 7 (01/12) : à vitesse réelle, les rejeux et le régulateur de Dolphin. Cinq runs de 120 s, l'un après
# l'autre (SRNP_COUT=1 : les frames neuves par seconde).
cd /d/_SonicRidersSource/work/phase3 || exit 1
T=${DUREE_RUN:-120}
run() { echo "=== $1"; shift; env VITESSE=1 SRNP_COUT=1 "$@" bash rollback_racers_test.sh "$T" 2>&1 | grep -E "RUN=|!!" ; }
run A ETIQUETTE=v1-regule SRNP_ROLLBACK_REGULE=1
run B ETIQUETTE=v1-tenu
run C ETIQUETTE=v1-tenu-sanscomp SRNP_ROLLBACK_COMPARE=0
run D ETIQUETTE=v1-tenu-sanscomp-p4 SRNP_ROLLBACK_COMPARE=0 ROLLBACK=1:4-4
run E ETIQUETTE=v1-temoin ROLLBACK=non
echo "=== fin"
