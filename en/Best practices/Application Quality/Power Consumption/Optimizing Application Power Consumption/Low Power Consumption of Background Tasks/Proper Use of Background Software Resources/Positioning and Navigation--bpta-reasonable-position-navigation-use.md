---
title: "Positioning and Navigation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-app-quality/bpta-reasonable-position-navigation-use
fileName: bpta-reasonable-position-navigation-use
lang: en
section: "Best practices > Application Quality > Power Consumption  > Optimizing Application Power Consumption > Low Power Consumption of Background Tasks > Proper Use of Background Software Resources"
updated: "2026-11-23 13:53:26"
---
# Positioning and Navigation

When the positioning and navigation service is used, the app that applies for a continuous task should be set with an appropriate use scenario.

#### Constraints

N/A

#### Example

Passive positioning can be used for apps:

Method 1:

```
import { geoLocationManager } from '@kit.LocationKit';

let requestInfo: geoLocationManager.LocationRequest = {
  'scenario': geoLocationManager.LocationRequestScenario.NO_POWER,
  'timeInterval': 0,
  'distanceInterval': 0,
  'maxAccuracy': 0
};
```

Method 2:

```
import { geoLocationManager } from '@kit.LocationKit';

let requestInfo: geoLocationManager.LocationRequest = {
  'priority': geoLocationManager.LocationRequestPriority.LOW_POWER,
  'timeInterval': 0,
  'distanceInterval': 0,
  'maxAccuracy': 0
};
```

For details about how to use the APIs, see [Location Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/location-kit).
