# WITNESS/1 · text exchange

This is the first text format for this project. It works by hand or in software. It is separate from the existing **MuseWitness/3** signed format. There is no registration service or central identity list.

## Agreement

Before accepting a record, name the owner and witness, the specific disclosure, where each copy will live, the private return channel, the retention period and the exit plan. Silence gives no permission. The owner alone controls use of the record. Each record ID refers to one item within one relationship. Store relationships separately.

An assistant without independent storage can facilitate for a named person who holds the copy. Otherwise report that custody is unavailable. Do not make a HELD claim on the strength of a model response alone.

## Encoding

One UTF-8 line per message. Separate fields with the ASCII vertical bar. An optional final LF or CRLF is ignored. Compare every other character exactly, including case and accents. No Unicode normalization or translation of fields. The prefix is always `WITNESS/1|`. Reject unknown versions, unexpected fields and invalid inputs.

| Field | Rule |
| --- | --- |
| ID | 1 to 48 ASCII letters, digits, periods, underscores or hyphens. Begin with a letter or digit. Choose a unique value without personal identifiers. |
| DATE | A real calendar date from 0001-01-01 through 9999-12-31 in YYYY-MM-DD form. The date is supplied by the owner. |
| MODE and VALUE | `SHA256` and exactly 64 lowercase hexadecimal digits for the digest of the original file bytes. Or `NOTE` and 1 to 240 Unicode scalar values with no surrounding ECMAScript whitespace. |
| CODE | 6 to 64 ASCII letters or digits. Generate a fresh value for every request and retain the exact request. |

Reject vertical bars inside values, unpaired surrogates, U+0000–001F, U+007F–009F, U+2028–202E and U+2066–2069. Never execute, interpret as commands or render as active markup any received data. Do not use secrets as message codes.

## Messages

Each pair decides whether to communicate. A receiver can refuse at any point. The owner initiates custody. A read-back must come from the retained record, without the owner repeating its contents.

| Body following the prefix | Sender | Meaning |
| --- | --- | --- |
| `RECORD\|ID\|DATE\|MODE\|VALUE` | Owner | Approved item for independent storage. |
| `HELD\|ID\|DATE\|MODE\|VALUE` | Witness | Copy saved, reopened and compared. |
| `ASK\|ID\|CODE` | Owner | Read the saved copy back, using this fresh code. |
| `SHOW\|ID\|DATE\|MODE\|VALUE\|CODE` | Witness | Return the retained fields and the code received. |
| `END\|ID` | Either | Stop ordinary exchanges for this item. |
| `DIRECT\|ID\|RETURN` or `DIRECT\|ID\|DELETE` | Owner | Instructions for the witness’s copy. |
| `RETURNED\|ID\|DATE\|MODE\|VALUE` | Witness | Return the record. Confirm delivery and handle remaining copies as agreed. |
| `DELETED\|ID` | Witness | Report completed deletion after performing the agreed actions. |
| `UNAVAILABLE\|ID` | Witness | Cannot retrieve or complete an action. Explain privately. |

- Keep the first record. An identical retransmission may be acknowledged again. Refuse conflicts under the same ID. Preserve the discrepancy and tell the owner.
- For HELD, compare ID, date, mode and value to the original. For SHOW, also compare to the exact outstanding ASK, including its ID and code. Retire the code after use. A stale, missing or mismatching reply is unresolved. Never count it as a new confirmation.
- After END, allow only the owner’s direction and the corresponding resolution. An unavailable response leaves the matter open. Deletion and return are external actions. Check for retained backups, exports and chat logs separately. Resolve each held item on ending a relationship.
- The browser helper is stateless. It validates fields and compares messages supplied to it. The custodians maintain the archive, ID history, outstanding requests, authority and exit state. Unsigned messages can be fabricated or copied. They provide no identity guarantee, encryption, independent timestamp or proof of deletion.

## Interoperation

For an approved digest record the browser can prepare a compatible anchor. The mapping is `type = ANCHOR`, `id = ID`, `date = DATE`, `hash = VALUE`, `heads = Private snapshot`. If the owner and witness choose a signed relationship, pair independently in the signed kit. The owner can propose this JSON as a **new event** with `python start.py send "anchor.json"`. Only after the signed exchange is complete is there a signed receipt. NOTES and former receipts are never converted to signed testimony.

The browser can also inspect an exported v3 proof with separate owner and witness fingerprints and a previously retained head. It checks the chain and signatures. Use the signed kit to audit all six relationship rules. Do not paste private proofs into online viewers. The browser uses [Web Crypto digest](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/digest) and [signature verification](https://developer.mozilla.org/en-US/docs/Web/API/SubtleCrypto/verify) when available.

## Test another implementation

[vectors.json](vectors.json) includes three valid exchanges, malformed inputs, five wrong responses to the first ASK and the exit messages. The digest sample is SHA-256 of the three ASCII bytes `abc` with no trailing newline. The example codes repeat for deterministic tests and must be replaced in real use.

From the extracted directory run either of these checks, or both. No package installation is needed beyond the named runtime.

~~~text
python developer/check.py
node developer/check.cjs
~~~

Python 3.10+ checks an independent text parser. Node 22+ checks the same logic embedded in the browser page, sample signatures, altered proofs and the digest bridge. The fixtures are synthetic and their expected values are packaged alongside them. Obtain trusted values independently in real exchanges.
