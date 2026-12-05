---
title: "How do I quickly convert RouterMap registration to wrapBuilder registration in Navigation router?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-405
fileName: faqs-arkui-405
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:09"
---
# How do I quickly convert RouterMap registration to wrapBuilder registration in Navigation router?

You can use a custom route table. The basic implementation is similar to **Router** based routing.

Create a custom routing management module, which is depended on by all modules providing routing pages. When constructing the **Navigation** component, inject **NavPathStack** into the routing management module, which then encapsulates **NavPathStack** and provides routing capabilities. Instead of providing components directly, each routing page offers a build function encapsulated with @Builder, which is then further encapsulated with **WrappedBuilder** for global encapsulation. Then, each routing page registers its module name, route name, and the **WrappedBuilder**-encapsulated build function with the routing management module.

The routing management module completes dynamic imports and routing navigation as needed.

Refer to solution 1 in [Dynamic Routing](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-router-to-navigation#dynamic-routing): Custom Routing Table

For details about automatically generating dynamic route using **Navigation**, see [Automatically Generating a Dynamic Route](https://gitcode.com/HarmonyOS-Cases/cases/blob/master/CommonAppDevelopment/common/routermodule/README_AUTO_GENERATE.md).
