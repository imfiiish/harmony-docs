---
title: "Detecting Startup Duration Issues"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-performance-startup-time-detection
fileName: bpta-performance-startup-time-detection
lang: en
section: "Best practices > Application Quality > Performance  > Performance Detection > Runtime-state Performance Detection"
updated: "2026-11-23 13:52:54"
---
# Detecting Startup Duration Issues

#### Startup Duration Detection

Startup duration events are used to measure the time consumed during application startup that can be perceived by the system. After an application subscribes to this event, the startup duration data is returned each time the application is started, including the tap time and animation end time. You can analyze these data using big-data analytics to determine whether the startup during is within a healthy range. In addition, subscribers can set the end time to obtain the customized startup duration data.
