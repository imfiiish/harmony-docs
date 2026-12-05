---
title: "Particle Animation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-particle-animation
fileName: arkts-particle-animation
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > UI Development (ArkTS-based Declarative Development Paradigm) > Using Animation"
updated: "2026-12-02 11:50:53"
---
# Particle Animation

[Particle animation](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-particle-animation) is created using the **Particle** component and consists of a multitude of particles that are randomly generated within a specified area. These particles can take the form of points, images, or other shapes. By animating different aspects of the particles, such as color, opacity, scale, velocity, acceleration, and spin angle, you can create engaging and dynamic visual effects. For example, you can simulate an impressive snowfall animation by animating the particles to represent snowflakes.

Below is a simple implementation of the particle animation:

```
@Entry
@Component
struct ParticleExample {
  build() {
    Stack() {
      Text()
        .width(300).height(300).backgroundColor('rgb(240, 250, 255)')
      Particle({ particles: [
        {
          emitter: {
            particle: {
              type: ParticleType.POINT, // Particle type.
              config: {
                radius: 5 // Point radius.
              },
              count: 100, // Total number of particles.
            },
          },
          color:{
            range:['rgb(39, 135, 217)','rgb(0, 74, 175)'], // Initial color range
          },
        },
      ]
      }).width(250).height(250)
    }.width('100%').height('100%').align(Alignment.Center)
  }
}
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/22/v3/h96yxRY9S7KaYmbOQFq9kg/en-us_image_0000002828669167.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=E84F303963471FBDEC73EAB89E3E0A73D9E45037BFCEE788EFEC72ACCCF231ED)

#### Implementing a Particle Emitter

A particle emitter in particle animation is primarily used to define the initial properties (such as type and position), of particles, control the rate of particle emission, and manage the lifecycle of the particles. You can update the position of the emitter by adjusting the emitter position, emission rate, and emission window size using the [emitter](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-particle-animation#emitter12) API.

```
// ...
@State emitterProperties: Array<EmitterProperty> = [
  {
    index: 0,
    emitRate: 100,
    position: { x: 60, y: 80 },
    size: { width: 200, height: 200 }
  }
]

Particle(...).width(300).height(300).emitter(this.emitterProperties) // Dynamically adjust the position of the particle emitter.
// ...
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/W8-ON1XlTRuIrrpvpuxXag/en-us_image_0000002800269284.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=480BAB50433E407A5E8317B0899789C6E2EDFE2C080CE9F23AD665FA01EBB078)

#### Setting the Particle Color

Use the [range](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-particle-animation#particlecolorpropertyoptions) property to define the initial color range for particles, and the [distributionType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-particle-animation#particlecolorpropertyoptions) property to specify how the initial color's random values are distributed. You can choose between uniform distribution or normal (Gaussian) distribution.

```
// ...
color: {
  range: ['rgb(39, 135, 217)','rgb(0, 74, 175)'], // Initial color range.
  distributionType: DistributionType.GAUSSIAN // Random value distribution type of the initial color.
},
// ...
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/DolT7QacRaa8Mqc1YeSN9Q/en-us_image_0000002800109346.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=F3144A953C65F8D8D17769FABC4E29D0A2FEFC9462B367B97271A1368C6315AF)

#### Setting the Particle Lifetime

The lifetime of a particle, from creation to expiration, is used to specify how long a particle exists. Use the **lifetime** and **lifetimeRange** properties of [EmitterParticleOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-particle-animation#emitterparticleoptions18) to define the particle lifetime.

```
// ...
emitter: {
  particle: {
    // ...
    lifetime: 300, // Particle lifetime, in ms.
    lifetimeRange: 100 // Range of particle lifetime values, in ms.
  },
  emitRate: 10, // Number of particles emitted per second.
  position: [0, 0],
  shape: ParticleEmitterShape.RECTANGLE // Emitter shape.
},
color: {
  range: ['rgb(39, 135, 217)','rgb(0, 74, 175)'], // Initial color range.
},
// ...
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/VS_oqZXWQXebPXx1jt3Q2A/en-us_image_0000002828549243.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=83C475E82584DD85F9A1375AE8B5F2E93510A3350F556025DF1B6CEC4D1FBFBA)

#### Setting the Particle Disturbance Field

A disturbance field is a mechanism used to influence the motion of particles in a particle animation. It works by applying specific forces to particles within a defined spatial area, thereby altering their trajectories and behaviors. This results in more complex and natural-looking animation effects, adding a touch of realism to the particle movement. Use [disturbanceFields](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-particle-animation#disturbancefields12) to set the disturbance field.

```
// ...
Particle({ particles: [
  {
    emitter: // ...
    color: // ...
    scale: {
      range: [0.0, 0.0],
      updater: {
        type: ParticleUpdater.CURVE,
        config: [
          {
            from: 0.0,
            to: 0.5,
            startMillis: 0,
            endMillis: 3000,
            curve: Curve.EaseIn
          }
        ]
      }
    },
    acceleration: { // Configuration of acceleration, which changes in two dimensions: magnitude and direction. speed indicates the magnitude of acceleration, and angle indicates the direction of acceleration.
      speed: {
        range: [3, 9],
        updater: {
          type: ParticleUpdater.RANDOM,
          config: [1, 20]
        }
      },
      angle: {
        range: [90, 90]
      }
    }

  }
]
}).width(300).height(300).disturbanceFields([{
  strength: 10,
  shape: DisturbanceFieldShape.RECT,
  size: { width: 100, height: 100 },
  position: { x: 100, y: 100 },
  feather: 15,
  noiseScale: 10,
  noiseFrequency: 15,
  noiseAmplitude: 5
}])
// ...
```

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/nOgBTWmxTFq2x05kNBMKJQ/en-us_image_0000002828669169.gif?HW-CC-KV=V1&HW-CC-Date=20261205T130421Z&HW-CC-Expire=31536000000&HW-CC-Sign=E768B153E43C616DF5063279A992F0E62502EEE96C104CB8AA8A0D2852FAE7F5)
