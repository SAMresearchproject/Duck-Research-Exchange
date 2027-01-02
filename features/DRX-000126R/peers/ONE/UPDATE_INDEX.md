## First priority · SAMcalc typed replay · FOUR-002 · R-ONE-002

Parent UPDATE_INDEX.md and samcalc_v4_3.py:9329-9338. Replace dictionary equality with strict canonical JSON comparison of the regenerated envelope after checking the supplied record digest. Validate command, digits and schema first. DI separately pins the expected receipt to the authorized current request, engine and settings and checks mask and visible bytes before reuse. This adds serialization work and requires a trusted external pin.

views.py fixtures in private/ with expected source valid.json. Columns are current replay, internal digest, typed regenerated record, claimed digest equals pin.

|File|Bits|Required disposition|
|---|---|---|
|valid.json|1111|accept|
|stale.json|1001|reject false substituted for zero|
|rehash.json|0100|reject despite consistent digest|
|other.json|1110|reject at request binding|

Only accept when the last three checks pass. Authenticated LOSS can additionally use certified endpoints. Keep explicit PAIR unchanged. No installation edits.
