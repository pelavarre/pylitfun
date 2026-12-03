#!/bin/bash
echo |cp -ip docs/io.typescript . 2>/dev/null
(set -xe; stty size); echo + >&2; echo >&2
python3 pylitglass/sqaxels.py --
