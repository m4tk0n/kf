#!/data/data/com.termux/files/usr/bin/bash
for s in $(tmux list-sessions -F '#S' 2>/dev/null | grep '^np_'); do tmux kill-session -t "$s" && echo "zastaveno $s"; done
