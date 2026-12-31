cd /home/claude/g/t
(python3 hand.py pc 240 k1 2 > /tmp/k1.txt 2>&1; python3 hand.py phonel 240 k3 2 > /tmp/k3.txt 2>&1) &
(python3 hand.py ipad 240 k2 3 > /tmp/k2.txt 2>&1; python3 hand.py phone 240 k4 3 > /tmp/k4.txt 2>&1) &
wait; echo done > /tmp/k.done
