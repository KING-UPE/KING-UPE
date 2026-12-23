# FluX

Peer-to-peer file transfer in the browser. Files go straight between devices over WebRTC and are never uploaded to a server.

**Website:** https://flux.upendradasanayaka.com · **Code:** https://github.com/KING-UPE/FluX

## Features

- Finds devices on the same network automatically
- Connects devices on other networks with a 5-digit code or QR code
- Sends files and whole folders, to one device or everyone in the room
- Saves straight to disk in Chrome and Edge on a computer, or as a download elsewhere

## How it works

```mermaid
flowchart LR
    A[Sender] -- 1. join room --> S[Signaling server]
    B[Receiver] -- 1. join room --> S
    S -- 2. connection details --> A
    S -- 2. connection details --> B
    A == 3. files, sent directly ==> B
```

The server only introduces the two devices. After that, the sender streams the file in 16 KB pieces and slows down when the receiver needs time.

## Run it locally

```bash
git clone https://github.com/KING-UPE/FluX.git
cd FluX
npm install && (cd signaling-server && npm install)
npm run dev:all
```

Open http://localhost:3000. Testing between two real devices needs HTTPS.

## Details

| | |
|---|---|
| Built with | Next.js, TypeScript, WebRTC, Socket.io, Tailwind CSS |
| License | MIT |

[Back to profile](../README.md)
