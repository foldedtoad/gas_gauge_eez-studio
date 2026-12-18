#!/usr/bin/env bash
# tools/build_fw.sh - build MicroPython + LVGL + eezui firmware for the Pico 2
#
# Usage (from anywhere):   ~/micropython_projects/pico-gfx/tools/build_fw.sh
# Output:                  firmware/pico-gfx.uf2   and   build.log
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BIND="$ROOT/firmware/lvgl_micropython"
EXT_CMAKE="$BIND/ext_mod/micropython.cmake"
MODULE="$ROOT/firmware/modules/eezui/micropython.cmake"

# 1. The rp2 build in lvgl_micropython ignores USER_C_MODULE on the command
#    line, so add a hook that includes our module when EEZUI_MODULE is set.
#    Idempotent: re-added automatically after a submodule reset.
if ! grep -q 'EEZUI_MODULE' "$EXT_CMAKE"; then
    printf '\n# pico-gfx hook (added by tools/build_fw.sh)\nif(DEFINED ENV{EEZUI_MODULE})\n    include($ENV{EEZUI_MODULE})\nendif()\n' >> "$EXT_CMAKE"
    echo "Added EEZUI_MODULE hook to $EXT_CMAKE"
fi

# 2. Sanity check: EEZ output must be in place.
if [ ! -f "$ROOT/firmware/modules/eezui/ui/ui.c" ]; then
    echo "ERROR: firmware/modules/eezui/ui/ui.c not found - build the EEZ project first." >&2
    exit 1
fi

# 3. Build.
export EEZUI_MODULE="$MODULE"
# The binding's "make submodules" step (first build in a fresh clone) runs
# CMake without GEN_SCRIPT set, which fails looking for gen/_api_gen_mpy.py.
export GEN_SCRIPT=python
cd "$BIND"
python3 make.py  esp32 clean BOARD=ESP32_GENERIC_S3 --flash-size=4 DISPLAY=gc9a01 "$@" 2>&1 | tee "$ROOT/build.log"


