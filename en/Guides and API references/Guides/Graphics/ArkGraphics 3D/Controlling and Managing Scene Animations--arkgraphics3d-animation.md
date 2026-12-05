---
title: "Controlling and Managing Scene Animations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkgraphics3d-animation
fileName: arkgraphics3d-animation
lang: en
section: "Guides and API references > Guides > Graphics > ArkGraphics 3D"
updated: "2026-12-02 11:47:06"
---
# Controlling and Managing Scene Animations

Animation: An important resource type in a 3D scene, used to control the movement of various elements in the scene. For example, to make a character in the scene walk, it is difficult to calculate and set the rotation angle of each joint of the character frame by frame. Therefore, for such complex animation requirements, the creators of 3D scene resources prepare the animation in advance and save the keyframe data of the animation and the interpolator type between keyframes in the model file.

ArkGraphics 3D provides APIs for you to play and control animations to achieve the expected rendering effect in the scene.

#### How to Develop

1. Import the required modules.
  Import the core types provided by ArkGraphics 3D in the page script to create and control 3D scenes, cameras, and animation resources.
  ```
  import { Animation, Camera, Scene, SceneResourceFactory } from '@kit.ArkGraphics3D';
  ```
2. Load scene resources.
  Call **Scene.load()** to load the .glb (or .gltf) model from the **resources/rawfile/** directory of your application, and obtain a scene object upon completion.
  ```
  Scene.load($rawfile('gltf/BrainStem/glTF/BrainStem.glb'))
    .then(async (result: Scene) => {
      this.scene = result;
      let rf: SceneResourceFactory = this.scene.getResourceFactory();
      // ...
    }).catch((err: string) => {
      console.error(err);
  });
  ```
3. Obtain an animation and register callbacks.
  Obtain an animation resource from **scene.animations[0]**, enable the animation, and register the **onStarted()** and **onFinished()** callbacks to listen for the animation playback status or trigger logic.
  ArkGraphics 3D provides the following animation callback APIs:
  - onStarted(): called when the animation starts (either through a start or restart operation).
  - onFinished(): called when the animation completes playback or the finish operation is performed.
  ```
  this.anim = this.scene.animations[0];
  if (this.anim) {
    this.anim.enabled = true;
    // Register callback function
    this.anim.onStarted(() => {
      // ...
      this.animationCallbackInvoked = 'animation on start';
    });
  
    this.anim.onFinished(() => {
      // ...
      this.animationCallbackInvoked = 'animation on finish';
    });
    // ...
  } else {
    console.error('No animation found in scene.');
  }
  ```
4. Create a camera and configure scene rendering parameters.
  Call **SceneResourceFactory.createCamera()** to create a camera and adjust the viewing position. Then, wrap the loaded scene into a SceneOptions object and specify the rendering type as **ModelType.SURFACE** to render the scene content via Component3D.
  ```
  // create a new camera.
  this.cam = await rf.createCamera({ name: 'Camera' });
  // set the camera.
  this.cam.enabled = true;
  this.cam.position.z = 5;
  this.sceneOpt = { scene: this.scene, modelType: ModelType.SURFACE } as SceneOptions;
  ```
5. Build the UI and control the animation.
  Render the 3D scene using Component3D and add buttons to the UI to control the animation playback status.
  ArkGraphics 3D provides the following APIs to control the animation status:
  - start: plays an animation based on the current progress.
  - stop: stops playing an animation and sets its progress to 0 (not started).
  - finish: finishes the playing of an animation and sets its progress of 1 (finished).
  - pause: pauses an animation. The animation remains in the current playing progress.
  - restart: plays an animation from the beginning.
  - seek: jumps to a specific progress point in the animation. For example, seek(0.3) reaches 30% of the total duration.
  ```
  Button('start')
    // ...
    .onClick(async () => {
      if (!this.scene || !this.scene.animations[0]) {
        return;
      }
      this.anim = this.scene.animations[0];
      this.anim.start();
    });
  
  Button('pause')
    // ...
    .onClick(async () => {
      if (!this.scene || !this.scene.animations[0]) {
        return;
      }
      this.anim = this.scene.animations[0];
      this.anim.pause();
    });
  
  Button('stop')
    // ...
    .onClick(async () => {
      if (!this.scene || !this.scene.animations[0]) {
        return;
      }
      this.anim = this.scene.animations[0];
      this.anim.stop();
    });
  
  Button('finish')
    // ...
    .onClick(async () => {
      if (!this.scene || !this.scene.animations[0]) {
        return;
      }
      this.anim = this.scene.animations[0];
      this.anim.finish();
    });
  
  Button('restart')
    // ...
    .onClick(async () => {
      if (!this.scene || !this.scene.animations[0]) {
        return;
      }
      this.anim = this.scene.animations[0];
      this.anim.restart();
    });
  
  Button('seek to 30% progress')
    // ...
    .onClick(async () => {
      if (!this.scene || !this.scene.animations[0]) {
        return;
      }
      this.anim = this.scene.animations[0];
      // seek to 30%
      this.anim.seek(0.3);
    });
  ```

#### Sample Code

- 3D graphics rendering using 3D engine APIs (ArkTS)
