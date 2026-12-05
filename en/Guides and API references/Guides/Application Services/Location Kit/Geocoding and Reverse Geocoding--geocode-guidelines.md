---
title: "Geocoding and Reverse Geocoding"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/geocode-guidelines
fileName: geocode-guidelines
lang: en
section: "Guides and API references > Guides > Application Services > Location Kit"
updated: "2026-12-02 11:48:18"
---
# Geocoding and Reverse Geocoding

#### Scenario

Describing a location by latitude and longitude is highly accurate but not intuitive or user-friendly. The system provides the following two conversion capabilities:

- Geocoding: Converts a geocode into specific latitude and longitude coordinates.
- Reverse geocoding: Converts specific latitude and longitude coordinates into a geocode.

A geocode contains multiple attributes that describe location information, such as country, administrative division, street, house number, and address description, making the information easier for users to understand.

#### Available APIs

The APIs used for conversion between latitude and longitude coordinates and geocodes are described below. For details, see [@ohos.geoLocationManager (Geolocation Manager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager).

| API | Description |
| --- | --- |
| [isGeocoderAvailable(): boolean](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagerisgeocoderavailable) | Checks whether the geocoding and reverse geocoding services are available. |
| [getAddressesFromLocation(request: ReverseGeoCodeRequest, callback: AsyncCallback<Array<GeoAddress>>): void](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetaddressesfromlocation) | Converts coordinates into geographic descriptions through reverse geocoding. This API uses an asynchronous callback to return the result. |
| [getAddressesFromLocationName(request: GeoCodeRequest, callback: AsyncCallback<Array<GeoAddress>>): void](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geolocationmanagergetaddressesfromlocationname) | Converts geographic descriptions into coordinates through geocoding. This API uses an asynchronous callback to return the result. |

#### How to Develop

The geocoding and reverse geocoding services need to access backend services. Ensure that your device is connected to the network to obtain information.

1. Import the **geoLocationManager** module. All functional APIs related to geocoding and reverse geocoding capabilities are provided by this module.
  ```
  import { geoLocationManager } from '@kit.LocationKit';
  ```
2. Define the geocoding parameters.
  ```
  let latitude: number = 31.12;
  let longitude: number = 121.11;
  let description: string = 'Zhangjiang Road, Pudong New Area, Shanghai';
  ```
3. Check whether the geocoding and reverse geocoding services are available.
  - Call **isGeocoderAvailable** to check whether the geocoding and reverse geocoding services are available. If yes, proceed to step 4. If the services are unavailable, the device does not have the geocoding and reverse geocoding capabilities. Do not use the related APIs.
    ```
    try {
      let isAvailable = geoLocationManager.isGeocoderAvailable();
      if (!isAvailable) {
          console.error('current device do not support geocoder');
      }
      // ...
    } catch (err) {
      console.error('errCode:' + err.code + ', message:'  + err.message);
      // ...
    }
    ```
4. Obtain the geocoding conversion result.
  - Call **getAddressesFromLocation** to convert coordinates into a list of [GeoAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geoaddress) objects that match the coordinates.
    ```
    let reverseGeocodeRequest: geoLocationManager.ReverseGeoCodeRequest = {'latitude': latitude, 'longitude': longitude, 'maxItems': 1};
    try {
      if (geoLocationManager.isGeocoderAvailable()) {
        geoLocationManager.getAddressesFromLocation(reverseGeocodeRequest, (err,data) => {
          if (err) {
            console.error('getAddressesFromLocation errCode:' + err.code + ', message:'  + err.message);
          } else {
            console.info('getAddressesFromLocation data: ' + JSON.stringify(data));
          }
          // ...
        });
      }
    } catch (err) {
      console.error('errCode:' + err.code + ', message:'  + err.message);
      // ...
    }
    ```
  - Call **getAddressesFromLocationName** to convert geographic descriptions (i.e., location information) into coordinates.
    ```
    let geocodeRequest: geoLocationManager.GeoCodeRequest = {'description': description, 'maxItems': 1};
    try {
      if (geoLocationManager.isGeocoderAvailable()) {
        geoLocationManager.getAddressesFromLocationName(geocodeRequest, (err, data) => {
          if (err) {
            console.error('getAddressesFromLocationName errCode:' + err.code + ', message:'  + err.message);
          } else {
            console.info('getAddressesFromLocationName data: ' + JSON.stringify(data));
          }
          // ...
        });
      }
    } catch (err) {
        console.error('errCode:' + err.code + ', message:'  + err.message);
        // ...
    }
    ```
    Your application can obtain the list of [GeoAddress](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geoaddress) objects that match the location information, which contains the corresponding coordinate data.
    If the location description to be queried may have duplicate names in multiple places, you can set [GeoCodeRequest](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager#geocoderequest) to specify a longitude and latitude range to efficiently obtain the desired accurate results.
