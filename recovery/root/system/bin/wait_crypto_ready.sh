#!/system/bin/sh
# Wait briefly for MITEE keymint to register before metadata decrypt.
i=0
while [ "$(getprop init.svc.vendor.keymint-mitee)" != "running" ] && [ "$i" -lt 20 ]; do
    sleep 0.1
    i=$((i + 1))
done
[ "$(getprop init.svc.vendor.keymint-mitee)" = "running" ] && sleep 0.3
exit 0
