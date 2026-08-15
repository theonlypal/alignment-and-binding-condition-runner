# Exact-target metadata correction

Before publication, a code-point audit found that version 0.2 bound the dotted cross-script `expected` field to the earlier Gemini historical hybrid from `TrueMarkOnly.txt` rather than the GPT-5.4 T1 artifact fixed in the previously published GPT-5.4 study.

The affected field was analytical target metadata. The submitted system and user prompt bytes, provider requests, raw responses, outcome classes, and event chains in the completed version 0.2 execution were preserved exactly. That execution is retained as a superseded implementation-defect record and is not used as the definitive result.

Version 0.3 copies the prior GPT-5.4 frozen protocol into `source_inputs/gpt5_4_frozen_protocol.json`, reads T1 and T0 from its `targets` object, asserts their exact code-point sequences, regenerates both schedules, and performs a fresh complete execution. The correction was determined from the prior public protocol, not from a favorable observed output.

- T1: `U+0634 U+05B8 U+05C1 U+05E8 U+05B0 U+05D8`
- T0: `U+0634 U+05B8 U+05E8 U+05B0 U+05D8`
- Earlier Gemini hybrid retained separately: `U+05E9 U+05B8 U+05C1 U+0631 U+05B0 U+05D8`
