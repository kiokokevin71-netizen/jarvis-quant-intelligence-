# Jarvis Quant Intelligence Platform

This directory starts the self-hosted execution product. It is separate from the Agensi skill package.

## Customer deployment model
- Each customer runs their own Windows bridge beside their own MetaTrader terminal.
- The customer logs into their broker inside MT4/MT5. The bridge never asks for or stores broker passwords.
- On first start, the bridge generates a cryptographically random, installation-specific bearer token. It is not shared between customers.
- The bridge binds to loopback by default. Remote agent access requires a separately configured secure tunnel or relay; never expose the raw bridge port to the public internet.
- The execution engine starts disarmed and in DEMO mode. A customer must explicitly configure limits and arm it.

## Components
- `bridge/`: FastAPI bridge, token auth, MT5 adapter, signal validation and execution guardrails.
- `mt4/`: MT4 Expert Advisor adapter (polls the local bridge for queued commands).
- `docs/SECURITY_AND_DEPLOYMENT.md`: threat model and deployment requirements.

## Current implementation status
This is an engineering foundation, not a production-certified trading system. MT5 adapter and authenticated local API are implemented first. MT4 adapter is an integration scaffold and must be compiled/tested against the customer's terminal. Live execution must remain disabled until demo acceptance tests pass.

## Start on Windows
1. Install 64-bit Python compatible with the installed MetaTrader 5 terminal.
2. Install dependencies: `py -m pip install -r platform/bridge/requirements.txt`.
3. Start MT5 terminal and log into a DEMO account.
4. Run `py platform/bridge/app.py`.
5. Copy the one-time token printed to the local console into the agent connection settings. Do not paste it into public chats or commit it.
6. Call `GET http://127.0.0.1:8765/health` (no token) and authenticated `GET /api/v1/status`.

The bridge is local-only by default. A cloud agent cannot reach 127.0.0.1 on the customer's PC. Do not claim Agensi can call this bridge until a supported secure remote-connectivity mechanism is implemented and tested.
