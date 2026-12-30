# EWR Tower Professional — phase 1

**Fictional simulation only. Not operational aviation or certified training.**

## Source audit
The classic edition is static HTML/CSS/Canvas, served by GitHub Pages with a build hash and update manifest. It already has a state-machine-like flight lifecycle, hard-coded normalized map routes, image sprites, voice synthesis and regex command interpretation. It had three 2D views, static weather, a toggle-to-talk microphone, and a permissive callsign fallback. It does not model accurate airport terrain, real ATC procedures, actual taxiway routing, collision separation, live data or a large-world 3D engine.

The Professional edition lives under `professional/`. The classic entry point, JS, CSS, assets and version calculation are unchanged. The shared build emits the new edition to `dist/professional/` and gives it an independent build hash and update manifest. Only existing approved aircraft/map artwork is reused; the procedural scene is code.

## Controls
- Eight views: keyboard 1–8 or F1–F8 while the game has focus, or tap the view tabs. Browser/OS may reserve function keys.
- Right Ctrl hold/release PTT. Change the shortcut in Settings; saved on this device. Touch users hold/release the microphone button. Microphone access depends on browser, HTTPS and permissions. Only final speech is automatically dispatched; use typed text or clearance buttons as fallback. Browser recognition may use a remote speech service. Pilot readbacks use built-in speech synthesis; no paid service is configured. No real radio connection.
- Weather presets, time, visibility, winds, simulation pace, pause. Wet/snow conditions lengthen simulated rollout; wind is displayed only. Visual effects are illustrative, and radar is not obscured by visual weather.
- Full callsign required when typing/speaking. Existing runway assignment is required; no reassignments. Quick clearances work on the selected aircraft.
- Camera pan arrows and zoom affect perspective views; zoom also affects binoculars.
- Update checks deployed Professional version; confirming an update restarts the scenario.

## Architecture and next milestones
- `app.js`: existing flight lifecycle adapted for the isolated edition; input and state orchestration, normalized coordinates and clearance guards.
- `environment.js`: view IDs, weather profiles, runway occupancy helpers and a procedural 3D perspective projection (Canvas 2D output, shared position coordinates). The radar and aerial modes render separately. This is a prototype with simplified geometry, not a photorealistic or accurately georeferenced airport. Camera/scene contract can be migrated to WebGL without changing flight state.
- Voice currently uses browser SpeechRecognition plus deterministic pilot readbacks. Recommended next: separate pure command interpreter returning explicit intents, state validation for every action, pilot agent interface producing structured requests/readbacks, and provider adapters behind opt-in backend. Treat AI outputs as untrusted; the simulation alone should validate and execute clearances. Keep keys server side and make paid provider configuration opt-in.
- Future: verified and licensed geometry, real taxiway graph, per-aircraft routes, ground separation, accurate aircraft models, WebGL scene and realistic sound. Require approval before new asset publication or paid services.
- Browser tests must include real microphone access, iPad Safari, physical keyboard and long sessions. The initial automated tests mock speech, Canvas and DOM; they do not replace actual device testing.

## Local
```sh
python3 scripts/build.py
node scripts/test.cjs
python3 -m http.server 8766 --directory dist
```
Open http://localhost:8766/professional/ (classic at /). No package installation required.
