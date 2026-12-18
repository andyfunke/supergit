# Compatibility with v0.2

Version 0.3 is self-contained. The earlier bundle included material from [Triple Hecate by andyfunke](https://github.com/andyfunke/triple-hecate/tree/1927ea702c984d2e6fcb717adc0efbd0645ad49d) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This version removes that bundle and its combined invocation rules. It retains compatible identity and canonicalization conventions for existing evidence.

Use `skills/trismegistus/scripts/trismegistus_hash.py` for new work. The revision output uses the serialization label `trismegistus-json-v1`. Existing keys and digests need no migration. Keep original receipt bytes and metadata intact.

Version 0.4 implements the software construction method described in *Bidirectional recursion*, edition 01 (15 December 2026). Its two examples adapt the delivery and selective update cases. The earlier blind reconstruction workflow is superseded. The examples test a finite model and in-memory observations only.

Version 0.5.0 restores the six stable gate addresses from Bidirectional Recursion 02. OPEN now means untouched only. When migrating, inspect the old evidence before assigning MISSING_EVIDENCE. Preserve the original verdict and version.

Version 0.6.0 delegates identity and revision computation to the separate [Supergit v1 package](https://github.com/andyfunke/supergit). Install the optional Python dependency from requirements.txt to use the legacy command. The original CLI, addresses and serialization label remain available.
