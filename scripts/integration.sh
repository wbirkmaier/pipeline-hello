#!/usr/bin/env bash
set -euo pipefail
image=${1:?Pass the name of the image to test}
id=$(docker run -d -p 127.0.0.1::8080 "$image")
trap 'docker logs "$id"; docker rm -f "$id" >/dev/null' EXIT
address=$(docker port "$id" 8080/tcp)
base="http://$address"
for attempt in {1..30}; do
  if curl -fsS "$base/livez" >/dev/null 2>&1; then break; fi
  sleep 1
done
python3 tests/http_check.py "$base"
docker exec "$id" touch /tmp/hello-paused
python3 tests/http_check.py "$base" paused
