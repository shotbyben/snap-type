#!/bin/bash
# Downloads the free fonts (SIL Open Font License) the titles use, from the Google Fonts repository.
set -euo pipefail
cd "$(dirname "$0")"
G=https://raw.githubusercontent.com/google/fonts/main/ofl
while read -r name path; do [ -f "$name" ] || curl -sfL --retry 3 -o "$name" "$G/$path"; done <<'L'
Anton-Regular.ttf anton/Anton-Regular.ttf
InterTight.ttf intertight/InterTight%5Bwght%5D.ttf
Montserrat.ttf montserrat/Montserrat%5Bwght%5D.ttf
Playfair-Italic.ttf playfairdisplay/PlayfairDisplay-Italic%5Bwght%5D.ttf
FrankRuhl.ttf frankruhllibre/FrankRuhlLibre%5Bwght%5D.ttf
JetBrainsMono.ttf jetbrainsmono/JetBrainsMono%5Bwght%5D.ttf
Rubik.ttf rubik/Rubik%5Bwght%5D.ttf
Heebo.ttf heebo/Heebo%5Bwght%5D.ttf
Karantina-Bold.ttf karantina/Karantina-Bold.ttf
SuezOne-Regular.ttf suezone/SuezOne-Regular.ttf
GveretLevin-Regular.ttf gveretlevin/GveretLevin-Regular.ttf
L
