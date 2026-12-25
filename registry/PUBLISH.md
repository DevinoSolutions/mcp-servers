# Publishing to the official MCP Registry

**Nothing here has been published.** Every command below needs the ed25519 private key for the product's domain. Those keys are not in this repository and not on the machine that prepared it; a teammate holds them. Keys are never to be committed, pasted into a PR, or printed in CI logs.

The registry is `registry.modelcontextprotocol.io`. A manifest (`server.json`) is accepted only if (a) its `name` namespace is a domain you can prove you control (reverse-DNS: `com.getuptimely/...` is `getuptimely.com`), (b) `version` has never been published for that name (it refuses a repeat), (c) `title` and `description` are 100 characters or fewer, and (d) it validates against `https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json`. GitHub's curated list at github.com/mcp only lists entries that carry `repository`; every manifest below sets `repository` to this repository with the product's folder as `subfolder`.

## One product, step by step

```sh
# 1. Log in once per domain. Prefer the environment variable: a --private-key argument is visible in the process list.
export MCP_PRIVATE_KEY=<64 hex chars: the domain's ed25519 seed>

#    Domains whose proof is a file at https://<domain>/.well-known/mcp-registry-auth (column "Proof" = http):
mcp-publisher login http --domain <domain>
#    Domains whose proof is a TXT record on the apex of the domain (column "Proof" = dns):
mcp-publisher login dns  --domain <domain>

# 2. Publish the manifest named in the table (run from the folder that holds it if your mcp-publisher build does not take a path).
mcp-publisher publish <path-to-server.json>

# 3. Check it landed (search matches the NAME only):
curl -s "https://registry.modelcontextprotocol.io/v0/servers?search=<name>"
```

`--private-key <hex>` works in place of the environment variable. The proofs below already exist and were read on 2026-12-24 (`http`: the file answers 200 with `v=MCPv1; k=ed25519; p=...`; `dns`: the apex TXT record exists), so each key only has to match the public key already served. If a login says the key does not match, the key is not the one for that domain.

## What to publish, per product

"Live" is what the registry served on 2026-12-24. "Publish" is the next free patch version. A manifest that lives in a product repo is only ready to publish after its PR (named in the table) is merged; publish from the merged file, not from the PR branch.

