#!/bin/bash
# cleanup_logs.sh — truncate .log older than 7 days; remove old archives (.gz)
LOGPATH="/var/log"

# Truncate plain .log files older than 7 days
find "$LOGPATH" -type f -name "*.log" -mtime +7 -exec sh -c '> "{}"' \;

# Remove rotated/compressed logs older than 30 days
find "$LOGPATH" -type f -name "*.gz" -mtime +30 -delete
# sudo logrotate -f /etc/logrotate.d/nginx
