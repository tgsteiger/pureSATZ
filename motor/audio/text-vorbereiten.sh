#!/bin/sh
# Alt (bis 3.8) – jetzt textvor.py (Python, alle Systeme). Aufruf: sh text-vorbereiten.sh datei.txt
exec python3 "$(dirname "$0")/textvor.py" "$@"