| Product | Registry name | Domain | Proof | Live | Publish | Manifest |
|---|---|---|---|---|---|---|
| BioFlow | `com.getbioflow/bioflow` | getbioflow.com | http | 1.0.1 | 1.0.2 | `registry/manifests/bioflow/server.json` (this repo) |
| Caly | `com.trycaly/caly` | trycaly.com | dns | 1.0.1 | 1.0.2 | `registry/manifests/caly/server.json` (this repo) |
| Demofy | `io.demofy/demofy` | demofy.io | dns | 1.0.1 | 1.0.2 | `registry/manifests/demofy/server.json` (this repo) |
| DoDomain | `io.dodomain/mcp` | dodomain.io | http | 1.0.1 | 1.0.2 | `registry/manifests/dodomain/server.json` (this repo) |
| uNotes | `net.unotes/unotes` | unotes.net | http | 1.0.1 | 1.0.2 | `registry/manifests/unotes/server.json` (this repo) |
| upAPI | `io.upapi/upapi` | upapi.io | dns | 1.0.0 | 1.0.1 | `registry/manifests/upapi/server.json` (this repo) |
| Videofy | `now.videofy/videofy` | videofy.now | dns | 1.0.0 | 1.0.1 | `registry/manifests/videofy/server.json` (this repo) |
| SafeMeet | `now.safemeet/safemeet` | safemeet.now | **none yet** | not listed | 1.0.0 | `registry/manifests/safemeet/server.json` (this repo) |
| GetItDone | `com.nowgetitdone/getitdone` | nowgetitdone.com | dns | 1.0.2 | 1.1.1 | `server.json` in DevinoSolutions/GetItDone (PR #1737) |
| Postify | `com.usepostify/postify` | usepostify.com | http | 1.0.1 | 1.0.2 | `server.json` in DevinoSolutions/postify (PR #1661) |
| Sendly | `now.sendly/sendly` | sendly.now | http | 1.0.1 | 1.1.1 | `apps/web/src/server/mcp/server.json` in DevinoSolutions/sendly (PR #1243) |
| Shorty | `com.aishorty/shorty` | aishorty.com | http | 1.0.1 | 1.0.2 | `mcp-registry/server.json` in DevinoSolutions/shorty (PR #1725) |
| SnapVisor | `io.snapvisor/snapvisor` | snapvisor.io | http | 1.0.2 | 1.0.3 | `apps/landing/mcp-registry/server.json` in DevinoSolutions/snapvisor (PR #997) |
| SuperBooks | `io.superbooks/superbooks` | superbooks.io | http | 1.0.1 | 1.0.2 | `apps/landing/mcp-registry/server.json` in DevinoSolutions/superbooks (PR #1444) |
| Uptimely | `com.getuptimely/uptimely` | getuptimely.com | http | 1.0.1 | 1.0.3 | `apps/landing/mcp-registry/server.json` in DevinoSolutions/uptimely (PR #988 merged, PR #1028) |
| VoiceLabs | `now.voicelabs/voicelabs` | voicelabs.now | http | 1.0.1 | 1.1.2 | `server.json` in DevinoSolutions/voicelabs (PR #1771) |

### Not ready from a product repo (needs a decision first)

| Product | Registry name | Domain | Proof | Live | Why it is not a one-command publish |
|---|---|---|---|---|---|
| Marka | `com.joinmarka/marka` | joinmarka.com | dns | 0.2.1 | The repo's test pins `server.json` `version` to `packages/sdk/package.json`, so a new registry version means an SDK version bump. Its `repository` points at the private `DevinoSolutions/marka` repo; GitHub's list needs a public one. |
| Notifly | `io.notifly/notifly` | notifly.io | http | 1.0.1 | The repo's manifest description is 147 characters; the registry rejects over 100. The server card's title and description are tested equal to the manifest, so the fix touches `apps/landing/src/lib/agent-discovery.ts` and the fork-invariants config. |
| Pubfly | `io.pubfly/pubfly` | pubfly.io | dns | 0.1.1 | A test ties the manifest title, version and description to the server's own `initialize` answer (`MCP_SERVER_INFO`), so new copy or a new version is a code change in the server. |
| Statify | `now.statify/statify` | statify.now | http | 0.1.0 | Same coupling as Pubfly. |
| upAPI (npm) | `io.github.DevinoSolutions/upapi-mcp` | none (GitHub login) | github | 0.2.0 | Already has `repository`. Its version is the npm package version, published by the `publish-mcp-registry.yml` workflow in DevinoSolutions/upapi-mcp with GitHub OIDC; no domain key is involved. |

## Order

1. **Check the keys match first.** For each domain, `mcp-publisher login ...` before anything else; a mismatch costs nothing and finds a wrong key early.
2. **SafeMeet last, and only after its domain proof exists.** `safemeet.now` serves no `/.well-known/mcp-registry-auth` and has no `v=MCPv1` TXT record. Generate a new ed25519 key, publish either the TXT record on the apex of `safemeet.now` or the file at `https://safemeet.now/.well-known/mcp-registry-auth` (the repository has no route for it yet), then log in.
3. **Products whose manifest is in this repository** (BioFlow, Caly, Demofy, DoDomain, uNotes, upAPI, Videofy): publish after the PR that adds `registry/manifests/` is merged. No other change is needed first.
4. **Products whose manifest is in their own repo**: merge that repo's PR, then publish from the merged file. Uptimely's version in the file is 1.0.3 because 1.0.2 (PR #988) was merged but never published.
5. Every product has its own domain and so its own key: sixteen keys for the sixteen publishable entries, loaded one at a time.

## Keys the owner must obtain

One ed25519 private key per domain, from the teammate who generated the proofs (the matching public key is already published for every domain except safemeet.now): getbioflow.com, trycaly.com, demofy.io, dodomain.io, unotes.net, upapi.io, videofy.now, nowgetitdone.com, usepostify.com, sendly.now, aishorty.com, snapvisor.io, superbooks.io, getuptimely.com, voicelabs.now. Later, once the blocked entries are fixed: joinmarka.com, notifly.io, pubfly.io, statify.now. For safemeet.now a new key and a new proof.

## After publishing

`curl -s "https://registry.modelcontextprotocol.io/v0/servers?search=<name>"` should show the new version with `isLatest: true` and a `repository` object. Then re-run `python scripts/gen_registry_copy.py` after updating `registry/registry-copy.json` so `live` matches.
