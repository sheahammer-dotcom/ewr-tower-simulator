# EWR Tower Simulator — Web edition

A fictional browser-based ATC game. Not intended for operational aviation or certified training. Retains the V3 simulator's illustrative airport routes and 2D sprite-based cameras.

## Run locally
```sh
python3 scripts/build.py
python3 -m http.server 8766 --directory dist
```
Open http://localhost:8766/. No package installation is needed.

## Online deployment
Use a dedicated repository, with `main` as its default branch. After public visibility and permission to publish the artwork are confirmed, enable Settings → Pages → Build and deployment → Source → GitHub Actions. The included workflow builds the static game and deploys on each main-branch push or manual workflow dispatch. No secrets or tokens belong in the game.

The in-game Check for update button looks at the deployed version manifest and reloads a newer build after confirmation. Updates restart the traffic scenario. Changes may take a few minutes to build and propagate. This button does not create commits or deploy changes.

## iPad
Open the deployed HTTPS address in Safari, landscape recommended. Tap a plane, traffic row, view tab, or clearance. Tap Push to Talk and allow microphone access if the browser/device offers speech recognition. Tap Finish Transmission if recognition does not end automatically. Type or tap a clearance if recognition is unavailable. Test audio to check pilot speech and AirPods output. Browser speech processing, network access, and permissions vary by device. On iPad, use Share → Add to Home Screen for convenient access.

## Assets
The existing V3 ZIP contains the satellite image and aircraft sprites. Before publishing publicly, confirm the necessary rights for these assets. Do not add secrets or personal information to the public repository.
