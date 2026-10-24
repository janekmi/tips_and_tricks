#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026 Jan Michalski

# Rotate MP4 file.
set -euo pipefail

usage() {
  echo "Usage: $0 <input.mp4> <output.mp4> <clockwise|counter-clockwise>" >&2
  exit 2
}

[[ $# -eq 3 ]] || usage

input=$1
output=$2
direction=$3

[[ -f "$input" ]] || { echo "Input file not found: $input" >&2; exit 1; }

case "$direction" in
  0|0cw|0ccw)       filters="null" ;;
  90|90cw|clockwise) filters="transpose=1" ;;
  180|180cw)         filters="hflip,vflip" ;;
  270|270cw|90ccw|counter-clockwise) filters="transpose=2" ;;
  *) usage ;;
esac

# -n avoids overwriting an existing output file.
ffmpeg -n -i "$input" -vf "$filters" -c:a copy "$output"
touch -r "$input" "$output"
