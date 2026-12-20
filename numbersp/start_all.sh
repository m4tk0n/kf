#!/data/data/com.termux/files/usr/bin/bash
# Spustí každý zapnutý zdroj ve vlastní tmux session (np_<zdroj>).
cd "$(dirname "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1
command -v termux-wake-lock >/dev/null && termux-wake-lock
python run.py --init
for s in $(python run.py --list); do
  if tmux has-session -t "np_$s" 2>/dev/null; then
    echo "np_$s už běží"
  else
    tmux new-session -d -s "np_$s" "python run.py $s --loop; echo KONEC; read"
    echo "spuštěno np_$s"
  fi
done
echo "Připojit: tmux attach -t np_kdovolal   (odpojit: Ctrl-b d)   Stav: python run.py --stats"
