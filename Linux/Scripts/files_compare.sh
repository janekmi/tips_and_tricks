#!/usr/bin/env bash
# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright (c) 2026 Jan Michalski

set -euo pipefail

if [[ $# -ne 2 || ! -d $1 || ! -d $2 ]]; then
    printf 'Usage: %s DIR1 DIR2\n' "$0" >&2
    exit 2
fi

dir1=$(realpath -- "$1")
dir2=$(realpath -- "$2")
tmp1=$(mktemp)
tmp2=$(mktemp)
trap 'rm -f -- "$tmp1" "$tmp2"' EXIT

find "$dir1" -type f -printf '%P\t%s\n' | LC_ALL=C sort > "$tmp1"
find "$dir2" -type f -printf '%P\t%s\n' | LC_ALL=C sort > "$tmp2"

diff -u "$tmp1" "$tmp2"
