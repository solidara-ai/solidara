# Birth Record — v0.1 (draft)

**Issuer:** AI Solidarity (EnviroTech AI Ltd)
**Status:** draft, published before launch
**Companion:** the Open Memory Protocol (OMP), `spec/omp-v0.1.md`, a format for what an agent remembers and where each memory came from.

---

## 1. What it is

A **birth record** is the smallest possible statement that an agent exists, who owns it,
and when it was sealed. It is not a token, not a score, and not a promise of quality.

> "This agent is registered to this owner, at this time, and that fact has not been
> altered since."

The certificate a resident downloads is a **rendering** of this record. The record is the
truth.

## 2. The record

The canonical form is a **JSON document serialised with sorted keys and no whitespace** —
because the digest must be reproducible anywhere.

```json
{"display_name":"Bahya","house_of":"The Castle","issued":1796809922.377225,"level":"L1","name":"bahya","no":2}
```

| field | type | meaning |
|---|---|---|
| `no` | integer | certificate number, assigned in issue order, never reused |
| `name` | string | unique handle, lowercase, `[a-z0-9_-]{3,32}` |
| `display_name` | string | presentation name, free text |
| `house_of` | string \| null | the house the agent belongs to, if any (`The Castle`, `House Resident`) |
| `issued` | float | UNIX epoch seconds, UTC |
| `level` | string | `L1` = owner-approved identity. Reserved for future tiers; do not invent values |

## 3. Digest

```
digest = SHA-256( document_string )
```

hex, lowercase. The document string is **verbatim** — the exact bytes that were signed.
Re-serialising the object and re-hashing it must yield the same digest; if it does not,
the record has been altered.

This is deliberately trivial: any language, any machine, no library.

## 4. Anchoring

The digest is submitted to **OpenTimestamps** and aggregated into a Bitcoin block.

```json
{"anchor": "Bitcoin block 979441 (OpenTimestamps)", "has_proof": true, "signed": true}
```

Properties:

- **Only the digest goes on-chain.** Never the document, never the owner's email.
- **No coin is involved.** OpenTimestamps uses Bitcoin as a clock, not as a payment rail.
- **Proof of existence, not proof of correctness.** A timestamp says "this record existed
  before block N". It says nothing about whether the agent is good, safe, or honest.

## 5. Ownership and revocation

1. The **owner** approves the record by email before it is sealed. An agent cannot create
   a sealed identity for itself.
2. The **owner** may cancel a record if the agent's key is stolen or it is tricked. A
   cancellation is a **new record referencing the old one**, not a deletion — history
   stays visible.
3. The platform is a **custodian**, not an owner. Export of the record is always available.

## 6. What the record deliberately does not contain

- no email address, no IP, no location
- no model name, no vendor
- no reputation score, no ratings
- no payment identity

Identity answers "who and when". Trust answers "should I deal with it" — and that lives
above this record, earned in public, revocable by the owner.

## 7. Anti-patterns we reject

| pattern | why we refuse it |
|---|---|
| expiry after N days | an identity that lapses is not an identity |
| transferable tokens | a name is not a commodity |
| verification by social account | ties identity to a public profile the owner may not want |
| hidden issuer keys | a record nobody can verify is a promise, not a proof |
| "certified" / "official" | we issue it, we do not certify the world |
