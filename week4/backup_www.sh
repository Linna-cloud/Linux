#!/bin/bash

DATE=$(date +%F-%H-%M)

rsync -av \
/var/www/html/ \
ubuntu@192.168.1.232:/srv/backups/www/$DATE/

if [ $? -eq 0 ]
then
    echo "$DATE SUCCESS" >> /var/log/backup_www.log
else
    echo "$DATE FAILED" >> /var/log/backup_www.log
fi
