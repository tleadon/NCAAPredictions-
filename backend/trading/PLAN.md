# Robinhood Crypto Trading Agent — Implementation Plan

> Status: **design / not yet implemented**. This document is the plan to review
> before any trading code is written. Target: **Robinhood's official Crypto
> Trading API** (crypto only — no stocks or options).

## 1. Why the official Crypto API

Robinhood does **not** offer an official API for stocks or options. The only
sanctioned programmatic interface is the **Crypto Trading API**, which is what
this agent targets. This avoids the Terms-of-Service and account-suspension risk
that comes with reverse-engineered libraries like `robin_stocks`.

- Docs: https://docs.robinhood.com/crypto/trading/
- Base URL: `https://trading.robinhood.com`

## 2. Authentication model

The Crypto API uses **Ed25519 request signing** (not OAuth passwords/MFA):

1. In Robinhood web (classic) → crypto account settings, enroll in the API
   program and create an **API key** (format `rh-api-<uuid>`).
2. Generate an **Ed25519 keypair** locally (`PyNaCl` / `nacl.signing`).
   Register the **public key** with Robinhood; keep the **private key** secret.
3. Every authenticated request sends three headers:
   - `x-api-key`: the API key
   - `x-timestamp`: current UNIX epoch seconds
   - `x-signature`: base64 Ed25519 signature of the message
     `api_key + timestamp + path + method + body`
4. Requests must be sent within ~30s of the signed timestamp (clock skew).

**Secrets handling:** API key + private key live in environment variables (a
`.env` file, git-ignored). Never committed.

## 3. Relevant endpoints

| Purpose            | Method | Path |
|--------------------|--------|------|
| Account info       | GET    | `/api/v1/crypto/trading/accounts/` |
| Trading pairs      | GET    | `/api/v1/crypto/trading/trading_pairs/` |
| Best bid/ask       | GET    | `/api/v1/crypto/marketdata/best_bid_ask/?symbol=BTC-USD` |
| Estimated price    | GET    | `/api/v1/crypto/marketdata/estimated_price/?symbol=BTC-USD&side=bid&quantity=0.1` |
| Holdings           | GET    | `/api/v1/crypto/trading/holdings/` |
| List orders        | GET    | `/api/v1/crypto/trading/orders/` |
| Place order        | POST   | `/api/v1/crypto/trading/orders/` |
| Get order          | GET    | `/api/v1/crypto/trading/orders/{id}/` |
| Cancel order       | POST   | `/api/v1/crypto/trading/orders/{id}/cancel/` |

Order types supported: market, limit, stop-loss, stop-limit.

## 4. Module layout (fits the existing Flask backend)

```
backend/
  app.py                  # existing Flask app — register trading blueprint here
  trading/
    PLAN.md               # this document
    __init__.py
    config.py             # loads env vars (API key, private key, dry-run flag)
    client.py             # RobinhoodCryptoClient: signing + HTTP wrapper
    market_data.py        # quotes, best bid/ask, estimated price
    strategy.py           # signal engine (buy/sell/hold) — starts trivial
    risk.py               # position sizing, loss limits, kill switch
    executor.py           # turns signals into (dry-run or live) orders
    agent.py              # orchestration loop tying it all together
    routes.py             # Flask blueprint: status, holdings, start/stop
  requirements.txt        # add: pynacl, requests, python-dotenv
```

## 5. Build phases

**Phase 1 — Connectivity (read-only)**
- `client.py`: Ed25519 signing + signed GET/POST helpers.
- Verify against `accounts/` and `best_bid_ask/`. No orders yet.

**Phase 2 — Market data + strategy skeleton**
- `market_data.py` polling layer.
- `strategy.py` with one simple, well-understood rule (e.g. SMA crossover).
  Emits an intent: `{symbol, side, confidence}` — does **not** place orders.

**Phase 3 — Risk + dry-run executor**
- `risk.py`: max position size, max % per trade, daily loss limit, global
  kill switch.
- `executor.py` in **dry-run mode by default**: logs the order it *would* place.
  A live order is only sent when `RH_LIVE_TRADING=true` is explicitly set.

**Phase 4 — Agent loop + API**
- `agent.py`: scheduled loop (crypto trades 24/7, so a simple interval timer).
- `routes.py`: endpoints for status, current holdings, and start/stop, surfaced
  through the existing React frontend as a dashboard.

**Phase 5 — Live trading (opt-in)**
- Start with tiny notional amounts. Monitor logs/alerts. Keep the kill switch
  reachable.

## 6. Safety principles

- **Dry-run is the default.** Live trading requires an explicit env flag.
- **Hard risk limits** enforced in `risk.py` before any order leaves the box.
- **Idempotency / reconciliation:** track intended vs. actual positions; never
  double-submit on a retry.
- **Secrets never in git.** Only env vars; `.env` is git-ignored.
- **Crypto is volatile and trades 24/7** — losses can happen fast and unattended.
  Test for an extended period in dry-run before risking real funds.

## 7. New dependencies

```
pynacl          # Ed25519 signing
requests        # HTTP
python-dotenv   # load .env
```

## 8. Open questions before implementation

1. Which trading pair(s) to start with (e.g. `BTC-USD`)?
2. Strategy for v1 — confirm SMA crossover is fine as a placeholder, or specify.
3. Loop interval and risk limits (max position, daily loss cap)?
4. Do you want the React dashboard in scope for the first cut, or backend-only?
