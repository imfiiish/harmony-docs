---
title: "What are the differences between JSBridge communication and port communication in WebView?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-11
fileName: faqs-arkweb-11
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:46:50"
---
# What are the differences between JSBridge communication and port communication in WebView?

**Question**

1. Messages can be sent and received through a WebMessagePort object.
2. Messages can also be sent and received through runJavaScript and registerJavaScriptProxy of JSBridge.

What are the differences between them? What are the specifications for data transfer? What are the scenarios for selecting a solution?

**Answer**

JSBridge is a communication mechanism between JavaScript and web clients. With JSBridge, you can call functions provided by the client in WebView or call JavaScript functions from the client. For complex communication scenarios, you can use the port communication to implement more flexible cross-platform communication.

- runJavaScript and registerJavaScriptProxy of JSBridge:
  - Feature: invoking functions, which do not need to keep the channel.
  - Application scenario: function invoking.
- WebMessagePort:
  - Features: A channel is established to listen for data in real time, which consumes resources continuously.
  - Application scenario: bidirectional communication, real-time data update, chatting application, and large file (such as pictures) transmission.

**Reference**

[Invoking Frontend Page Functions on the Application](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-in-app-frontend-page-function-invoking)

[Invoking Application Functions on the Frontend Page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-in-page-app-function-invoking)

[Establishing a Data Channel Between the Application and the Frontend Page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-app-page-data-channel)
