#!/usr/bin/env bash
# Regenerate a board's fab files, in the layout the PowerBoards repo uses:
#
#   scripts/export_production.sh                    # the JLCPCB board (switchboard-jlc)
#   scripts/export_production.sh switchboard-jlc    # the same, named
#
# Writes, under PCB/v1.x/<board>/production/:
#   bom/<board>-bom.csv         purchasing BOM (stackup bom --locked)
#   gerbers/                    Gerbers (Protel extensions, X2), PTH/NPTH Excellon drills, drill maps, job file
#   placement/<board>-pos.csv   placement file, mm, both sides, DNP excluded
#   jlcpcb/<board>-gerbers.zip  everything in gerbers/, ready to upload to a fab
#   <archive>.zip, <archive>_bom.csv, <archive>_positions.csv, <archive>_designators.csv, netlist.ipc
#                               the Fabrication Toolkit's JLCPCB set (archive name from
#                               fabrication-toolkit-options.json)
#   misc/                       local only (git-ignored): the DRC report and a STEP model
#
# It stops before exporting if DRC reports an error or an unconnected pad. It reads the board and
# never writes it, so it is safe with the board open in KiCad (it exports what is saved). The
# Fabrication Toolkit runs on a scratch copy. Run from the repository root.
set -euo pipefail

APP=/Applications/KiCad/KiCad.app/Contents
K=${KICAD_CLI:-$APP/MacOS/kicad-cli}
KPY=${KICAD_PYTHON:-$APP/Frameworks/Python.framework/Versions/Current/bin/python3}
LAYERS=F.Cu,B.Cu,F.Paste,B.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts
TOOLKIT=com_github_bennymeg_JLC-Plugin-for-KiCad

boards=("$@")
[ ${#boards[@]} -eq 0 ] && boards=(switchboard-jlc)

toolkit_dir() {
    for d in $(ls -d "$HOME"/Documents/KiCad/*/3rdparty/plugins 2>/dev/null | sort -r); do
        [ -f "$d/$TOOLKIT/thread.py" ] && { echo "$d"; return; }
    done
    echo "Fabrication Toolkit not found: install it from KiCad's Plugin and Content Manager" >&2
    exit 1
}

for b in "${boards[@]}"; do
    dir="PCB/v1.x/$b"
    pcb="$dir/$b.kicad_pcb"
    out="$dir/production"
    [ -f "$pcb" ] || { echo "no board at $pcb" >&2; exit 1; }
    # The board names its circuit in the .stackup_sch sidecar, relative to the board.
    kdl="$dir/$(head -1 "$dir/$b.stackup_sch")"
    echo "== $b ($kdl)"
    mkdir -p "$out"/{bom,gerbers,placement,jlcpcb,misc}

    stackup check "$kdl" --locked

    drc="$out/misc/$b-drc.rpt"
    "$K" pcb drc --refill-zones --severity-all --format report -o "$drc" "$pcb" >/dev/null || true
    grep -q "Found 0 unconnected pads" "$drc" || { echo "DRC: unconnected pads, see $drc" >&2; exit 1; }
    if grep -q "; error" "$drc"; then echo "DRC: errors, see $drc" >&2; exit 1; fi

    stackup bom "$kdl" --locked > "$out/bom/$b-bom.csv"

    find "$out/gerbers" -type f ! -name .gitkeep -delete
    "$K" pcb export gerbers --check-zones --layers "$LAYERS" --subtract-soldermask -o "$out/gerbers/" "$pcb" >/dev/null
    "$K" pcb export drill --excellon-separate-th --generate-map --map-format gerberx2 -o "$out/gerbers/" "$pcb" >/dev/null
    "$K" pcb export pos --format csv --units mm --side both --exclude-dnp -o "$out/placement/$b-pos.csv" "$pcb" >/dev/null
    "$K" pcb export step --force -o "$out/misc/$b.step" "$pcb" >/dev/null 2>&1

    rm -f "$out/jlcpcb/$b-gerbers.zip"
    (cd "$out/gerbers" && find . -type f ! -name .gitkeep -exec basename {} \; | sort | xargs zip -q "../jlcpcb/$b-gerbers.zip")

    # Fabrication Toolkit, headless. Its cli.py calls pcbnew.GetBoard(), which is None outside the
    # editor, so the runner hands it the board it loaded.
    opts="$dir/fabrication-toolkit-options.json"
    archive=$("$KPY" -c 'import json,sys; print(json.load(open(sys.argv[1]))["ARCHIVE_NAME"])' "$opts")
    tmp=$(mktemp -d)
    cp "$pcb" "$dir/$b.kicad_pro" "$tmp/"
    cat > "$tmp/run_toolkit.py" <<'PY'
import importlib, json, sys
import pcbnew
plugins, board_path, options_path = sys.argv[1:4]
sys.path.insert(0, plugins)
pkg = "com_github_bennymeg_JLC-Plugin-for-KiCad"
thread = importlib.import_module(pkg + ".thread")
O = importlib.import_module(pkg + ".options")
saved = json.load(open(options_path))
loaded = {}
_load = pcbnew.LoadBoard
def load(path):
    loaded["board"] = _load(path)
    return loaded["board"]
pcbnew.LoadBoard = load
pcbnew.GetBoard = lambda: loaded.get("board")
options = {
    O.ARCHIVE_NAME: saved["ARCHIVE_NAME"], O.EXTRA_LAYERS: saved["EXTRA_LAYERS"],
    O.ALL_ACTIVE_LAYERS_OPT: saved["ALL_ACTIVE_LAYERS"], O.EXTEND_EDGE_CUT_OPT: saved["EXTEND_EDGE_CUT"],
    O.ALTERNATIVE_EDGE_CUT_OPT: saved["ALTERNATIVE_EDGE_CUT"], O.AUTO_TRANSLATE_OPT: saved["AUTO TRANSLATE"],
    O.AUTO_FILL_OPT: saved["AUTO FILL"], O.EXCLUDE_DNP_OPT: saved["EXCLUDE DNP"],
    O.BACKUP_OPT: saved["BACKUP_OPT"],
}
thread.ProcessThread(wx=None, cli=board_path, options=options, openBrowser=False, nonInteractive=True).join()
PY
    "$KPY" "$tmp/run_toolkit.py" "$(toolkit_dir)" "$tmp/$b.kicad_pcb" "$opts" >/dev/null 2>&1 || true
    for f in "$archive.zip" "${archive}_bom.csv" "${archive}_positions.csv" "${archive}_designators.csv" netlist.ipc; do
        [ -f "$tmp/production/$f" ] || { echo "Fabrication Toolkit didn't write $f" >&2; exit 1; }
        cp "$tmp/production/$f" "$out/$f"
    done
    rm -rf "$tmp"

    echo "   $(ls "$out/gerbers" | wc -l | tr -d ' ') files in gerbers/, $(unzip -l "$out/jlcpcb/$b-gerbers.zip" | tail -1 | awk '{print $2}') in the zip; toolkit set $archive.zip"
done
