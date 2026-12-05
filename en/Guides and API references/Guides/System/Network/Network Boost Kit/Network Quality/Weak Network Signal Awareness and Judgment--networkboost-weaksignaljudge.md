---
title: "Weak Network Signal Awareness and Judgment"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-weaksignaljudge
fileName: networkboost-weaksignaljudge
lang: en
section: "Guides and API references > Guides > System > Network > Network Boost Kit > Network Quality"
updated: "2026-12-02 11:53:15"
---
# Weak Network Signal Awareness and Judgment

Based on [network quality assessment](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-qoscallback) and [network scenario identification](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/networkboost-scenecallback), weak network signal awareness and judgment can be achieved through the following methods:

**Judgment based on real-time data**:

The device can determine whether the network signal is weak based on the network scenario identification information such as **NetworkScene.scene(weakSignal/congestion)**.

**Judgment based on prediction**:

The device can determine whether it is about to enter an area where the network signal is weak based on prediction data such as **NetworkScene.weakSignalPrediction** returned during network scenario identification.

**Custom judgment**:

Your app can define a custom threshold for determining whether the network signal is weak based on network quality assessment information such as **NetworkQos(linkUpBandwidth/linkDownBandwidth/rttMs/linkUpBufferDelayMs/linkUpBufferCongestionPercent)**.

Your app can choose one or more methods based on service characteristics.
