#!/usr/bin/env bash
# X-E: tag each CLI process's coverage with the command it ran (first words that are not options or values).
ctx=""; n=0
for a in "$@"; do case "$a" in -*) ;; *) if [ $n -lt 3 ] && [[ "$a" =~ ^[a-z][a-z-]*$ ]]; then ctx="$ctx${ctx:+ }$a"; n=$((n+1)); else [ $n -gt 0 ] && break; fi;; esac; done
export XE_CTX="${ctx:-bare}"
exec "$XE_REAL_SK" "$@"
