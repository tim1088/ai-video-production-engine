# Architecture

The system is intended to be provider-agnostic. Core orchestration should not depend on one image, video, speech, or editing vendor.

## Proposed layers

1. **Project specification:** A machine-readable brief containing format, duration, story, visual style, characters, scenes, and output settings.
2. **Planning:** Script, scene breakdown, shot list, timing, and continuity constraints.
3. **Provider adapters:** Interfaces for image generation, video generation, speech synthesis, music, and sound effects.
4. **Asset management:** Stable identifiers, metadata, versions, and references for generated media.
5. **Assembly:** Timeline construction, transitions, subtitles, audio mixing, and rendering.
6. **Validation:** Schema checks, missing-asset detection, duration checks, and export verification.

## Design principles

- Keep provider integrations replaceable.
- Store project state in explicit, inspectable files.
- Make generation steps reproducible where providers allow it.
- Track provenance and licensing for all assets.
- Never expose API credentials in source control.
