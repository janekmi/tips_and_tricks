#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026 Jan Michalski

set -euo pipefail

if [[ $# -lt 2 || $# -gt 3 ]]; then
    echo "Usage: $0 INPUT_DIR OUTPUT_DIR [MAX_EDGE]"
    echo "Example: $0 extracted scaled 2560"
    exit 1
fi

input_dir=$1
output_dir=$2
max_edge=${3:-1024}

if ! command -v magick >/dev/null 2>&1; then
    echo "Error: ImageMagick 'magick' command not found. Install it first."
    exit 1
fi

mkdir -p "$output_dir"

find "$input_dir" -maxdepth 1 -type f \
    \( -iname '*.jpg' -o -iname '*.jpeg' -o -iname '*.png' \
       -o -iname '*.tif' -o -iname '*.tiff' -o -iname '*.bmp' \) \
    -print0 |
while IFS= read -r -d '' file; do
    filename=$(basename "$file")
    output="$output_dir/$filename"

    # The '>' means images smaller than the limit are left at their original size.
    if [[ "$filename" =~ \.[jJ][pP][eE]?[gG]$ ]]; then
        magick "$file" -resize "${max_edge}x${max_edge}>" -quality 92 "$output"
    else
        magick "$file" -resize "${max_edge}x${max_edge}>" "$output"
    fi

    echo "Saved: $output"
done
