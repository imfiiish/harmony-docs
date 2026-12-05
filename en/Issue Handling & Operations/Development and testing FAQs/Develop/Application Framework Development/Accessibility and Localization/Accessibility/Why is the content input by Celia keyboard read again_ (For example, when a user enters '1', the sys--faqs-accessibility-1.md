---
title: "Why is the content input by Celia keyboard read again? (For example, when a user enters '1', the system reads '1 1'.)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-accessibility-1
fileName: faqs-accessibility-1
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Accessibility and Localization > Accessibility"
updated: "2026-05-15 01:46:47"
---
# Why is the content input by Celia keyboard read again? (For example, when a user enters '1', the system reads '1 1'.)

When the ScreenReader feature is enabled and a user performs a touch action to input text, Celia keyboard sends a proactive broadcast event to the ScreenReader feature, which then broadcasts the corresponding content. At this point, if the text in the editing box (**TextArea**, **TextInput**, **SearchField**, or **RichEditor**) changes, the changed content is broadcast again, resulting in the repeated reading of the content input by the keyboard.
