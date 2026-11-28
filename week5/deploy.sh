#!/bin/bash

cd /home/ubuntu/week2

git pull

sudo systemctl restart week5-chat

curl http://127.0.0.1:8001/health

