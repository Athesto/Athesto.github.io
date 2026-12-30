#!/usr/bin/env bash
set -euo pipefail # ExitOnError | UnsetError | PipelineFail

#------------------------------------------------------------------------------
# METADATA
#------------------------------------------------------------------------------

PROGRAM=$(basename "$0")

HELP=$(cat <<EOF
Usage: ${PROGRAM} [OPTION | COMMAND]

Manage the Athesto site with Pelican.

Commands:
  serve         Serve the site and rebuild on changes
  build         Generate a clean production site
  test          Run content tests
  clean         Remove the output directory

Options:
  --help        Show this help
EOF
)

[[ $# -eq 0 || "${1:-}" == "--help" ]] && printf '%s\n' "$HELP" && exit 0

#------------------------------------------------------------------------------
# FUNCTIONS
#------------------------------------------------------------------------------

APP_DIR="$(cd "$(dirname "$0")" && pwd)/pelican_app"

serve() {
    port="${1:-8000}"
    printf -v siteurl "http://localhost:%s" "$port"
    cd "$APP_DIR" || exit 1
    uv run python -m pelican ../content \
        --listen --autoreload --port "$port" \
        --extra-settings SITEURL="\"${siteurl}\"" RELATIVE_URLS=false
}

build() {
    cd "$APP_DIR"
    uv run python -m pelican ../content -s publishconf.py --delete-output-directory
}

test() {
    cd "$APP_DIR"
    uv run python -m unittest discover -s ../tests -v
}

clean() {
    rm -rf "$APP_DIR/../output"
}

#------------------------------------------------------------------------------
# ENTRYPOINT
#------------------------------------------------------------------------------

if ! declare -F -- "$1" > /dev/null; then
    printf 'Unknown command: %s\n' "$1" >&2
    exit 1
fi

TIMEFORMAT="Task completed in %3lR"
time "$@"
