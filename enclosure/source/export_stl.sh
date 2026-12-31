#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
mkdir -p STL docs
for p in controller_base controller_lid relay_base relay_lid bridge fit_controller fit_relay; do
    openscad -o "STL/$p.stl" -D "part=\"$p\"" source/Smart_Relay_Enclosure.scad > "docs/${p}_export.log" 2>&1
done
python source/validate_stl.py
