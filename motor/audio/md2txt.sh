#!/bin/sh
# Alt (bis 3.8) – jetzt md2txt.py (Python, alle Systeme). Gleiche Umgebung: MD, ZIEL, TIEFE, TABELLEN, PLATZHALTER
exec python3 "$(dirname "$0")/md2txt.py" "$@"
