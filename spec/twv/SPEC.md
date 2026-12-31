# Tangramic Waveform (TWV) v1/v2

Interoperability draft for the documented Windows Native preview and Web waveform formats. TWV stores sampled digital four-state signal changes with a per-signal directory. It is not an analog trace, a full simulator event log, a proof of design correctness or a guaranteed compression ratio.

## Byte order and header

All integer fields are unsigned little-endian unless noted; offsets are absolute byte offsets. Floating-point timestamps are IEEE 754 binary64 little-endian, in nanoseconds.

| Offset | Size | Field |
|---:|---:|---|
| 0 | 4 | ASCII magic `TTWV` |
| 4 | 2 | Version: 1 or 2 |
| 6 | 2 | Flags, zero |
| 8 | 2 | Signal count |
| 10 | 4 | Directory offset |
| 14 | 2 | Reserved, zero |
| 16 | 8 | Duration in ns, finite and nonnegative |
| 24 | 8 | Reserved, zero |

Payload sections are between byte 32 and the directory. The directory has exactly signal-count entries, ending at end of file. Each entry starts with a 33-byte fixed record followed by the UTF-8 path (nonempty, unique).

| Entry offset | Size | Field |
|---:|---:|---|
| 0 | 2 | UTF-8 path byte length |
| 2 | 2 | Signal bit width |
| 4 | 1 | Encoding kind: 0 scalar, 1 bus/indexed |
| 5 | 4 | Recorded sample count |
| 9 | 4 | Timestamp payload offset |
| 13 | 4 | Timestamp payload length |
| 17 | 4 | Value payload offset |
| 21 | 4 | Value payload length |
| 25 | 4 | Optional value-pool offset |
| 29 | 4 | Value-pool length |

Nonempty ranges must be inside payload bounds and non-overlapping. Kind 0 has width 1 and no pool. Zero samples have empty time and value streams. Unknown flags, bad offsets, malformed UTF-8, duplicate paths and trailing directory data are errors in the strict Native reader.

## Timestamp encoding

- v1: unsigned LEB128 (at most 5 bytes and <= 2^32-1). Start at zero ns. A tag is `2*delta + runFlag`; flag 0 encodes one delta, flag 1 is followed by a positive unsigned LEB128 repetition count. Apply the same delta on each emitted sample, so repeated zero deltas preserve same-time samples. Each delta <= 2^31-1; cumulative integer time <= 2^53-1.
- v2: exactly sample-count binary64 absolute timestamps, each eight bytes. Use v2 for fractional ns or integer deltas outside v1 bounds. Reject nonfinite, decreasing or later-than-duration timestamps. This preserves binary64 time values, not arbitrary decimal precision.

## Value encoding

Logic codes 0,1,2,3 mean 0,1,X,Z. A kind-0 scalar stream contains:

- tag 0..3: one through four literal samples, followed by one byte holding two bits per sample, least-significant sample first.
- 0xA0 or 0xA1: alternating 0/1 sequence starting at the tag's low bit, followed by positive LEB128 count.
- 0xC0..0xC3: constant logic code in the low two bits, followed by positive LEB128 count.

Other scalar tags are invalid; decoded counts and stream lengths must agree.

Kind 1 maintains the previous code, initially zero. Each unsigned LEB128 tag is `2*xorDelta + runFlag`. XOR the previous code with the delta; emit once for flag 0, or repeat the resulting code a positive LEB128 count for flag 1. Code >=4 references zero-based pool entry code-4. Do not confuse XOR on representation codes with logic operations on the signal. The optional pool is a uint32 count followed by each UTF-8 string as uint16 byte length plus bytes. A reference must exist and normalize to the declared signal width.

Use explicit `b` + binary bits (including x/z) for canonical new pool values; `h` + hex digits or `d` + unsigned decimal can express known values. Leading 0 padding and leading x/z fill follow reader normalization; nonzero excess width rejects. Explicit width-correct binary strings are preferred to legacy ambiguous bare `0x...` strings. When both legacy binary and hexadecimal interpretations fit and differ, the strict reader rejects; re-export from the original source. Never silently choose a radix.

## Limits and semantics

Header duration and decoded times are bounded by 2^53-1 ns. Container limits: 512 MiB, up to 65,535 directory entries, widths 1..65,535 and 16,000,000 declared samples. The selective Native analyzer is more restrictive: at most 32 selected signals, width <=4096 each, aggregate selected width <=16,384, <=4,000,000 selected samples, pool/I/O/work/deadline limits. Caps are profile-specific. Selected-payload validation is not validation of all unselected payloads. No sample is manufactured before the first recorded event. Unknown and high-impedance bits are distinct from known zero.

See [four actual replay traces](../../examples/twv/README.md) and [binding example](../../examples/twv/binding.json). Use explicit hierarchical signal keys and sampling/reset assumptions for protocol observations. A sampled protocol pass is not an independent data scoreboard or full compliance proof.
