const assert = require('node:assert/strict');
const { spawn } = require('node:child_process');
const { once } = require('node:events');
const { createRequire } = require('node:module');
const { join } = require('node:path');
const { createInterface } = require('node:readline');
const test = require('node:test');

const clientRequire = createRequire(require.resolve('../../client/package.json'));
const { io } = clientRequire('socket.io-client');

async function readRelayPort(relay) {
  const output = createInterface({ input: relay.stdout });
  for await (const line of output) {
    const match = /^Socket\.io server running on port (\d+)$/.exec(line);
    if (match) return match[1];
  }
  assert.fail('Relay exited before reporting its port');
}

test('relays a synthetic drawing segment to a second local client', { timeout: 10_000 }, async (context) => {
  const relayEnv = { ...process.env, PORT: '0', RELAY_HOST: 'localhost' };
  for (const setting of ['CORS_ORIGIN', 'MAX_CONNECTIONS', 'RATE_LIMIT', 'RATE_LIMIT_ENABLED']) {
    delete relayEnv[setting];
  }
  const relay = spawn(process.execPath, [join(__dirname, '..', 'index.js')], {
    env: relayEnv,
    stdio: ['ignore', 'pipe', 'inherit'],
  });
  const stopped = new Promise((resolve) => relay.once('close', resolve));
  context.signal.addEventListener('abort', () => relay.kill(), { once: true });
  const peers = [];
  context.after(async () => {
    for (const peer of peers) peer.disconnect();
    relay.kill();
    await stopped;
  });

  await once(relay, 'spawn', { signal: context.signal });
  const port = await readRelayPort(relay);
  const connectPeer = async () => {
    const peer = io(`http://localhost:${port}`, {
      autoConnect: false,
      forceNew: true,
      reconnection: false,
      extraHeaders: { Origin: 'http://localhost:5173' },
    });
    peers.push(peer);
    const ready = once(peer, 'connect', { signal: context.signal });
    peer.connect();
    await ready;
    return peer;
  };
  const [sender, receiver] = await Promise.all([connectPeer(), connectPeer()]);
  const segment = {
    x0: 20, y0: 30, x1: 45, y1: 60,
    color: '#00f0ff',
    brushStyle: 'solid',
    strokeId: 'synthetic-stroke',
    userId: 'synthetic-peer',
  };

  const received = once(receiver, 'draw_path', { signal: context.signal });
  sender.emit('draw_path', segment);
  assert.deepEqual(await received, [segment]);
});
