---
title: "How do I implement continuous casting?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-avsession-6
fileName: faqs-avsession-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > AVSession"
updated: "2026-05-15 01:46:49"
---
# How do I implement continuous casting?

When transitioning between different episodes of a TV series, including trailers and bonus content, an application should ensure a seamless experience by obtaining the playback URL for the next episode to continue casting without interruption. The application must prepare for the next episode in advance, either when it receives a callback indicating the end of the current content or detects that the playback progress is 5 seconds from the end, to maintain continuous casting.
