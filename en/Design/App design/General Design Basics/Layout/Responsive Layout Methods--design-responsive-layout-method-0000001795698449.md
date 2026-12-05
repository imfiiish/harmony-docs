---
title: "Responsive Layout Methods"
source: https://developer.huawei.com/consumer/en/doc/doccenter-ux-design/design-responsive-layout-method-0000001795698449
fileName: design-responsive-layout-method-0000001795698449
lang: en
section: "Design > App design > General Design Basics > Layout"
updated: "2026-01-27 09:42:33"
---
# Responsive Layout Methods

When the size of the window container changes, the UI elements need to automatically change to adapt to the container size.

The following eight layout methods are provided based on application scenarios. Different methods can be used together during multi-device application design.

#### Adaptive Stretching

The display width of a single piece of content or a group of content is not a fixed value. Instead, the width is determined based on the relative reference object. When the width of the reference object has changed, the display width of the content or the content spacing automatically stretches.

**Left-right stretching**

|  |  |
| --- | --- |
| When the size of a container component changes, the increased or decreased amount of space is allocated to the specified area in the container component. For example, in a list and toggle combination, when the window width changes, the toggle has a fixed width and a fixed position relative to the right edge of the list, whereas the combination and the text width adaptively change. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174232.92409209207351136022107437090783:50001231000000:2800:0BA8766AFCD581D59D33AC551D10F1D44D177126912783FEA7F16C1A67E1A096.gif) |

**Equalized stretching**

|  |  |
| --- | --- |
| When the size of a container component changes, the increased or decreased space is evenly allocated to all blank areas in the container component. Adaptive stretching applies to content and content combinations that have a flexible display width and are insensitive to the aspect ratio, such as texts, common buttons, and spacing. For example, in an icon grid, when the window width changes, the distance between two adjacent entry icons and the distance between the icons and the left and right edges change equally. If the width after stretching is insufficient to display the default content, ensure the content integrity or the display effects of others based on the scenario, and use other adaptive methods such as truncation or line feed. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174232.27335892997205992355813390504286:50001231000000:2800:F6A2C4A02AB79F7FAFCDB8A3D073E871CB74C25B5A1A85C9C11046BEF09548EC.gif) |

#### Adaptive Scaling

The width and height of a component are displayed in a fixed ratio and determined based on the relative reference object. When the display size of the reference object changes, the element size scales accordingly.

**Scaling**

|  |  |
| --- | --- |
| The width or height of a child component varies with the container component according to the preset proportion. For example, no matter how the screen width or height changes, the watch face is always complete and has its width and height determined based on the shorter side. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174232.47386441388134340932203023036515:50001231000000:2800:FE46A3E789A01398BCBDFEDB06B01119FEB6D642C15E29BC27E4BB68456F9F9F.gif) |

**Proportional scaling**

|  |  |
| --- | --- |
| The width and height of a child component change with the container component, with its aspect ratio fixed at the preset value. Adaptive scaling applies to content with a fixed aspect ratio, such as images, round buttons, banners, and images that reflect the shape of real objects. For example, for an illustration with a subject and a background, the image content is cropped based on the width change and scaled by 50% based on the height change. Do not scale all components or scale a component to a size that exceeds 50% of the screen. Otherwise, the information that users can obtain decreases. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174232.41940715075806918350605900956577:50001231000000:2800:A9125240DBD9134E1061A894DE7D01154296563ECF5A33473D2C240E2E2D0B3D.gif) |

#### Adaptive Extension

The number of displayed components is not fixed. Instead, it is determined based on the relative reference object. When the width of the reference object has changed, the number of displayed components automatically extends.

**Adaptive extension**

|  |  |
| --- | --- |
| The child components within a container component are displayed or hidden according to their **sequence in the container**. For example, the last content of a subtab or scrollable grid is partially exposed under the default width, indicating that there are more components on the right. When the screen width changes, more components are displayed while each component has a fixed width and supports the scrolling interaction. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174232.38730105118731356531740942392995:50001231000000:2800:3810A5F4754E3E83EB44C71B209D1F646FFE522DD3BDE8D5B0C7B68531DFF0EE.gif) |

**Adaptive hiding**

|  |  |
| --- | --- |
| The child components of a container component are displayed or hidden according to their preset priority. Child components with the same priority are displayed or hidden at the same time. Adaptive extension applies to content that has the same interaction level and can be filled with more data, such as tabs, operation blocks, and recommendation columns. For example, music playback buttons in the same row have different priorities. When the screen width changes, the buttons with lower priorities can be extended or hidden. You need to determine whether the hidden content affects the function integrity, and consider using sliding or the **More** button to display the hidden content. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174232.08244352584505710625956213030090:50001231000000:2800:21BDA4AD6CED70939580EC9534366030222A5BDBAE20507952AF7D3A39EFDA61.gif) |

#### Adaptive Wrapping

|  |  |
| --- | --- |
| When the size of a container component changes, if the screen is insufficient to display the complete content, the system automatically wraps the content. Adaptive wrapping applies to content such as operation blocks and content streams that have the same interaction level and request the type and quantity integrity. For example, when the width of the parent container is sufficient, the operation blocks are located in a same row. When the width reduces, they are arranged vertically. | ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174232.33932498790931414360750140052816:50001231000000:2800:05C0E4D0EE9784CE72BF55D90B358F0C4203E99778B8F5BC6133427B2DACBF99.gif) |

#### Indentation Layout

This layout reveals different indentation effects on devices with different widths to better display content on a wide screen.

This layout is applicable to the text-only, image above text, and widget layouts. The indentation occupies the columns based on the column specifications.

|  |
| --- |
| ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174232.07274977430039172400709877141457:50001231000000:2800:033754E882988AA043C591D1BA8C128AFF5452035BD08415DE1CA9918DBE3053.png) |
| For 8-column or 12-column grid layouts, you can employ the 6-column or 8-column indentation. |

#### Orientation Layout

This layout changes the content orientation from up/down to left/right or vice versa.

The orientation layout is applicable to device orientation changes and the scenario that requires content integrity while the aspect ratio changes significantly (greater than 200%).

For example, the image and text arranged up and down in the portrait mode are arranged left and right in the landscape mode.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174233.15377383982917199627013975281608:50001231000000:2800:156A0D108D4F665BAB4DD884CC939968640C99815411A93B004792C281D3F3DA.png)

#### Repetition Layout

This layout allows you to place the components with the same attributes horizontally in parallel on a wide screen.

The repetition layout applies to images and their combinations that are sensitive to the aspect ratio when the original image is scaled by more than 150% during content scaling.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174233.43692152276248214647334485893891:50001231000000:2800:FE15813A937498FF1900C7A4822C8A7B1023509B0A99FBB210C246EF39230606.png)

#### Split-view Layout

This layout allows upper- and lower-level interfaces to be displayed in left-right mode on a wide screen.

When the horizontal vp is greater than or equal to 600, the split-view layout can be responded.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20260127174233.52488144286329027690904981994913:50001231000000:2800:1F40BDCC0E6A993AC17032197B62582D0D924A8DB8F8C1A13DCF4C5AD24A3389.png)

#### Development Documents

[Responsive Layout](https://developer.huawei.com/consumer/en/doc/doccenter-multi-device/bpta-multi-device-responsive-layout)
