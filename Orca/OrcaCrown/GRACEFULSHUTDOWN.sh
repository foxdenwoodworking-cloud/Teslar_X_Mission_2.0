#!/bin/bash

echo "[GracefulShutdown] Initiating mission shutdown..."

CROWNS=(
  "webhooks"
  "revenue"
  "scout"
  "drone"
  "txm-worker"
  "orcacrown"
)

for svc in "${CROWNS[@]}"; do
    if systemctl list-unit-files | grep -q "^${svc}.service"; then
        echo "[GracefulShutdown] Stopping ${svc}.service..."
        if ! sudo systemctl stop "${svc}.service"; then
            echo "[GracefulShutdown] Warning: ${svc}.service did not stop cleanly."
        fi
    else
        echo "[GracefulShutdown] Skipping ${svc}.service (not installed)"
    fi
done

echo "[GracefulShutdown] All crowns processed."
echo "[GracefulShutdown] Mission closed with honor."
