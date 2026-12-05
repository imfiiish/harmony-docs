---
title: "Map Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mapkit-5111
fileName: js-apidiff-mapkit-5111
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > Earlier Versions > 5.1.1(19) > OS Capabilities > API Change List > APIs Introduced in 5.1.1(19) Beta1"
updated: "2026-09-14 03:12:14"
---
# Map Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| API added | NA | Class Name: map; API declaration: interface IndoorMapInfo Difference: interface IndoorMapInfo | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: IndoorMapInfo; API declaration: buildingId: string; Difference: buildingId: string; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: IndoorMapInfo; API declaration: floorNames: string[]; Difference: floorNames: string[]; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: IndoorMapInfo; API declaration: floorOrders: number[]; Difference: floorOrders: number[]; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: IndoorMapInfo; API declaration: currentFloorName: string; Difference: currentFloorName: string; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: LogoAlignment; API declaration: TOP_CENTER = 4 Difference: TOP_CENTER = 4 | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: LogoAlignment; API declaration: BOTTOM_CENTER = 5 Difference: BOTTOM_CENTER = 5 | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: enum ScaleUnit Difference: enum ScaleUnit | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: ScaleUnit; API declaration: METRIC_UNIT = 0 Difference: METRIC_UNIT = 0 | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: ScaleUnit; API declaration: IMPERIAL_UNIT = 1 Difference: IMPERIAL_UNIT = 1 | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: navi; API declaration: function getTransitRoutes(context: common.Context, params: TransitRouteParams): Promise<TransitRouteResult>; Difference: function getTransitRoutes(context: common.Context, params: TransitRouteParams): Promise<TransitRouteResult>; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface TransitRouteParams Difference: interface TransitRouteParams | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitRouteParams; API declaration: origin: RouteCoordinate; Difference: origin: RouteCoordinate; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitRouteParams; API declaration: destination: RouteCoordinate; Difference: destination: RouteCoordinate; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitRouteParams; API declaration: departureTime?: number; Difference: departureTime?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitRouteParams; API declaration: preference?: number; Difference: preference?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: enum TransitMode Difference: enum TransitMode | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface TransitRouteResult Difference: interface TransitRouteResult | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitRouteResult; API declaration: routes?: TransitRoute[]; Difference: routes?: TransitRoute[]; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface TransitRoute Difference: interface TransitRoute | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitRoute; API declaration: id: string; Difference: id: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitRoute; API declaration: sections: TransitRouteSection[]; Difference: sections: TransitRouteSection[]; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitRoute; API declaration: busSortInfo?: BusSortInfo; Difference: busSortInfo?: BusSortInfo; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface BusSortInfo Difference: interface BusSortInfo | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BusSortInfo; API declaration: totalCost?: number; Difference: totalCost?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BusSortInfo; API declaration: walkLength?: number; Difference: walkLength?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BusSortInfo; API declaration: transferNum?: number; Difference: transferNum?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BusSortInfo; API declaration: fee?: number; Difference: fee?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BusSortInfo; API declaration: score?: number; Difference: score?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BusSortInfo; API declaration: routeId?: string; Difference: routeId?: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BusSortInfo; API declaration: currency?: string; Difference: currency?: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BusSortInfo; API declaration: arrivalTime?: number; Difference: arrivalTime?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BusSortInfo; API declaration: routeDesc?: number; Difference: routeDesc?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface TransitRouteSection Difference: interface TransitRouteSection | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitRouteSection; API declaration: type: string; Difference: type: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitRouteSection; API declaration: pedestrianSection?: PedestrianSection; Difference: pedestrianSection?: PedestrianSection; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitRouteSection; API declaration: transitSection?: TransitSection; Difference: transitSection?: TransitSection; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface PedestrianSection Difference: interface PedestrianSection | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: PedestrianSection; API declaration: id: string; Difference: id: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: PedestrianSection; API declaration: type: string; Difference: type: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: PedestrianSection; API declaration: arrival: PedestrianDepartureArrival; Difference: arrival: PedestrianDepartureArrival; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: PedestrianSection; API declaration: departure: PedestrianDepartureArrival; Difference: departure: PedestrianDepartureArrival; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: PedestrianSection; API declaration: language?: string; Difference: language?: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: PedestrianSection; API declaration: passthrough?: Passthrough[]; Difference: passthrough?: Passthrough[]; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: PedestrianSection; API declaration: polyline?: mapCommon.LatLng[]; Difference: polyline?: mapCommon.LatLng[]; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: PedestrianSection; API declaration: travelSummary?: BaseSummary; Difference: travelSummary?: BaseSummary; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface PedestrianDepartureArrival Difference: interface PedestrianDepartureArrival | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: PedestrianDepartureArrival; API declaration: place: Place; Difference: place: Place; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: PedestrianDepartureArrival; API declaration: time?: number; Difference: time?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface Passthrough Difference: interface Passthrough | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: Passthrough; API declaration: place: Place; Difference: place: Place; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: Passthrough; API declaration: offset?: number; Difference: offset?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface Place Difference: interface Place | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: Place; API declaration: location: mapCommon.LatLng; Difference: location: mapCommon.LatLng; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: Place; API declaration: type: string; Difference: type: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: Place; API declaration: name?: string; Difference: name?: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface BaseSummary Difference: interface BaseSummary | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BaseSummary; API declaration: duration: number; Difference: duration: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BaseSummary; API declaration: length: number; Difference: length: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: BaseSummary; API declaration: waitTime?: number; Difference: waitTime?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface TransitSection Difference: interface TransitSection | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: id: string; Difference: id: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: type: string; Difference: type: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: arrival: TransitArrival; Difference: arrival: TransitArrival; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: departure: TransitDeparture; Difference: departure: TransitDeparture; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: intermediateStops?: TransitStop[]; Difference: intermediateStops?: TransitStop[]; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: language?: string; Difference: language?: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: passthrough?: Passthrough[]; Difference: passthrough?: Passthrough[]; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: polyline?: mapCommon.LatLng[]; Difference: polyline?: mapCommon.LatLng[]; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: transport?: TransitTransport; Difference: transport?: TransitTransport; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: travelSummary?: BaseSummary; Difference: travelSummary?: BaseSummary; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: extraTransitSection?: ExtraTransitSection[]; Difference: extraTransitSection?: ExtraTransitSection[]; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: sectionDesc?: number; Difference: sectionDesc?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: firstVehicleHour?: number; Difference: firstVehicleHour?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: finalVehicleHour?: number; Difference: finalVehicleHour?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitSection; API declaration: stopOffset?: number; Difference: stopOffset?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface TransitArrival Difference: interface TransitArrival | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitArrival; API declaration: place: Place; Difference: place: Place; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitArrival; API declaration: delay?: number; Difference: delay?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitArrival; API declaration: time?: number; Difference: time?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitArrival; API declaration: exit?: TransitEntranceExit; Difference: exit?: TransitEntranceExit; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface TransitDeparture Difference: interface TransitDeparture | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitDeparture; API declaration: place: Place; Difference: place: Place; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitDeparture; API declaration: delay?: number; Difference: delay?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitDeparture; API declaration: time?: number; Difference: time?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitDeparture; API declaration: entrance?: TransitEntranceExit; Difference: entrance?: TransitEntranceExit; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface TransitEntranceExit Difference: interface TransitEntranceExit | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitEntranceExit; API declaration: name: string; Difference: name: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitEntranceExit; API declaration: location: mapCommon.LatLng; Difference: location: mapCommon.LatLng; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface TransitStop Difference: interface TransitStop | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitStop; API declaration: departure: TransitDeparture; Difference: departure: TransitDeparture; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitStop; API declaration: duration?: number; Difference: duration?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface TransitTransport Difference: interface TransitTransport | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitTransport; API declaration: mode: TransitMode; Difference: mode: TransitMode; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitTransport; API declaration: category?: string; Difference: category?: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitTransport; API declaration: color?: string; Difference: color?: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitTransport; API declaration: headsign?: string; Difference: headsign?: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitTransport; API declaration: name?: string; Difference: name?: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: TransitTransport; API declaration: textColor?: string; Difference: textColor?: string; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: navi; API declaration: interface ExtraTransitSection Difference: interface ExtraTransitSection | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: ExtraTransitSection; API declaration: intermediateStops: TransitStop[]; Difference: intermediateStops: TransitStop[]; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: ExtraTransitSection; API declaration: polyline: mapCommon.LatLng[]; Difference: polyline: mapCommon.LatLng[]; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: ExtraTransitSection; API declaration: transport: TransitTransport; Difference: transport: TransitTransport; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: ExtraTransitSection; API declaration: travelSummary: BaseSummary; Difference: travelSummary: BaseSummary; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: ExtraTransitSection; API declaration: firstVehicleHour?: number; Difference: firstVehicleHour?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: ExtraTransitSection; API declaration: finalVehicleHour?: number; Difference: finalVehicleHour?: number; | api/@hms.core.map.navi.d.ts |
| API added | NA | Class Name: ExtraTransitSection; API declaration: stopOffset?: number; Difference: stopOffset?: number; | api/@hms.core.map.navi.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MapComponentController; API declaration: setIndoorMapEnabled(enabled: boolean): void; Difference: setIndoorMapEnabled(enabled: boolean): void; | api/@hms.core.map.map.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MapComponentController; API declaration: isIndoorMapEnabled(): boolean; Difference: isIndoorMapEnabled(): boolean; | api/@hms.core.map.map.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MapComponentController; API declaration: switchIndoorMapFloor(buildingId: string, floorName: string): void; Difference: switchIndoorMapFloor(buildingId: string, floorName: string): void; | api/@hms.core.map.map.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Marker; API declaration: setAnnotationVisible(visible: boolean): void; Difference: setAnnotationVisible(visible: boolean): void; | api/@hms.core.map.map.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Marker; API declaration: isAnnotationVisible(): boolean; Difference: isAnnotationVisible(): boolean; | api/@hms.core.map.map.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: MapEventManager; API declaration: on(type: 'indoorMapEnter', callback: Callback<IndoorMapInfo>): void; Difference: on(type: 'indoorMapEnter', callback: Callback<IndoorMapInfo>): void; | api/@hms.core.map.map.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: MapEventManager; API declaration: off(type: 'indoorMapEnter', callback?: Callback<IndoorMapInfo>): void; Difference: off(type: 'indoorMapEnter', callback?: Callback<IndoorMapInfo>): void; | api/@hms.core.map.map.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: MapEventManager; API declaration: on(type: 'indoorMapExit', callback: Callback<void>): void; Difference: on(type: 'indoorMapExit', callback: Callback<void>): void; | api/@hms.core.map.map.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: MapEventManager; API declaration: off(type: 'indoorMapExit', callback?: Callback<void>): void; Difference: off(type: 'indoorMapExit', callback?: Callback<void>): void; | api/@hms.core.map.map.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: MapOptions; API declaration: scaleUnit?: ScaleUnit; Difference: scaleUnit?: ScaleUnit; | api/@hms.core.map.mapCommon.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: MapOptions; API declaration: indoorMapEnabled?: boolean; Difference: indoorMapEnabled?: boolean; | api/@hms.core.map.mapCommon.d.ts |
