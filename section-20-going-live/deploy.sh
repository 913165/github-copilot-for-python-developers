#!/bin/sh
set -eu

git pull --ff-only
docker compose up -d --build
docker image prune -f

for attempt in 1 2 3 4 5; do
    if response=$(curl -fsS --max-time 5 https://lunch.example.com/health) &&
        printf '%s' "$response" | python3 -c \
            'import json, sys; sys.exit(json.load(sys.stdin).get("status") != "ok")'
    then
        echo "App is healthy"
        exit 0
    fi

    if [ "$attempt" -lt 5 ]; then
        sleep 3
    fi
done

docker compose logs --tail=20 app
exit 1
