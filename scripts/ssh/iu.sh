$script = @'
#!/bin/sh

LOG=/mnt/sd/ssh_server.log

echo "SSH_SETUP_STARTED" > "$LOG"
sync

(
sleep 30

mkdir -p /tmp/camssh
chmod 700 /tmp/camssh

cp /mnt/sd/ssh/dropbear /tmp/camssh/dropbear
cp /mnt/sd/ssh/authorized_keys /tmp/camssh/authorized_keys

chmod 700 /tmp/camssh/dropbear
chmod 600 /tmp/camssh/authorized_keys

echo "=== VERSION ==="
/tmp/camssh/dropbear -V

echo "=== AUTHORIZED KEY ==="
ls -l /tmp/camssh/authorized_keys

if [ ! -s /tmp/camssh/authorized_keys ]; then
    echo "ERROR: PUBLIC KEY MISSING"
    sync
    exit 1
fi

echo "=== STARTING SSH SERVER ==="

/tmp/camssh/dropbear \
    -R -E -s -k \
    -D /tmp/camssh \
    -p YOUR-CAM-IP:2222 \
    -P /tmp/camssh/dropbear.pid \
    -T 3 -I 600

echo "EXIT CODE: $?"

sleep 2

echo "=== NETWORK PORTS ==="
netstat -lntup

echo "=== PROCESSES ==="
ps

echo "=== SSH_SETUP_COMPLETE ==="
sync

) >> "$LOG" 2>&1 &

exit 0
'@

[System.IO.File]::WriteAllText(
    "D:\upgrade\iu.sh",
    ($script.Replace("`r`n", "`n") + "`n"),
    [System.Text.Encoding]::ASCII
)