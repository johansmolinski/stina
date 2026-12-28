#!/usr/bin/env bash
# Skapar webbversioner (WebP, 800 och 1600 px) av alla foton i assets/images/kittens-*/
# Kör efter att nya bilder lagts till: bin/bilder.sh   (kräver ImageMagick)
set -euo pipefail
cd "$(dirname "$0")/../assets/images"
if command -v magick >/dev/null; then IM=magick; else IM=convert; fi
export IM
gor() {
  src=$1; w=$2; ut="w$w/${src%.*}.webp"
  if [ -e "$ut" ] && [ ! "$src" -nt "$ut" ]; then return; fi
  mkdir -p "$(dirname "$ut")"
  "$IM" "$src" -auto-orient -resize "${w}x${w}>" -strip -quality 78 "$ut"
  echo "$ut"
}
export -f gor
for w in 800 1600; do
  find kittens-* -type f \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' \) -print0 |
    xargs -0 -P 4 -I{} bash -c 'gor "$1" "$2"' _ {} "$w"
done
