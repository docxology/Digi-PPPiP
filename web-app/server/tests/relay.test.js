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

async function startRelay(context, overrides = {}) {
  const relayEnv = { ...process.env, PORT: '0', RELAY_HOST: 'localhost', ...overrides };
  for (const setting of ['CORS_ORIGIN', 'MAX_CONNECTIONS', 'RATE_LIMIT', 'RATE_LIMIT_ENABLED']) {
    if (!(setting in overrides)) delete relayEnv[setting];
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
  const makePeer = () => {
    const peer = io(`http://localhost:${port}`, {
      autoConnect: false,
      forceNew: true,
      reconnection: false,
      extraHeaders: { Origin: 'http://localhost:5173' },
    });
    peers.push(peer);
    return peer;
  };
  const connectPeer = async () => {
    const peer = makePeer();
    const ready = once(peer, 'connect', { signal: context.signal });
    peer.connect();
    await ready;
    return peer;
  };
  return { makePeer, connectPeer };
}

test('relays a synthetic drawing segment to a second local client', { timeout: 10_000 }, async (context) => {
  const { connectPeer } = await startRelay(context);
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

test('cursor_move stamps the sender socket id and forwards only cursor fields', { timeout: 10_000 }, async (context) => {
  const { connectPeer } = await startRelay(context);
  const [sender, receiver] = await Promise.all([connectPeer(), connectPeer()]);

  const received = once(receiver, 'cursor_move', { signal: context.signal });
  sender.emit('cursor_move', {
    id: 'victim-socket',
    x: 12,
    y: 34,
    nickname: 'Attacker',
    extra: 'must-not-be-forwarded',
  });

  assert.deepEqual(await received, [{ x: 12, y: 34, nickname: 'Attacker', id: sender.id }]);
});

test('clear_canvas broadcasts to the partner without echoing to the sender', { timeout: 10_000 }, async (context) => {
  const { connectPeer } = await startRelay(context);
  const [sender, receiver] = await Promise.all([connectPeer(), connectPeer()]);

  const received = once(receiver, 'clear_canvas', { signal: context.signal });
  let echoed = false;
  sender.on('clear_canvas', () => {
    echoed = true;
  });
  sender.emit('clear_canvas', {});

  assert.deepEqual(await received, [{}]);
  await new Promise((resolve) => setTimeout(resolve, 100));
  assert.equal(echoed, false);
});

test('a rejected connection frees its MAX_CONNECTIONS slot for later clients', { timeout: 10_000 }, async (context) => {
  const { makePeer, connectPeer } = await startRelay(context, { MAX_CONNECTIONS: '1' });
  const first = await connectPeer();

  const rejected = makePeer();
  const serverFull = once(rejected, 'server_full', { signal: context.signal });
  const rejectedDisconnected = once(rejected, 'disconnect', { signal: context.signal });
  rejected.connect();
  assert.equal((await serverFull)[0].message, 'server connection limit reached');
  await rejectedDisconnected;

  first.disconnect();
  await new Promise((resolve) => setTimeout(resolve, 100));

  // A later client must be able to take the slot freed by the first client;
  // retry briefly in case the relay is still processing the disconnect.
  let accepted = false;
  for (let attempt = 0; attempt < 10 && !accepted; attempt += 1) {
    const later = makePeer();
    const outcome = await new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(new Error('relay did not respond')), 2_000);
      const settle = (value) => {
        clearTimeout(timer);
        later.off('server_full', onFull);
        later.off('partner_status', onStatus);
        resolve(value);
      };
      const onFull = () => settle('full');
      const onStatus = () => settle('accepted');
      later.once('server_full', onFull);
      later.once('partner_status', onStatus);
      later.connect();
    });
    if (outcome === 'accepted') {
      accepted = true;
    } else {
      later.disconnect();
      await new Promise((resolve) => setTimeout(resolve, 50));
    }
  }

  assert.equal(accepted, true);
});
