#!/bin/bash

mysqldump --no-tablespaces -u pricebot -pPriceBot123! pricebot > /home/ubuntu/pricebot-app/pricebot_backup.sql

echo "Backup completed on $(date)"
