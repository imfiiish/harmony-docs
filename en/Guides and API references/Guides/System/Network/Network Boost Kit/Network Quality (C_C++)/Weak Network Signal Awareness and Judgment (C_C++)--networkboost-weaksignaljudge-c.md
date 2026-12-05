---
title: "Weak Network Signal Awareness and Judgment (C/C++)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-weaksignaljudge-c
fileName: networkboost-weaksignaljudge-c
lang: en
section: "Guides and API references > Guides > System > Network > Network Boost Kit > Network Quality (C/C++)"
updated: "2026-12-02 11:53:15"
---
# Weak Network Signal Awareness and Judgment (C/C++)

Based on [network quality assessment (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-qoscallback-c) and [network scenario identification (C/C++)](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-scenecallback-c), weak network signal awareness and judgment can be achieved through the following methods:

**Judgment based on real-time data**:

The device can determine whether the network signal is weak based on the network scenario identification information such as **NetworkBoost_Scene(NB_SCENE_WEAK_SIGNAL/NB_SCENE_CONGESTION)**.

**Judgment based on prediction**:

The device can determine whether it is about to enter an area where the network signal is weak based on prediction data such as **NetworkBoost_WeakSignalPrediction** returned during network scenario identification.

**Custom judgment**:

Your app can define a custom threshold for determining whether the network signal is weak based on network quality assessment information such as **NetworkBoost_NetworkQos(linkUpBandwidth/linkDownBandwidth/rttMs/linkUpBufferDelayMs/linkUpBufferCongestionPercent)**.

Your app can choose one or more methods based on service characteristics.
