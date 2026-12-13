#!/bin/sh
set -eu

export DENO_INSTALL="$HOME/.deno"

if [ -x "$DENO_INSTALL/bin/deno" ]; then
    echo "Deno already installed"
else
    echo "Installing Deno..."
    curl -fsSL https://deno.land/install.sh | sh
fi

"$DENO_INSTALL/bin/deno" --version