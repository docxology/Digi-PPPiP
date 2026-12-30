# Local drawing demo

The React client in `web-app/client/` uses Vite. The Node.js server in `web-app/server/` relays drawing, undo, clear, cursor, and presence events through Socket.IO. The demonstration uses a shared broadcast canvas. Use an isolated local test environment and synthetic marks.

Use Node.js 26.14.0 LTS with its bundled npm, as recorded in the repository root's `.node-version`. Start the relay from a terminal at the repository root.

```sh
cd web-app/server
npm ci
node index.js
```

Start the Vite client from a second terminal at the repository root.

```sh
cd web-app/client
npm ci
npm run dev -- --host localhost --port 5173 --strictPort
```

Open [http://localhost:5173](http://localhost:5173) in two browser tabs. Both tabs should show **Dyad Coupled** when the relay connects them. Draw a synthetic stroke in one tab and check that it appears in the other.

The relay accepts `http://localhost:5173` by default. Keep this exact URL for the local demo. Vite exits if port `5173` is unavailable. The client connects to the page's hostname on port `3001` by default. Set `VITE_SERVER_URL` when the relay uses a different address.

PNG exports and session recordings include the currently selected canvas background.
Changing the background also updates previously drawn strokes’ backdrop.

After both dependency installs, run `npm test` in `web-app/server/` to check that two local Socket.IO clients can relay a synthetic stroke.

From the client directory, `npm run lint` checks the client source and `npm run build` creates a local production bundle. Git ignores the generated build directory. The dashboard illustrates simulated free energy, synchrony, and entropy. The tracked screenshots illustrate the interface and serve as inputs to manuscript figure generation.
