---
title: "Location Simulation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-mock-location
fileName: ide-mock-location
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App"
updated: "2026-12-03 06:51:11"
---
# Location Simulation

Since version 26.0.0, the location simulation capability is introduced to help you debug and test app functions related to geographical locations.

#### When to Use

- Functional testing: Verify that service scenarios including map apps, location-based recommendation services, check-in features, and weather apps work properly, so that the app can obtain and process location information accurately.
- Edge scenario coverage: Simulate app behavior in different cities or landmarks around the world without traveling to the actual locations. For example, test whether the app's localized content is correct in cities such as Tokyo and London.
- Debugging: Reproduce bugs that occur only at specific geographic locations for quick identification and resolution.

#### Constraints

- A device running API version 26.0.0 or later has been connected via USB or Wi-Fi.
- Developer options must be enabled on the device.
- Only apps signed with a debug certificate are supported. Apps signed with a release certificate on AppGallery are not supported.

#### Procedure

1. On the menu bar, choose View > Tool Windows > Device File Browser to open Device File Browser.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1b/v3/K4koeooKSTq7oMdxFMm51Q/en-us_image_0000002792863358.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=5DDC27C174BF5499F510E40AF4EFB8C622CB59F04879C1DB122F2296667D7C35)
2. Click the button shown in the figure to open the location simulation window.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d2/v3/N1BjMtdVSNGO7GmTsCkgiQ/en-us_image_0000002792863356.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=6073D987DCE7C22DC34CF8DFF9D5B387D5049E1B8CDDD8AE9E5F6C9B4E688654)
3. Set the location information. Two modes are available:
  - Manual: used for simulating static locations. On this tab, manually enter the longitude, latitude, altitude, and azimuth of a location.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/0XEAVry9TOekNzvoMwHXaw/en-us_image_0000002821823263.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE083D84112F8171E527FCE7364780DFDFD3D1B8EA5272575E66956F1A2426C4)
  - Replay: used for simulating movement trajectories or continuous location changes. Click Open to import a local GPX file, set the interval, and click Apply to report the trajectory information in the GPX file at the specified interval.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bb/v3/1s5iImoWTuWaazj1n5Lt8w/en-us_image_0000002821743263.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD18C822E8A2BE5533C56D474E8E2F13538E3E0FF6E5BE2F7066B44E2E58460F)
4. To disable location simulation, deselect Virtual location to restore the real geographical location of the device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/35/v3/OvGcl5qfShqmcdEq2oD93w/en-us_image_0000002793023318.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=E4E10DA7FBF02D4432E08C36D27EB6160FBC12271879B1CA4CF7269CAB5452D3)
