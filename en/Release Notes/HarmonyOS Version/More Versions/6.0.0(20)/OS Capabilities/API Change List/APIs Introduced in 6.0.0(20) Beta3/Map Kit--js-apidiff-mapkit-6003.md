---
title: "Map Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-release-notes/js-apidiff-mapkit-6003
fileName: js-apidiff-mapkit-6003
lang: en
section: "Release Notes > HarmonyOS Version > More Versions > 6.0.0(20) > OS Capabilities > API Change List > APIs Introduced in 6.0.0(20) Beta3"
updated: "2026-09-14 03:12:12"
---
# Map Kit

| Change Type | Old Version | New Version | d.ts File |
| --- | --- | --- | --- |
| Error code added | Class Name: MapComponentController; API declaration: addMarker(options: mapCommon.MarkerOptions): Promise<Marker>; Difference: NA | Class Name: MapComponentController; API declaration: addMarker(options: mapCommon.MarkerOptions): Promise<Marker>; Difference: 1002601005 | api/@hms.core.map.map.d.ts |
| Error code deleted | Class Name: MapComponentController; API declaration: addTileOverlay(params: mapCommon.TileOverlayParams): TileOverlay; Difference: 401 | Class Name: MapComponentController; API declaration: addTileOverlay(params: mapCommon.TileOverlayParams \| mapCommon.TileOverlayOptions): TileOverlay; Difference: NA | api/@hms.core.map.map.d.ts |
| Function changed | Class Name: MapComponentController; API declaration: addTileOverlay(params: mapCommon.TileOverlayParams): TileOverlay; Difference: params: mapCommon.TileOverlayParams | Class Name: MapComponentController; API declaration: addTileOverlay(params: mapCommon.TileOverlayParams \| mapCommon.TileOverlayOptions): TileOverlay; Difference: params: mapCommon.TileOverlayParams \| mapCommon.TileOverlayOptions | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: map; API declaration: interface Heatmap Difference: interface Heatmap | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: setData(data: mapCommon.WeightedLatLng[]): void; Difference: setData(data: mapCommon.WeightedLatLng[]): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: getData(): mapCommon.WeightedLatLng[]; Difference: getData(): mapCommon.WeightedLatLng[]; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: setColor(color: Record<number, number>): void; Difference: setColor(color: Record<number, number>): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: getColor(): Record<number, number>; Difference: getColor(): Record<number, number>; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: setIntensity(intensity: number \| Record<number, number>): void; Difference: setIntensity(intensity: number \| Record<number, number>): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: getIntensity(): number \| Record<number, number>; Difference: getIntensity(): number \| Record<number, number>; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: setOpacity(opacity: number \| Record<number, number>): void; Difference: setOpacity(opacity: number \| Record<number, number>): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: getOpacity(): number \| Record<number, number>; Difference: getOpacity(): number \| Record<number, number>; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: setRadius(radius: number \| Record<number, number>): void; Difference: setRadius(radius: number \| Record<number, number>): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: getRadius(): number \| Record<number, number>; Difference: getRadius(): number \| Record<number, number>; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: setRadiusUnit(radiusUnit: mapCommon.RadiusUnit): void; Difference: setRadiusUnit(radiusUnit: mapCommon.RadiusUnit): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: getRadiusUnit(): mapCommon.RadiusUnit; Difference: getRadiusUnit(): mapCommon.RadiusUnit; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: setVisible(visible: boolean): void; Difference: setVisible(visible: boolean): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: isVisible(): boolean; Difference: isVisible(): boolean; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: Heatmap; API declaration: remove(): void; Difference: remove(): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: map; API declaration: interface MvtOverlay Difference: interface MvtOverlay | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MvtOverlay; API declaration: addLayers(layers: mapCommon.MvtLayer[]): void; Difference: addLayers(layers: mapCommon.MvtLayer[]): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MvtOverlay; API declaration: removeLayers(layerIds: string[]): void; Difference: removeLayers(layerIds: string[]): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MvtOverlay; API declaration: changeLayers(addedLayers: mapCommon.MvtLayer[], removedLayerIds: string[]): void; Difference: changeLayers(addedLayers: mapCommon.MvtLayer[], removedLayerIds: string[]): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: map; API declaration: interface FlowFieldOverlay Difference: interface FlowFieldOverlay | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: FlowFieldOverlay; API declaration: setStyle(style: mapCommon.ParticleStyle): void; Difference: setStyle(style: mapCommon.ParticleStyle): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: FlowFieldOverlay; API declaration: getStyle(): mapCommon.ParticleStyle; Difference: getStyle(): mapCommon.ParticleStyle; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: map; API declaration: interface MassPointOverlay Difference: interface MassPointOverlay | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MassPointOverlay; API declaration: getId(): string; Difference: getId(): string; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MassPointOverlay; API declaration: setItems(items: mapCommon.MassPointItem[]): void; Difference: setItems(items: mapCommon.MassPointItem[]): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MassPointOverlay; API declaration: getItems(): mapCommon.MassPointItem[]; Difference: getItems(): mapCommon.MassPointItem[]; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MassPointOverlay; API declaration: setAnchorU(anchorU: number): void; Difference: setAnchorU(anchorU: number): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MassPointOverlay; API declaration: getAnchorU(): number; Difference: getAnchorU(): number; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MassPointOverlay; API declaration: setAnchorV(anchorV: number): void; Difference: setAnchorV(anchorV: number): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MassPointOverlay; API declaration: getAnchorV(): number; Difference: getAnchorV(): number; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MassPointOverlay; API declaration: setVisible(visible: boolean): void; Difference: setVisible(visible: boolean): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MassPointOverlay; API declaration: isVisible(): boolean; Difference: isVisible(): boolean; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MassPointOverlay; API declaration: remove(): void; Difference: remove(): void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: map; API declaration: type MassPointOverlayCallback = (massPointOverlay: MassPointOverlay, massPointItem: mapCommon.MassPointItem) => void; Difference: type MassPointOverlayCallback = (massPointOverlay: MassPointOverlay, massPointItem: mapCommon.MassPointItem) => void; | api/@hms.core.map.map.d.ts |
| API added | NA | Class Name: MyLocationDisplayType; API declaration: TRACK_ROTATE = 4 Difference: TRACK_ROTATE = 4 | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface TileOverlayOptions Difference: interface TileOverlayOptions | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: TileOverlayOptions; API declaration: tileUrl?: string; Difference: tileUrl?: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: TileOverlayOptions; API declaration: tileProvider?: TileProvider; Difference: tileProvider?: TileProvider; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: TileOverlayOptions; API declaration: transparency?: number; Difference: transparency?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: TileOverlayOptions; API declaration: fadeIn?: boolean; Difference: fadeIn?: boolean; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: TileOverlayOptions; API declaration: diskCacheEnabled?: boolean; Difference: diskCacheEnabled?: boolean; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: TileOverlayOptions; API declaration: diskCacheSize?: number; Difference: diskCacheSize?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: TileOverlayOptions; API declaration: diskCachePath?: string; Difference: diskCachePath?: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface HeatmapParams Difference: interface HeatmapParams | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: HeatmapParams; API declaration: id: string; Difference: id: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: HeatmapParams; API declaration: data: WeightedLatLng[]; Difference: data: WeightedLatLng[]; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: HeatmapParams; API declaration: color?: Record<number, number>; Difference: color?: Record<number, number>; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: HeatmapParams; API declaration: intensity?: number \| Record<number, number>; Difference: intensity?: number \| Record<number, number>; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: HeatmapParams; API declaration: opacity?: number \| Record<number, number>; Difference: opacity?: number \| Record<number, number>; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: HeatmapParams; API declaration: radius?: number \| Record<number, number>; Difference: radius?: number \| Record<number, number>; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: HeatmapParams; API declaration: radiusUnit?: RadiusUnit; Difference: radiusUnit?: RadiusUnit; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: HeatmapParams; API declaration: visible?: boolean; Difference: visible?: boolean; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: enum RadiusUnit Difference: enum RadiusUnit | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: RadiusUnit; API declaration: PIXEL_UNIT = 0 Difference: PIXEL_UNIT = 0 | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: RadiusUnit; API declaration: METER_UNIT = 1 Difference: METER_UNIT = 1 | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface WeightedLatLng Difference: interface WeightedLatLng | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: WeightedLatLng; API declaration: point: LatLng; Difference: point: LatLng; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: WeightedLatLng; API declaration: intensity?: number; Difference: intensity?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: type TileProvider = (x: number, y: number, z: number) => Promise<ArrayBuffer>; Difference: type TileProvider = (x: number, y: number, z: number) => Promise<ArrayBuffer>; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface MvtOverlayParams Difference: interface MvtOverlayParams | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtOverlayParams; API declaration: source: MvtSource; Difference: source: MvtSource; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtOverlayParams; API declaration: layers: MvtLayer[]; Difference: layers: MvtLayer[]; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface MvtSource Difference: interface MvtSource | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtSource; API declaration: tileUrl?: string; Difference: tileUrl?: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtSource; API declaration: tileProvider?: TileProvider; Difference: tileProvider?: TileProvider; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtSource; API declaration: minZoom?: number; Difference: minZoom?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtSource; API declaration: maxZoom?: number; Difference: maxZoom?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface MvtLayer Difference: interface MvtLayer | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtLayer; API declaration: id: string; Difference: id: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtLayer; API declaration: type: MvtLayerType; Difference: type: MvtLayerType; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtLayer; API declaration: sourceLayer: string; Difference: sourceLayer: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtLayer; API declaration: paint?: MvtPaint; Difference: paint?: MvtPaint; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface MvtPaint Difference: interface MvtPaint | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtPaint; API declaration: fillColor?: number \| Expression; Difference: fillColor?: number \| Expression; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtPaint; API declaration: fillOpacity?: number \| Expression; Difference: fillOpacity?: number \| Expression; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: enum MvtLayerType Difference: enum MvtLayerType | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MvtLayerType; API declaration: FILL = 'fill' Difference: FILL = 'fill' | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface Expression Difference: interface Expression | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: Expression; API declaration: operator: Operator; Difference: operator: Operator; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: Expression; API declaration: args: string \| string[] \| Expression[]; Difference: args: string \| string[] \| Expression[]; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: enum Operator Difference: enum Operator | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: Operator; API declaration: GET = 'get' Difference: GET = 'get' | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface FlowFieldOverlayParams Difference: interface FlowFieldOverlayParams | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: FlowFieldOverlayParams; API declaration: data: string; Difference: data: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: FlowFieldOverlayParams; API declaration: style?: ParticleStyle; Difference: style?: ParticleStyle; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface ParticleStyle Difference: interface ParticleStyle | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: ParticleStyle; API declaration: count?: number; Difference: count?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: ParticleStyle; API declaration: color?: number; Difference: color?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: ParticleStyle; API declaration: maxSpeed?: number; Difference: maxSpeed?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: ParticleStyle; API declaration: speedFactor?: number; Difference: speedFactor?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface MassPointItem Difference: interface MassPointItem | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MassPointItem; API declaration: itemId: string; Difference: itemId: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MassPointItem; API declaration: position: LatLng; Difference: position: LatLng; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MassPointItem; API declaration: title?: string; Difference: title?: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MassPointItem; API declaration: snippet?: string; Difference: snippet?: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: mapCommon; API declaration: interface MassPointOverlayParams Difference: interface MassPointOverlayParams | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MassPointOverlayParams; API declaration: id: string; Difference: id: string; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MassPointOverlayParams; API declaration: items: MassPointItem[]; Difference: items: MassPointItem[]; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MassPointOverlayParams; API declaration: icon: ResourceStr \| image.PixelMap; Difference: icon: ResourceStr \| image.PixelMap; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MassPointOverlayParams; API declaration: anchorU?: number; Difference: anchorU?: number; | api/@hms.core.map.mapCommon.d.ts |
| API added | NA | Class Name: MassPointOverlayParams; API declaration: anchorV?: number; Difference: anchorV?: number; | api/@hms.core.map.mapCommon.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MapComponentController; API declaration: addHeatmap(params: mapCommon.HeatmapParams): Promise<Heatmap>; Difference: addHeatmap(params: mapCommon.HeatmapParams): Promise<Heatmap>; | api/@hms.core.map.map.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MapComponentController; API declaration: addMvtOverlay(params: mapCommon.MvtOverlayParams): MvtOverlay; Difference: addMvtOverlay(params: mapCommon.MvtOverlayParams): MvtOverlay; | api/@hms.core.map.map.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MapComponentController; API declaration: setFramePerSecond(fps: number): void; Difference: setFramePerSecond(fps: number): void; | api/@hms.core.map.map.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MapComponentController; API declaration: addFlowFieldOverlay(params: mapCommon.FlowFieldOverlayParams): Promise<FlowFieldOverlay>; Difference: addFlowFieldOverlay(params: mapCommon.FlowFieldOverlayParams): Promise<FlowFieldOverlay>; | api/@hms.core.map.map.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MapComponentController; API declaration: addMassPointOverlay(params: mapCommon.MassPointOverlayParams): Promise<MassPointOverlay>; Difference: addMassPointOverlay(params: mapCommon.MassPointOverlayParams): Promise<MassPointOverlay>; | api/@hms.core.map.map.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MapComponentController; API declaration: setLanguage(language: string): void; Difference: setLanguage(language: string): void; | api/@hms.core.map.map.d.ts |
| Class Added Required Property Or Non-same-name Method | Class Name: global; API declaration: Difference: NA | Class Name: MapComponentController; API declaration: getLanguage(): string; Difference: getLanguage(): string; | api/@hms.core.map.map.d.ts |
| Added an overload method whose parameter types overlap with (or are subsets of) the existing method's parameter types to a class | Class Name: MapComponentController; API declaration: setSphereEnabled(enabled: boolean): void; Difference: setSphereEnabled(enabled: boolean): void; | Class Name: MapComponentController; API declaration: setSphereEnabled(enabled: boolean, animateDuration: number): void; Difference: setSphereEnabled(enabled: boolean, animateDuration: number): void; | api/@hms.core.map.map.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: Marker; API declaration: setIconBuilder(iconBuilder: CustomBuilder): Promise<void>; Difference: setIconBuilder(iconBuilder: CustomBuilder): Promise<void>; | api/@hms.core.map.map.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: MapEventManager; API declaration: on(type: 'massPointOverlayClick', callback: MassPointOverlayCallback): void; Difference: on(type: 'massPointOverlayClick', callback: MassPointOverlayCallback): void; | api/@hms.core.map.map.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: MapEventManager; API declaration: off(type: 'massPointOverlayClick', callback?: MassPointOverlayCallback): void; Difference: off(type: 'massPointOverlayClick', callback?: MassPointOverlayCallback): void; | api/@hms.core.map.map.d.ts |
| Interface Added Optional Or Required Method | Class Name: global; API declaration: Difference: NA | Class Name: TileOverlay; API declaration: clearDiskCache(): Promise<void>; Difference: clearDiskCache(): Promise<void>; | api/@hms.core.map.map.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: MapOptions; API declaration: language?: string; Difference: language?: string; | api/@hms.core.map.mapCommon.d.ts |
| Optional properties added to an API | Class Name: global; API declaration: Difference: NA | Class Name: MarkerOptions; API declaration: iconBuilder?: CustomBuilder; Difference: iconBuilder?: CustomBuilder; | api/@hms.core.map.mapCommon.d.ts |
