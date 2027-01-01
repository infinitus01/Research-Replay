# Fixed-width mathematical encoding contract R1

Independent synthetic exact-integer study inspired by a public NumPy discussion, not a reproduction of the issue, native NumPy behavior, hardware benchmark, or a production serializer.

- Upstream: [NumPy](https://github.com/numpy/numpy), [issue #33915](https://github.com/numpy/numpy/issues/33915), [fixed source revision](https://github.com/numpy/numpy/commit/c54432c9fd99524b11c150b0cead4171cb2628a5), [source](https://github.com/numpy/numpy/blob/c54432c9fd99524b11c150b0cead4171cb2628a5/numpy/_core/numeric.py), [BSD license](https://github.com/numpy/numpy/blob/c54432c9fd99524b11c150b0cead4171cb2628a5/LICENSE.txt). No upstream source code copied or run.
- Freeze: widths 1..8, values -256..256, unsigned and signed two's complement, explicit zero width invalid by this contract, omitted width minimal nonempty representation. Frames use two unsigned fields, each 0..15, widths 1..8.
- Independent audit enumerates bitstrings up to width 10 for the full canonical domain, compares every row, and verifies closed-form counts. First audit attempt omitted signed positive +256 at width 10; recorded and corrected the reference without changing the candidate.

## Results

8,208 value cases, 1,020 valid explicit-width representations, 508 valid nonminimal widths. All 8,836 legal explicit-width two-field frames roundtrip correctly. Replacing the explicit widths with per-value minimal encodings makes total frame length wrong in 8,580 cases, despite each value alone decoding correctly. Of 510 width-tagged bitstrings, 255 change numeric interpretation when signedness changes.

Example: values 0 and 3, widths 4 and 4. Fixed representation 00000011 (8 bits), minimal representation 011 (3 bits). This is a contract mismatch, not an assertion that a specific application mishandles these bytes. The type, width, order and payload are distinct validation targets.

Synthetic PASS (fixed mathematical oracle), unpadded negative control FAIL, native software/RTL/hardware HOLD. No upstream execution, no GPU.

## Replay

Python 3 standard library only. From the extracted archive directory (Windows or Linux):

    python run.py
    python audit.py

The original CSV and JSON are included. Compare their SHA-256 against SHA256SUMS. No network needed.

Download [archive.zip](archive.zip) — SHA-256 `52723561226fa26ec98290fcf94fcf9ac1c3b5ce740a11e0b2adc00d435c91a4` (88,364 bytes). Extract before replay.
