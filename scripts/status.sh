#!/bin/sh
set -eu

base=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd -P)
rc=0
show() {
    label=$1
    path=$2
    if ! target=$(CDPATH= cd -- "$path" 2>/dev/null && pwd -P) ||
       ! root=$(git -C "$target" rev-parse --show-toplevel 2>/dev/null) ||
       [ "$(CDPATH= cd -- "$root" && pwd -P)" != "$target" ]; then
        printf '%s: checkout missing or not a Git root (%s)\n' "$label" "$path" >&2
        rc=1
        return
    fi
    if ! head=$(git -C "$target" rev-parse --short HEAD 2>/dev/null) ||
       ! changes=$(git --no-optional-locks -C "$target" status --porcelain=v1); then
        printf '%s: unable to inspect checkout (%s)\n' "$label" "$path" >&2
        rc=1
        return
    fi
    branch=$(git -C "$target" symbolic-ref --quiet --short HEAD || printf '%s' detached)
    state=clean
    [ -z "$changes" ] || state='local changes'
    printf '%s: %s @ %s [%s]\n' "$label" "$branch" "$head" "$state"
}
show 'Motion Studio' "${ARK_MOTION_STUDIO:-${DXL_MOTION_STUDIO:-$base/../motion_studio}}"
show 'Mimic Portal' "${ARK_MIMIC_PORTAL:-${DXL_MIMIC_PORTAL:-$base/../mimic_portal}}"
show 'RL Deploy' "${ARK_RL_DEPLOY:-${DXL_RL_DEPLOY:-$base/../dobot-ws/rl_deploy}}"
show 'Menagerie Lite' "${ARK_MENAGERIE_LITE:-${DXL_MENAGERIE_LITE:-$base/../menagerie_lite}}"
exit "$rc"
