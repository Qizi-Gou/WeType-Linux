lab=/opt/wetype-linux
base="$HOME/.local/share/wetype-linux"
if [[ -f "$base/use-lab" ]]; then base="$HOME/tools/wetype-lab/user"; fi
export XDG_DATA_HOME="$base/data" XDG_CONFIG_HOME="$base/config" XDG_STATE_HOME="$base/state" XDG_CACHE_HOME="$HOME/.cache/wetype-linux"
export XDG_DATA_DIRS="$lab/prefix/share:/usr/local/share:/usr/share"
export PATH="$lab/prefix/bin:/usr/bin:/bin"
export FCITX_ADDON_DIRS="$lab/prefix/lib/fcitx5:/usr/lib/x86_64-linux-gnu/fcitx5"
export WETYPE_SANDBOX="$lab/sandbox/bwrap" PYTHONDONTWRITEBYTECODE=1
unset WETYPE_RUNTIME_DIR WETYPE_ACCOUNT_STATE_DIR WETYPE_STATE_DIR WETYPE_SUPPORT_DIR WETYPE_RUNTIME_CACHE WETYPE_PYTHON WETYPE_SMOKE
