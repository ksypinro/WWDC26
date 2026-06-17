---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/245/"
video_id: "meet-with-apple-245"
title: "Transform your game with Apple Vision Pro"
year: 2025
fetched_at: "2026-06-17T14:40:57+00:00"
---

# Transform your game with Apple Vision Pro

## Title

Transform your game with Apple Vision Pro

## Description

Join Nathaniel Ellingson from Apple's Developer Ecosystem team to learn how to bring your game into the spatial computing era. Find out how Apple Vision Pro's precise hand tracking, spatial accessories, ultra-high resolution displays, and native frameworks like RealityKit and Metal empower creators to craft immersive and visually stunning gaming experiences. This session was originally presented as part of the Meet with Apple activity “Press Start: Game development on Apple platforms.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/245/1/b0e93054-4b16-4d29-b360-84051e6c97fd/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/245/1/b0e93054-4b16-4d29-b360-84051e6c97fd/downloads/meet-with-apple-245_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/245/1/b0e93054-4b16-4d29-b360-84051e6c97fd/downloads/meet-with-apple-245_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [What’s new in visionOS 26](https://developer.apple.com/videos/play/wwdc2025/317)
- **WWDC24**: [Bring your iOS or iPadOS game to visionOS](https://developer.apple.com/videos/play/wwdc2024/10093)
- **WWDC24**: [Explore game input in visionOS](https://developer.apple.com/videos/play/wwdc2024/10094)

## Summary

Not available on page

## Transcript

[00:07] Hello, my name is Nathaniel and I'm an engineer here at Apple.
[00:11] Today I want to talk about how you can bring your apps and games to Apple Vision Pro.
[00:18] Spatial computing opens up an entirely new dimension for gaming,
[00:21] allowing you to create experiences that are more immersive, interactive,
[00:25] and personal than ever before.
[00:28] And it starts with the display.
[00:30] Now take a look at the huge screen behind me
[00:34] and imagine all those pixels shrunk down, placed in front of each eye.
[00:39] This is made possible by Apple Vision Pro Micro OLED system for you
[00:43] as a game developer, this means incredible visual fidelity.
[00:46] Your textures, your models, your art.
[00:49] It's all presented with stunning sharpness and clarity,
[00:52] totaling over 23 million pixels.
[00:56] And with Apple Vision Pro, the display becomes an infinite canvas that surrounds you,
[01:01] enabled by some truly groundbreaking hardware.
[01:04] The canvas can be a fully virtual world, or it can be your own surroundings.
[01:10] When your player's environment becomes a stage for your experience,
[01:13] our high resolution passthrough allows your game to seamlessly blend
[01:16] with the physical space.
[01:18] The platform models their surroundings,
[01:20] allowing your game content to realistically interact with their world.
[01:25] And this capability is on full display in games like Super Fruit Ninja.
[01:30] Here, the platform's understanding of the room allows the game to break out
[01:33] of the 2D plane and bring the action into the player space.
[01:38] It completely transforms the experience by making the game world
[01:41] and the real world feel connected.
[01:46] Of course, a game needs more than a canvas.
[01:48] It needs interaction on Apple Vision Pro.
[01:52] The primary input method is the most natural one.
[01:54] We have a player's eyes and hands.
[01:57] The system tracks hand movements at a high frequency,
[02:00] enabling precise and low latency interactions that feel incredibly intuitive.
[02:05] This enables high energy direct manipulation games like Thrasher,
[02:09] where your hands become the controller guiding a creature through a dynamic,
[02:13] responsive world.
[02:15] But it also supports more subtle, nuanced interactions.
[02:20] In Blackbox, custom gestures are used to solve clever puzzles that challenge you
[02:24] to think outside the box.
[02:26] This shows the incredible range of gameplay that you can design
[02:29] around hands as the primary input.
[02:33] And for games that benefit from the tactile feedback of physical controls.
[02:36] visionOS also has robust support for controllers.
[02:40] Now in visionOS 26 spatial game controllers.
[02:45] visionOS 26 adds support for the PlayStation VR2 Sense controller
[02:49] with the Game Controller framework.
[02:51] It combines the familiar layout of a traditional gamepad with its buttons, joysticks,
[02:55] and trigger with full six degree of freedom spatial tracking,
[02:59] making it a great option
[03:00] for games that require complex button inputs or fast paced action.
[03:06] Vision Pro was already a beast when it came to compute,
[03:09] and that's been pushed even further with the desktop class M5 Apple silicon chip.
[03:15] These incredible displays pass through desktop level CPU
[03:20] and input technologies are all brought to life by the power of Apple Silicon
[03:24] in an integrated software frameworks.
[03:26] This unified foundation is what makes it possible to deliver
[03:29] deliver these amazing spatial experiences.
[03:34] So you've seen the ingredients that make gaming on Apple Vision Pro so compelling.
[03:40] The question now is how do you bring your games to this new platform?
[03:45] First, I'll show how your existing games
[03:47] for other Apple platforms may already be compatible with visionOS.
[03:52] Then I'll explore how you can build games with native frameworks
[03:56] which can take full advantage of all the features on Vision Pro.
[04:02] Finally, I'll show how you can use existing skills
[04:04] and workflows with third party engines like unity to port existing projects
[04:09] or build entirely new experiences.
[04:14] So I'll start with the easiest path, which leverages work you've already done.
[04:18] If you have a game on the App Store for iPhone or iPad,
[04:22] you may have a visionOS game already.
[04:26] Most apps designed for iOS and iPadOS are automatically compatible with visionOS,
[04:31] and can be made available
[04:32] on the App Store for Vision Pro.
[04:34] Here's a great example Wylde Flowers is an Apple Arcade title originally built
[04:39] for iPhone and iPad.
[04:42] On visionOS, apps built for other platforms can run
[04:45] in a window that the player can resize and place anywhere in their room,
[04:49] offering a beautiful personal big screen experience.
[04:53] And input works great using the standard look and tap gestures.
[05:00] To make your compatible game available on visionOS,
[05:02] all you need to do is go to your app's pricing
[05:04] and availability page in App Store Connect,
[05:06] and ensure that the checkbox
[05:08] to make this app available on Apple Vision Pro is selected.
[05:11] It's as simple as that.
[05:14] Because Wylde Flowers already runs on these other devices,
[05:18] it's automatically compatible with visionOS.
[05:20] It provides a fantastic experience automatically
[05:23] with no additional work from the developer.
[05:28] So that covers the out-of-the-box compatibility experience for iOS
[05:31] and iPadOS apps with no code changes.
[05:35] But sometimes you might want
[05:36] to adapt your compatible games behavior specifically for visionOS.
[05:41] For example, since there's no touch screen,
[05:44] you might recommend the use of a game controller or adjust your UI layout.
[05:50] To do that, your app needs to know when it's running on Vision Pro.
[05:54] So new in iOS 26. The is iOS app on Vision flag allows your compatible iPhone
[06:00] or iPad game to know when it's running on visionOS.
[06:03] You can use this to conditionally enable features that make the most sense
[06:06] for a spatial experience,
[06:10] and we also want to ensure your most graphically intensive games look their best.
[06:15] That's why new and visionOS 26 memory limits have increased
[06:19] for performance intensive iPad games.
[06:21] This means you can bring your highest quality assets to visionOS with confidence.
[06:28] Leading developers are bringing their ambitious
[06:30] and graphically demanding titles to the platform, thanks
[06:32] to compatibility across Apple devices.
[06:35] Control pushes the boundaries of real time graphics
[06:37] and enables Raytracing with the new M5 chip.
[06:41] Where Winds Meet showcases massive open world scale and titles like Pools
[06:46] and Sniper Elite four demonstrate the diverse range
[06:49] of high end gaming experiences possible on Vision Pro.
[06:54] For those of you who want to begin blending the 2D world of your game
[06:57] with the 3D world of spatial computing,
[07:00] the next step is to recompile your game against the visionOS SDK.
[07:05] This unlocks the ability to use native visionOS frameworks.
[07:10] The team behind Wylde Flowers did exactly this by recompiling.
[07:14] They were able to use RealityKit to add a beautiful,
[07:17] dynamic 3D frame that exists in the player's world,
[07:21] and a spatial garden right alongside their existing 2D game view.
[07:25] This is a great incremental step towards a more spatial experience.
[07:32] Next, I'll show you how you can build apps
[07:35] and games for Vision Pro with native Apple frameworks.
[07:40] Apps built with native frameworks have access to the full spectrum of immersion,
[07:44] from windows and volumes in the shared space,
[07:46] to fully immersive experiences
[07:48] in the full space where your game can completely take over
[07:51] the player's surroundings.
[07:54] By default, apps launch into the shared space where they can exist side by side.
[08:00] You can think of this like app windows on your desktop.
[08:04] The sample project Petite Asteroids exists in a shared space,
[08:08] a volumetric window that you can place on the floor or a tabletop.
[08:12] Petite Asteroids uses native frameworks like RealityKit and SwiftUI,
[08:16] and you can download the complete project from the developer
[08:18] website to learn more about how we put this game together.
[08:23] The other type of space is a full space,
[08:26] and you can think of this like the full screen version
[08:28] of an app on your Mac desktop.
[08:31] Here, only your app's views are visible to the person wearing the device.
[08:37] When developing in a full space,
[08:39] you have access to two powerful paths for rendering your content.
[08:43] You can build with RealityKit,
[08:44] which provides a rich set of features right out of the box, or for maximum control,
[08:51] you can drive the display directly using Metal and Compositor Services.
[08:55] Both of these native paths unlock the ability to create a truly
[08:59] the truly immersive experiences we're about to see.
[09:03] All full Spaces on visionOS can fill a person's entire field of view.
[09:08] They can be rendered with or without pass through,
[09:11] and you can add a skydome to a full space
[09:13] to completely immerse a person inside a virtual world.
[09:18] To build for these spaces, you'll use our native Apple frameworks.
[09:23] There's a comprehensive suite of technologies available,
[09:25] and it's helpful to think of them in a few key categories.
[09:30] For example, SwiftUI is the backbone of your app on Vision Pro,
[09:34] and it's how you declare views, including the immersive spaces in your app.
[09:40] Next, frameworks for 3D content and rendering,
[09:43] where you'll probably choose between RealityKit or Metal.
[09:49] And finally, frameworks for core gameplay services like SharePlay
[09:52] for shared experiences.
[09:54] Game Center for Leaderboards and Leaderboards.
[09:56] Achievements and Challenges and Game Controller for input.
[10:02] I'll start with the backbone of native app UI SwiftUI.
[10:08] SwiftUI helps you build great looking apps across all Apple platforms,
[10:12] with the power of Swift and surprisingly little code.
[10:16] You can bring even better experiences to everyone on any Apple device,
[10:20] using just the tools SwiftUI provides.
[10:24] There are three types of SwiftUI views you can create for your apps on visionOS.
[10:29] The first type is window,
[10:30] which presents your content inside a flat panel
[10:33] and is similar to how you'd build windows for iOS and iPadOS devices.
[10:38] Next is volume, which is the three dimensional analog of a window
[10:43] and provides a volumetric canvas for your spatial content.
[10:46] These are bounded spaces, and content outside the volume won't be rendered.
[10:53] The final type of view is an Immersive Space.
[10:56] These are unbounded spaces can't be presented with or without pass through,
[11:00] and let you completely surround your audience with content.
[11:03] Only one Immersive Space can be active at any time.
[11:09] Another useful framework for games is SharePlay,
[11:12] which is Apple's high level API for building shared experiences across Apple devices.
[11:18] SharePlay helps multiple people share activities like viewing a movie,
[11:23] listening to music, playing a game,
[11:25] or sketching ideas on a whiteboard while they're in a FaceTime call
[11:28] or Messages conversation.
[11:32] Games like Defenderella use SharePlay to enable multiplayer
[11:35] and co-op gameplay with nearby players.
[11:38] New and visionOS 26 people can easily share windows with others nearby,
[11:42] allowing you to build games that people can experience in the same space.
[11:49] Next, I'll talk about one of the two options you have for rendering content
[11:53] on visionOS RealityKit.
[11:56] Alongside Apple's scene authoring tool Reality Composer Pro,
[12:00] RealityKit provides many APIs that are common
[12:02] to game development realistic rendering, physics simulations, spatialized,
[12:07] audio playback, and more.
[12:11] So what is RealityKit? It's Apple's modern framework
[12:14] for creating high performance 3D and spatial games.
[12:17] It provides the core technology to render, animate and simulate your content,
[12:22] making it look and feel physically present in the player space.
[12:26] RealityKit is designed to handle the complex work for you, like realistic rendering,
[12:31] physics and audio so you can focus on creating a great game.
[12:36] Your same RealityKit code can run on just about any Apple device,
[12:40] making it easy to port your games to new platforms.
[12:45] When you create content for RealityKit apps.
[12:48] Use USD files to author spatial assets.
[12:51] USD stands for Universal Scene Description
[12:55] and is both a set of open source tools and a file format.
[12:59] USD can contain, can contain, can contain data for meshes, materials, and animations,
[13:06] and serves a similar function as other formats you might be familiar with, like FBX
[13:10] or OBJ.
[13:13] USD was originally developed by Pixar
[13:16] and is becoming widely adopted thanks
[13:17] to the support of companies like Apple and Nvidia.
[13:20] Pixar developed USD to enable collaboration on complex scenes worked on by large
[13:25] and growing teams.
[13:29] But how do you use USD to build your games?
[13:32] That's where Reality Composer Pro comes
[13:34] in. Reality Composer Pro is Apple's scene authoring tool
[13:39] for apps built with RealityKit.
[13:41] It's included with Xcode and enables you to build scenes using USD assets.
[13:47] Here's a screen capture of an open scene in Reality Composer Pro.
[13:51] If you've used other scene authoring tools or game engine applications,
[13:55] you'll notice a familiar UI.
[13:58] On the left is a scene hierarchy where you can organize entities, materials,
[14:02] and references to other scenes.
[14:06] In the middle is the viewport.
[14:08] The viewport renders your scene just as you'll see it on device,
[14:13] and on the right is the Inspector.
[14:15] And here's where you'll view and edit the properties of the current selected object.
[14:22] USD references can be used in the same way as prefabs in other engines like unity.
[14:29] In this screenshot, you can see a scene open with a reference
[14:32] to an asset called Toy Biplane.
[14:34] When the source asset updates,
[14:36] that change propagates to any scene with the USD reference to that asset.
[14:39] And this way you can build up complexity in your scenes layer by layer,
[14:43] adding particle effects or custom components.
[14:48] Timeline in Reality Composer Pro is a no code solution for sequencing actions
[14:52] and behaviors in your scene.
[14:54] Many of the events in this intro sequence in Petite Asteroids
[14:57] were configured by a designer in Timeline.
[15:04] Shader Graph in Reality Composer Pro enables advanced graphics effects
[15:09] for Petite Asteroids. We created these drop shadows
[15:12] on an otherwise unlit material using Shader Graph,
[15:15] as well as the squash and stretch effect on the character as she jumps.
[15:22] You can learn how we used RealityKit, Reality Composer Pro,
[15:25] and other native frameworks like SwiftUI
[15:27] to build Petite Asteroids by downloading the project from the Apple Developer
[15:31] website. This is a complete vertical slice of a platformer game on visionOS,
[15:36] and we made the full source code available as inspiration
[15:39] and reference for your own RealityKit projects.
[15:45] Let me mention one more framework that is built on top of Apple
[15:47] technologies like RealityKit and SharePlay TabletopKit.
[15:53] TabletopKit makes it easy to create multiplayer tabletop experiences
[15:57] with RealityKit by providing streamlined APIs for setting up multiplayer experiences,
[16:02] especially those inspired by classic board games or tabletop RPGs.
[16:08] To get started building with TabletopKit,
[16:10] check out the sample project Creating Tabletop Games available
[16:14] from the Apple Developer website.
[16:20] So that's a look at building with RealityKit and its powerful authoring tools.
[16:24] Now I'll explain the other path.
[16:27] Taking full control of the render loop with Metal and Compositor Services.
[16:33] Metal is a modern, tightly integrated graphics
[16:36] and compute API coupled with a powerful shading language designed
[16:39] so you can take full advantage of Apple silicon.
[16:43] Compositor Services lets you render to a CompositorLayer using Metal APIs.
[16:48] Compositor Services then combines or composites those layers into the final image.
[16:55] If you've used Unity or Unreal,
[16:58] these engines are already bringing their technology to Vision Pro
[17:00] using Compositor Services.
[17:02] In fact, Metal and Compositor Services is the recommended path
[17:05] for bringing your own custom game engines to Vision Pro.
[17:10] When rendering with Compositor Services, you'll use a dedicated full space.
[17:15] This means players will be focused only on your game, and other
[17:18] apps will be placed in the background.
[17:22] This highlights the fundamental choice between these two paths.
[17:25] When you build with RealityKit,
[17:27] you get a rich feature set for game development like physics simulations,
[17:31] skeleton based animations, and custom rendering with Shader Graph.
[17:36] When you choose Metal in Compositor Services,
[17:39] you are in complete control of the renderer.
[17:42] This means you'll build these systems yourself, tailored exactly to your games needs.
[17:46] But that doesn't mean you're starting from scratch.
[17:49] For example, ARKit, another native framework,
[17:53] provides data about a person's real world environment,
[17:56] and it pairs perfectly with apps built using Compositor Services.
[18:01] ARKit lets you bring a person's real world into your app by providing APIs
[18:05] for reconstructing a virtual mesh of the real world or tracking body movement.
[18:11] The recording on the right is from an iPad app using ARKit Scene Understanding
[18:14] to allow the digital bug to hide behind a real world tree.
[18:20] ARKit uses advanced hardware sensors to in combination with software algorithms
[18:24] to detect surfaces in the real world.
[18:28] With the observed data generated by these sensors,
[18:30] a mesh of the real world is object is reconstructed at runtime.
[18:36] For apps presented with passthrough,
[18:38] this reconstructed mesh will appear to exist in the real world.
[18:42] You can use this information in your apps to create incredibly realistic experiences.
[18:49] Now I'll show how to build a space with Metal in Compositor Services.
[18:54] To the right is an example
[18:55] of how you can initialize a simple render loop using Compositor Services.
[18:59] And on the left is an abstract diagram of that same construction.
[19:05] Start by defining an Immersive Space for your app.
[19:09] All scenes rendered with Compositor Services will require a dedicated
[19:12] Immersive Space.
[19:15] Then create a CompositorLayer with a configuration object.
[19:19] This is the layer where your app will render content directly using Metal.
[19:26] Inside the render callback for your CompositorLayer, create a new thread.
[19:30] Your render thread. This is the core render loop
[19:33] for your very own game engine using Metal.
[19:36] In this case, we use a separate function to keep our code organized,
[19:40] but the code on the right is available in a sample on the developer website
[19:45] for a working demonstration.
[19:46] Check out the sample project rendering hover effects
[19:49] in Metal Immersive Space.
[19:51] This sample not only showcases how you can build a simple render loop,
[19:54] but also how to work with privacy constraints to enable gaze
[19:57] based hover effects for objects in your scene.
[20:03] Now let's talk about how many of you are already developing your games that is,
[20:09] using existing third party game engines.
[20:13] Unity, unreal, and Godot are each viable tools for bringing your games to Vision Pro.
[20:20] These engines bring familiar workflows to Vision Pro development,
[20:23] although the extensive extent of features possible in each engine varies.
[20:29] D-Day. The camera soldier uses unity
[20:32] and Poly Spatial to power this Emmy Award finalist documentary.
[20:36] This experience blends stereo video with interactive scenes to enable viewers
[20:40] to have a hands on experience with historical events.
[20:46] So let's talk about how to target visionOS with unity.
[20:49] Unity is an easy choice for many developers when starting their projects.
[20:53] Because of the wide variety of platforms unity can target, including visionOS.
[20:58] From the start, unity has powered many of the immersive experiences you've seen
[21:01] on Vision Pro, so let's take a high level look at how you can do the same.
[21:07] When building games with unity,
[21:09] you have the option of configuring your app to run in one of several
[21:12] modes that can be selected in your project's player settings.
[21:15] The first mode uses Metal and Compositor Services to render content.
[21:21] This mode, like all apps rendered with Compositor Services,
[21:24] renders its content in a dedicated full space.
[21:29] These apps can exist with or without passthrough.
[21:33] To enable passthrough, set the immersion mode to mixed or automatic.
[21:37] Set your camera to have a solid color background
[21:39] and make sure the alpha channel for the solid color has a value of zero.
[21:45] The next mode uses RealityKit to render content
[21:48] and is available to developers with a Poly Spatial license.
[21:52] Because Poly Spatial apps use RealityKit to render content,
[21:56] these apps can also exist
[21:57] in the shared space where your players can see them running
[21:59] alongside other apps they may have open.
[22:03] These. These apps can also exist in volumetric windows,
[22:07] a type of window that is otherwise only available with RealityKit APIs.
[22:13] The materials you create inside unity are converted automatically by Poly Spatial
[22:18] so that they can be rendered by RealityKit.
[22:22] When you build a material in unity using Unity's Shader Graph tool,
[22:27] that Shader Graph is automatically converted through material Ex.
[22:32] Material ex is an open standard for defining the look of 3D assets.
[22:36] Because both unity and RealityKit understand the shared language.
[22:41] Your Shader Graph concepts and nodes can be translated
[22:44] and converted into a native RealityKit material,
[22:47] ready to be rendered in your visionOS app.
[22:52] Another mode is Hybrid,
[22:54] which allows developers to switch at runtime between RealityKit rendering
[22:57] with Poly Spatial and Metal rendering with Compositor Services.
[23:01] For example, you can present part of your app
[23:04] in a volumetric window rendered with RealityKit,
[23:06] then open up a full space rendered with Metal and Compositor Services,
[23:10] all powered by unity.
[23:14] Before I leave the topic of unity,
[23:15] I want to mention one more aspect of unity development for for Apple platforms.
[23:20] Unity plugins that enable native Apple code to run in your unity app.
[23:25] As Alan mentioned earlier,
[23:27] a select set of these frameworks are available to include as a plugin
[23:30] in your unity project.
[23:33] The Game Controller framework, for example,
[23:35] enable support for classic Bluetooth gamepads.
[23:39] And just last week, we released an update that expanded support
[23:42] for spatial game controllers like the Sony PlayStation VR2 Sense
[23:46] controllers that can be a native that can be enabled natively in your unity game.
[23:53] Integrating these plugins
[23:54] into your project has a few extra steps you may not be used to.
[23:57] Rather than being distributed through Unity's Asset store,
[24:00] these plugins are distributed as Xcode projects that can be built on your Mac.
[24:04] Check out the Quickstart guide in the repo for more information.
[24:08] These plugins exist in a public repository on GitHub,
[24:10] and we welcome your feedback about feature requests or bugs.
[24:16] Next, Unreal Engine is another pathway to bringing your games to Vision Pro.
[24:22] Unreal Engine is known for its high fidelity graphics and Triple-A tools
[24:25] and can target a wide, wide range of platforms, including visionOS.
[24:31] Glassbreakers Champions
[24:32] of Moss is a cross-platform multiplayer game developed by
[24:35] PolyArc using Unreal Engine.
[24:38] Glassbreakers is expected on Apple Arcade November 13th.
[24:43] Many of the tools and workflows you're familiar with can be brought
[24:46] to your Vision Pro projects.
[24:49] Unreal engine enables immersive games using Metal and Compositor Services.
[24:55] These apps can be presented with or without passthrough,
[24:58] and you can learn more about how to configure Unreal Engine by
[25:00] visiting their official documentation.
[25:04] Additionally, much of the source code for Unreal Engine is available to developers,
[25:08] and it is even possible to modify the engine to expand functionality.
[25:12] This enables advanced DIY implementations for native platforms, including visionOS.
[25:19] Finally, I'll mention Godot engine and what is possible today,
[25:24] because a lot may have changed since you last took a look.
[25:28] Godot is a fan favorite for many developers because the Godot project is free
[25:33] and open source. This means you have direct access
[25:36] to the source code without restriction,
[25:38] and development on the core engine can happen broadly and rapidly
[25:41] based on developer engagement.
[25:45] Earlier this year, the Godot community graciously accepted a contribution
[25:48] from Apple that enables visionOS as a target platform.
[25:52] This contribution enables only windowed experiences,
[25:54] meaning you can present your Godot apps and games in a flat screen on visionOS.
[26:00] If you're interested in using Godot to build games for visionOS,
[26:03] I encourage you to follow updates on the official Godot repository on GitHub
[26:07] to see the latest contributions from the community, including from Apple.
[26:14] So I just went over a lot.
[26:15] So let's recap the paths available to you to bring a game to visionOS.
[26:20] The journey can begin with compatibility,
[26:23] where your existing iPadOS
[26:24] and iOS games find a new home on a stunning personal big screen.
[26:31] For a deeper spatial experience.
[26:33] You can build with our native frameworks.
[26:36] Here you make a key architectural choice.
[26:39] Use the rich built in features of RealityKit,
[26:42] or take absolute control of the renderer with Metal and Compositor Services.
[26:47] And of course, you can leverage your existing skills with familiar game engines.
[26:52] Powerful tools from engines like from like engines like unity,
[26:56] unreal and Godot allow you to bring incredible content
[27:00] to visionOS using workflows you may already know.
[27:06] And I want to leave you with one more piece of advice.
[27:09] Find us on the developer forums.
[27:11] Apple engineers, including myself,
[27:13] hang out on the forums answering questions about APIs and bugs.
[27:17] So please reach out to us during development with any questions you might have.
[27:21] And with that, I'll hand it over to Mike. Thank you.

## Code

Not available on page
