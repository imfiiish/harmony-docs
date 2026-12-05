---
title: "Text Selection Service Glossary"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/selection-services-glossary
fileName: selection-services-glossary
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Basic Services Kit > Word Selection Service"
updated: "2026-12-02 11:53:13"
---
# Text Selection Service Glossary

#### S

#### Selected Application

The source app where text is selected by the user. The selection service extracts the selected text from it through the system copy mechanism, requiring no additional adaptation by the app. Apps that do not support system-level copying (such as controlled WebViews or sandboxed apps) cannot work with this feature.

#### Selection Application

An app that implements the Selection ExtensionAbility. After being launched by the selection service, this type of app can listen for the selection completion event to obtain the text selected by the user, and then execute subsequent business logic such as translation, summarization, and expansion.

#### Selection ExtensionAbility

A type of ExtensionAbility component. It allows an app to obtain the selected text after the user makes a selection and manages the lifecycle of the selection panel, thereby facilitating the implementation of business logic such as translation, summarization, and expansion.
