---
title: "Geocoding"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-site-geocode
fileName: map-site-geocode
lang: en
section: "Guides and API references > Guides > Application Services > Map Kit > Place Search"
updated: "2026-12-02 11:48:44"
---
# Geocoding

#### Use Cases

The forward geocoding and reverse geocoding capabilities are provided.

- Forward geocoding: Obtains the longitude and latitude of the location based on its address.
- Reverse geocoding: Obtains the location information corresponding to the longitude and latitude.

#### API Description

The following table describes APIs for geocoding, which are mainly provided by methods in the [site](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site) namespace. For more information about the APIs, please refer to [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site).

| API | Description |
| --- | --- |
| [geocode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#geocode)(geocodeParams: [GeocodeParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#geocodeparams)): Promise<[GeocodeResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#geocoderesult)> | Performs forward geocoding. |
| [geocode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#geocode-1)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), geocodeParams: [GeocodeParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#geocodeparams)): Promise<[GeocodeResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#geocoderesult)> | Performs forward geocoding. The context can be passed. |
| [reverseGeocode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#reversegeocode)(reverseGeocodeParams: [ReverseGeocodeParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#reversegeocodeparams)): Promise<[ReverseGeocodeResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#reversegeocoderesult)> | Performs reverse geocoding. |
| [reverseGeocode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#reversegeocode-1)(context: [common.Context](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-context), reverseGeocodeParams: [ReverseGeocodeParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#reversegeocodeparams)): Promise<[ReverseGeocodeResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#reversegeocoderesult)> | Performs reverse geocoding. The context can be passed. |
| [GeocodeParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#geocodeparams) | Parameters for forward geocoding. |
| [GeocodeResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#geocoderesult) | Forward geocoding result. |
| [ReverseGeocodeParams](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#reversegeocodeparams) | Parameters for reverse geocoding. |
| [ReverseGeocodeResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/map-site#reversegeocoderesult) | Reverse geocoding result. |

#### Development Procedure

Import required modules.

```
import { site } from '@kit.MapKit';
import { BusinessError } from '@kit.BasicServicesKit';
```

#### Forward Geocoding

This capability obtains spatial coordinates (such as the longitude and latitude) of a place based on its address. A maximum of 10 records can be returned.

```
let params: site.GeocodeParams = {
  // Address information.
  query: 'Piazzale Dante, 41, 55049 Viareggio',
  language: 'en'
};
try {
  // Call the forward geocoding API to query the address.
  const result = await site.geocode(params);
  console.info(`Succeeded in geocoding. result is ${JSON.stringify(result)}`);
} catch (error) {
  const err: BusinessError = error as BusinessError;
  console.error(`Failed in geocoding. Code is ${err.code}, message is ${err.message}`);
}
```

#### Reverse Geocoding

```
let params: site.ReverseGeocodeParams = {
  // Longitude and latitude of a place.
  location: {
    latitude: 31.984410259206815,
    longitude: 118.76625379397866
  },
  language: 'en',
  radius: 0,
  isExtension: true,
  isNearbyAoi: true
};
try {
  // Call the reverse geocoding API to query the address based on coordinates.
  const result = await site.reverseGeocode(params);
  console.info(`Succeeded in reversing. result is ${JSON.stringify(result)}`);
} catch (error) {
  const err: BusinessError = error as BusinessError;
  console.error(`Failed in reversing. Code is ${err.code}, message is ${err.message}`);
}
```
