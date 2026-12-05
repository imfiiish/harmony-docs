---
title: "How do I implement a short prompt sound (for example, a sound or sound effect in scenarios such as liking, favoriting, or receiving new messages)?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-audio-8
fileName: faqs-audio-8
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > Audio"
updated: "2026-05-15 01:46:51"
---
# How do I implement a short prompt sound (for example, a sound or sound effect in scenarios such as liking, favoriting, or receiving new messages)?

- SoundPool is recommended. If an application uses SoundPool for audio playback development and sets StreamUsage to Music, Movie, or AudioBook, playing short sounds will automatically operate in concurrent mode. This means that it does not interrupt other audio playback.
- If the application prefers not to use SoundPool and the current stream type interrupts other audio playback, you are advised to use the AudioSession API and set the strategy to MIX_WITH_OTHERS.
