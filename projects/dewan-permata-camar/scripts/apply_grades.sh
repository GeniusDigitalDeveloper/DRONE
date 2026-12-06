#!/bin/bash
# Apply per-shot neutral grades from grades.json to index.html via HyperFrames media-treatment.
set -e
cd "$(dirname "$0")/.."
for id in $(python3 -c "import json;print(' '.join(k for k in json.load(open('grades.json')) if not k.startswith('_')))"); do
  payload=$(python3 -c "import json,sys;print(json.dumps(json.load(open('grades.json'))['$id']))")
  npx --yes hyperframes@0.10.15 media-treatment --project . --file index.html --selector "#$id" --grading "$payload" --apply --json >/dev/null
  echo "graded #$id"
done
