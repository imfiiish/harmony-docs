---
title: "Overview of Concurrency in Resident Tasks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/resident-task-overview
fileName: resident-task-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Multithreaded Development > Concurrency in Resident Tasks"
updated: "2026-12-02 11:51:21"
---
# Overview of Concurrency in Resident Tasks

In application service development, time-consuming tasks (those lasting over 3 minutes) with low concurrency are best handled in background threads using Worker. This approach prevents such tasks from blocking the UI main thread, which could otherwise lead to performance issues such as frame loss and freezing, ultimately degrading user experience.

Persistent tasks are those that last significantly longer than transient tasks and may share the same lifecycle as the UI main thread. Unlike continuous tasks, persistent tasks are more tightly bound to their threads and typically have longer single-run durations (for example, over 3 minutes).

The following describes typical service scenarios for resident tasks.

| Service Scenario | Description |
| --- | --- |
| Game platform scenario | A child thread is launched to serve as the main logic thread for gaming services, whereas the UI thread is only responsible for rendering. |
| Long-duration task scenario | Tasks that require extended periods of time in the background, such as model predictions or hardware testing. |
