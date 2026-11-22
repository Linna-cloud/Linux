# Week 4 – Server Cloning, Backups and Database Replication

## Overview

This project demonstrates server cloning, automated backups and MariaDB replication using two virtual machines in CSC cPouta.

## Server A

Primary server running the Week 2 visitor counter application.

## Server B

Replica server created from a snapshot of Server A.

## Backup

- Source: /var/www/html
- Destination: /srv/backups/www
- Tool: rsync
- Schedule: hourly cron job

## Database Replication

- Master: Server A
- Replica: Server B
- Database: viikko2
- Table: laskuri

## Security

- Replication account: replica
- Read-only account: readonly

## Repository Contents

- backup_www.sh
- cron.txt
- replication-config.txt
- app.py
- templates/index.html

## Test Results

- Website backups successful
- MariaDB replication operational
- Replica page read-only
- Counter updates replicated from A to B
