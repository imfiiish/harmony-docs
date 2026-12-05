---
title: "List and Grid Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-list-grid-development-overview
fileName: arkts-list-grid-development-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Lists and Grids"
updated: "2026-12-02 11:50:10"
---
# List and Grid Overview

Many applications require scrollable views to display collections of similar items, such as images, videos, music, news, or products. Depending on the layout requirements, these scenarios can be implemented using [List](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-list), [Grid](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-grid), or [WaterFlow](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-waterflow). For circular screens, [ArcList](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-arclist) is recommended.

When an application needs to scroll through collections of items from different categories. For example, an e‑commerce homepage that includes multi‑column grid category entries, waterfall‑flow product widgets, and linear list recommendations, or a social app feed that contains text lists, nine‑square grid images, and video cards. Such scenarios can be implemented by combining multiple [lazy‑loading layouts](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-layout-development-create-lazy-layout) within a scrollable parent component (such as **Scroll**, **List**, or **WaterFlow**).

#### List

The **List** component is ideal for single-column or multi-column layouts where columns have uniform widths. Common use cases include contact lists, music playlists, and shopping lists.

In scenarios like live comment feeds or instant messaging, where new data is appended to the bottom, the list should automatically scroll upward to reveal newly added items. This behavior can be enabled by [stackFromEnd](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#stackfromend19).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3f/v3/77DQ_4pnRBKi4iOtyRgegg/en-us_image_0000002800109066.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=218020ADEA2893C999F7B42ACF1C08266451340F469F2788A9FE1892EEDBEE12)

#### Grid

A grid layout organizes items into rows and columns, allowing flexible positioning by specifying the target cell for each item. Typical use cases include image galleries, calendars, and calculators.

To support items that span multiple rows or columns, configure the grid using [GridLayoutOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#gridlayoutoptions10).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/9Tn44LhMSeispDVkaqLniw/en-us_image_0000002828548963.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=A9BA0AB260C2E4D7369C0EE326B43BB865583A40805A504BE7011BEB95BC16D7)

#### Waterfall Flow

Waterfall flow is a multi-column layout where columns have equal width but items can vary in height. It is well-suited for staggered layouts such as image feeds, video previews, and product recommendations.

To support mixed layouts with varying column counts on the same page, use [WaterFlowOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#waterflowoptions).

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/01/v3/YWW2iyg3TTeFq9fbfRKT_Q/en-us_image_0000002828668889.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=30F6959D06991373B3C2EEC3A83ABC9C87B6EFDDDD2758B90B5830B9DDAA8876)

#### Arc List

An arc list is a specialized list designed for circular screens. It supports automatic scaling of items as they approach the top or bottom edges of the display.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c4/v3/QzywIEE8T3m9CQSrBYpiKQ/en-us_image_0000002800269008.png?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=71C6AF4218D9B11561CA48D0DD22D623F8A7F037DA544B3F8499E9A417B08713)

#### Lazy Loading Layout

A lazy loading layout container is a type of layout container that is nested within a scrollable parent component (**Scroll**, **List**, or **WaterFlow**) and is responsible for loading child components on demand. Such containers do not provide scrolling capability themselves; scrolling is handled uniformly by the parent component. They create and lay out only the child components that fall within the visible area of the scrollable parent component, and pre‑load content half a screen above and below the visible area during idle time between frames, thereby reducing first‑frame rendering time and memory overhead. ArkUI provides three types of layout containers that support lazy loading: [LazyColumnLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazycolumnlayout), [LazyVGridLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazyvgridlayout), and [LazyVWaterFlowLayout](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-lazyvwaterflowlayout). Different lazy loading layout containers offer different layout modes, allowing you to combine multiple types of lazy loading layout containers within the same parent component to flexibly implement mixed layouts.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/BD8IAhriS4SpTo1P3Mq--g/en-us_image_0000002800109068.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130419Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E98AC29F9EE5A97154946407E29655570D1E3F017ABE38844EA1B0A08C66317)

#### Capability Comparison

| Capability | List | Grid | WaterFlow | ArcList |
| --- | --- | --- | --- | --- |
| General scrolling capability | Supported | Supported | Supported | Supported |
| Item grouping | [ListItemGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitemgroup) | [GridLayoutOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#gridlayoutoptions10) | [WaterFlowSections](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-waterflow#waterflowsections12) | Not supported |
| Sticky items | Supported via the [sticky](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-list#sticky9) attribute | Not supported | Not supported | Not supported |
| Drag-and-drop sorting | Supported with [drag-and-drop sorting](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-drag-sorting), including animations and automatic scrolling when dragged to the edge | Supported with built-in animation [supportAnimation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-grid#supportanimation8) (only when all items occupy 1 row and 1 column), and no automatic scrolling when dragged to the edge | Not supported | Not supported |
| Swipe actions | Supported via the [swipeAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-listitem#swipeaction9) attribute | Not supported | Not supported | Not supported |
| Item spacing | Supported | Supported | Supported | Supported |
| Item dividers | Supported | Not supported | Not supported | Not supported |
