---
source_url: "https://developer.apple.com/videos/play/wwdc2025/290/"
video_id: "wwdc2025-290"
title: "Set the scene with SwiftUI in visionOS"
year: 2025
fetched_at: "2026-06-17T14:41:45+00:00"
---

# Set the scene with SwiftUI in visionOS

## Title

Set the scene with SwiftUI in visionOS

## Description

Discover exciting new APIs to enhance windows, volumes, and immersive spaces in your visionOS app. Fine tune the behavior of your scenes when relaunched or locked in place. Make volumes adapt to their surroundings with clipping margins and snapping. Stream immersive content from Mac to Vision Pro. Elevate your existing UIKit-based apps with volumes and immersive spaces.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/290/4/fb07fe18-8745-4cfd-8448-1879b8f207dc/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 131 | [Open](https://developer.apple.com/videos/play/wwdc2025/290/?time=0) |
| 2:11 | Launching and locking | 131 | 495 | [Open](https://developer.apple.com/videos/play/wwdc2025/290/?time=131) |
| 8:15 | Volumetric enhancements | 495 | 958 | [Open](https://developer.apple.com/videos/play/wwdc2025/290/?time=495) |
| 15:58 | Immersive space | 958 | 1336 | [Open](https://developer.apple.com/videos/play/wwdc2025/290/?time=958) |
| 22:16 | Scene bridging | 1336 | 1441 | [Open](https://developer.apple.com/videos/play/wwdc2025/290/?time=1336) |
| 24:01 | Next steps | 1441 | 1491 | [Open](https://developer.apple.com/videos/play/wwdc2025/290/?time=1441) |

## Resources

- [Adopting best practices for persistent UI](https://developer.apple.com/documentation/visionOS/adopting-best-practices-for-scene-restoration)
- [Tracking accessories in volumetric windows](https://developer.apple.com/documentation/ARKit/tracking-accessories-in-volumetric-windows)
- [Petite Asteroids: Building a volumetric visionOS game](https://developer.apple.com/documentation/visionOS/petite-asteroids-building-a-volumetric-visionos-game)
- [Canyon Crosser: Building a volumetric hike-planning app](https://developer.apple.com/documentation/visionOS/canyon-crosser-building-a-volumetric-hike-planning-app)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/290/4/fb07fe18-8745-4cfd-8448-1879b8f207dc/downloads/wwdc2025-290_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/290/4/fb07fe18-8745-4cfd-8448-1879b8f207dc/downloads/wwdc2025-290_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [Better together: SwiftUI and RealityKit](https://developer.apple.com/videos/play/wwdc2025/274)
- **WWDC25**: [What’s new in Metal rendering for immersive apps](https://developer.apple.com/videos/play/wwdc2025/294)
- **WWDC25**: [What’s new in widgets](https://developer.apple.com/videos/play/wwdc2025/278)

## Summary

### 0:00 - Introduction

In visionOS 26 you can use new APIs for scenes — windows, volumes, and immersive spaces — enabling you to create more dynamic and interactive apps. New features include life cycle APIs, volumetric enhancements, 'RemoteImmersiveSpace' for previewing on Apple Vision Pro, and scene-bridging APIs for UIKit apps.

### 2:11 - Launching and locking

The new APIs in visionOS 26 help you manage app launch and scene restoration, and enable you to create more immersive experiences. People can now lock windows, volumes, and widgets to specific rooms, allowing virtual content to persist in their physical surroundings. The system automatically restores locked windows when someone returns to the associated room, but you can disable restoration for transient elements like welcome screens or context-dependent UI by using the 'restorationBehavior(.disabled)' modifier. You can also customize the app's launch behavior, dynamically choosing which window to display based on app state with the 'defaultLaunchBehavior' modifier. Unique windows, which cannot be duplicated, are now supported via the Window API to prevent the duplication of important interfaces like game windows or video calls.

### 8:15 - Volumetric enhancements

There are now several key enhancements for volumes. You can utilize the 'SurfaceSnappingInfo' API to monitor when windows and volumes snap to physical surfaces, such as walls and tables. This feature allows for more immersive experiences because you can adjust the scene based on the snapping state, like hiding platforms or adjusting props. ARKit can provide details about the snapped surface to your app, with user permission. The update also expands presentation capabilities, enabling them to originate from various sources within volumes, ornaments, and RealityKit, with special visual treatments to ensure they remain visible behind 3D content. Customize the visual treatment by using the 'presentationBreakthroughEffect' modifier. Additionally, using the new Clipping Margins API, render non-interactive content outside the scene bounds of volumes, enhancing visual effects like waterfalls or clouds, while ensuring the main content remains focused and unobstructed. Read the 'windowClippingMargins' environment variable to see if the system has granted the margins.

### 15:58 - Immersive space

You can now respond to a world recentering event, allowing people to recalibrate the app's experience around them. Use the 'onWorldRecent' view modifier to listen for this event, and recompute and store positions based on the new coordinate system. visionOS 26 also provides new customizations for immersion styles. The progressive immersion style now includes portrait aspect ratio, enabling vertical experiences and enhancing comfort during high-motion content. The mixed immersion style now allows content to blend seamlessly with system environments, creating more immersive scenarios. Use the 'immersiveEnvironmentBehavior' scene modifier with the 'coexist' behavior to enable this blending. Now, you can now bring your apps to macOS and preview scenes directly as immersive spaces on Apple Vision Pro using 'RemoteImmersiveSpaces'. This feature enables faster iteration and collaboration. Use 'CompositorLayer' to render content with Metal on your Mac, and display it on your Apple Vision Pro. The introduction of the 'CompositorContent' builder type means you can use the full power of SwiftUI with 'CompositorLayer', making it easier to create and manage immersive experiences, both remote and local, and access environment variables, add modifiers, and use state variables.

### 22:16 - Scene bridging

Scene Bridging in visionOS 26 enables you to add SwiftUI volumes and immersive spaces to existing UIKit apps. By extending 'UIHostingSceneDelegate', you can create SwiftUI scenes and request them using 'UISceneSessionActivationRequest', enabling apps like Safari to implement Spatial Browsing and other apps to leverage new visionOS capabilities.

### 24:01 - Next steps

The example app enables people to create scenes that lock in place, snap to surfaces, and open remotely from a Mac. Look at your own apps and ensure they take full advantage of these new capabilities.

## Transcript

[00:07] Hi, I’m Miguel, an engineer on the SwiftUI team.
[00:11] In this video, we’ll cover some of the incredible new capabilities
[00:14] added to scenes in visionOS 26.
[00:17] And perhaps we’ll learn how to stage some of our own.
[00:21] visionOS has three scene types: windows, volumes, and immersive spaces.
[00:28] Apps can combine these together to create unique and exciting experiences.
[00:33] Today, we’ll see new APIs that apply to all three types,
[00:38] and some that are more focused on volumes and immersive spaces.
[00:42] My friends Maks, Amanda, and Trevor
[00:44] are working on some exciting improvements to BOTanist,
[00:47] a game about helping a robot grow beautiful plants in a floating garden.
[00:53] As for me, I’ve been working on my own app, building scenes and decor
[00:58] to help our robot friends bring Shakespeare’s characters to life
[01:02] and take on the world of acting.
[01:07] When opening my app, I’m greeted with a stage selection screen.
[01:10] Let's create a new one.
[01:14] Now I can set the scene by moving the BOTanist
[01:18] all around the stage.
[01:21] With this, I can have a robot friend reenact my favorite plays
[01:26] like Robo and Juliet.
[01:30] Let’s see how I can improve my app with the new scene APIs
[01:33] of visionOS 26.
[01:37] First, we’ll take a look at new lifecycle APIs
[01:40] to define behaviors when launching and locking windows to rooms.
[01:45] Second, I’ll introduce new volumetric enhancements
[01:49] that adapt to people's surroundings.
[01:52] Next, I’ll add a RemoteImmersiveSpace
[01:55] to preview my scene on Apple Vision Pro from a macOS app.
[02:00] Then, for existing UIKit apps,
[02:03] we’ll wrap up by adding these amazing volumetric and immersive experiences
[02:07] with the new scene bridging APIs.
[02:11] So let’s get started with launching and locking.
[02:15] visionOS 26 brings over some macOS lifecycle APIs
[02:19] that will come in quite handy.
[02:21] We’ll cover APIs to manage scene restoration and app launch
[02:25] as well as an API to create unique windows.
[02:29] In visionOS 26, people can now persist windows, volumes,
[02:34] and even the new widgets by locking them to particular rooms
[02:37] in their physical surroundings.
[02:40] This helps virtual content feel more present in their space.
[02:44] These locked windows are tied to the room they were used in.
[02:48] Come back to that room at a later time, and the windows spring back to life.
[02:54] Scene restoration with locking is awesome.
[02:56] I can keep all my windows around and get back to them whenever I want.
[03:02] In general, people will expect to be able to lock
[03:05] all their windows in place, and for the system to restore them.
[03:09] So, prefer restoration for most scenes.
[03:13] The system will do this for you automatically.
[03:16] However, for some windows, it might not make sense
[03:19] to persist them this way.
[03:22] Consider disabling scene restoration
[03:24] for transient elements like a welcome screen,
[03:27] context-dependent UI like a tools window tied to a specific app state,
[03:32] or completed one-time actions like a login prompt.
[03:37] I added an immersive mode to my app so people can fully appreciate
[03:41] our favorite robot in action.
[03:43] The toolbar detaches into a separate tools window in front of them,
[03:47] giving easy access to the stage controls while immersed.
[03:52] Note that immersive spaces are not restored.
[03:55] So, when coming back to this room,
[03:58] the immersive space will not be brought back.
[04:02] However, if someone had locked the tools window in their space,
[04:06] it would show up all alone with nothing to modify.
[04:11] I can avoid this unexpected state
[04:13] by adding the restorationBehavior(.disabled) modifier
[04:16] to my WindowGroup
[04:18] to explicitly opt the tools window out of restoration and locking in place.
[04:24] Now, when coming back to this room at a later time,
[04:27] the extra window does not come back.
[04:30] Launching the app shows the first window for a fresh start.
[04:36] In UIKit, you can disable restoration for your UI scenes
[04:40] using the new destructionConditions API with a .systemDisconnection property.
[04:45] Check out the documentation to learn more.
[04:48] In some cases, your app might benefit from dynamically changing
[04:52] which scene to start with.
[04:55] For example, I want to add a welcome window on the app’s first launch
[04:59] to greet people before the stage selection.
[05:03] To customize which window to display on launch
[05:05] based on my app state, I can use the defaultLaunchBehavior modifier.
[05:11] Here, I’ll prioritize the welcome window by marking it as presented
[05:16] if it's the first time launching the app.
[05:19] I can toggle off this value once that window appears,
[05:22] as I won’t need to show the window anymore.
[05:26] Note that the role of the chosen launch window
[05:28] must match the preferred default scene session role property
[05:32] in the Application Scene Manifest of your Info.plist.
[05:37] This means if I set my default scene session role to Window,
[05:41] only regular window scenes will be considered by the system
[05:44] during app launch.
[05:47] In that case, volumes will be ignored,
[05:49] even if I try to prioritize them with defaultLaunchBehavior.
[05:53] So be sure to match your desired scene with that session role.
[05:59] The defaultLaunchBehavior modifier has one additional trick up its sleeve
[06:02] that may be useful for us.
[06:05] I talked about how I don’t want the tools panel to return
[06:08] when I come back to a room,
[06:10] and how I could use restorationBehavior to fix that.
[06:13] I've got a similar problem here.
[06:15] Currently, if I dismiss the immersive space
[06:18] by pressing the crown and close the Tools window,
[06:23] I’ll find this window coming back when launching the app again.
[06:27] This leaves us in that same unexpected state
[06:30] that restoration would have.
[06:32] Instead, I want to resume the app from a safe state
[06:36] by starting with a stage creation window.
[06:39] I can do this by adding the defaultLaunchBehavior(.suppressed) modifier
[06:44] to my tools window.
[06:46] This tells the system not to bring this window back
[06:49] when relaunching the app from the Home view.
[06:54] In general, you should prefer
[06:56] the .suppressed defaultLaunchBehavior on secondary scenes
[07:00] to avoid getting people stuck in an unexpected state.
[07:04] In UIKit, you can achieve the same behavior
[07:07] by adding the userInitiatedDismissal option
[07:10] to your UIScene's destructionConditions.
[07:14] visionOS 26 also adds support for making unique windows.
[07:18] These are windows that cannot be duplicated.
[07:21] Only one unique instance can exist at a time.
[07:25] Just like on the Mac, you declare them using the Window API
[07:28] instead of WindowGroup.
[07:31] Use these to prevent duplication of important interfaces,
[07:34] like a game window or a video call.
[07:38] Or use them to provide supplemental functionality
[07:41] that doesn’t require more than one instance.
[07:46] I don’t need more than one instance of the welcome window.
[07:49] So I’ll replace it with a unique Window.
[07:53] However, I’ll keep the main stage volume as a WindowGroup
[07:58] to allow creating multiple stages simultaneously.
[08:02] Amazing.
[08:03] My app's lifecycle is better than ever.
[08:06] We customized which windows should show out
[08:07] when locking in place and during app launch.
[08:10] And we made sure to keep our windows unique
[08:12] when it made sense.
[08:15] There’s a slew of new enhancements to volumes in visionOS 26
[08:19] that can help take your volumes to even greater depths.
[08:24] I’ll talk about the new surface snapping feature,
[08:26] advancements to presentations, and the Clipping Margins API.
[08:32] Let's dive right in.
[08:34] New in visionOS 26, people can snap windows and volumes
[08:38] to their physical environment.
[08:40] They can do so by gently moving the window close to the surface.
[08:45] For restorable windows, this is what locks them in place for persistence.
[08:50] People can snap the back of windows to vertical surfaces like a wall.
[08:55] They can also snap the bottom of volumes to horizontal surfaces,
[08:59] like the floor or a table.
[09:02] And widgets, which are new in visionOS 26, can be snapped to either kind.
[09:09] Learn more about adding widgets to your visionOS app
[09:12] with “What’s new in widgets.”
[09:15] For windows and volumes, you can even get information
[09:18] about the snapping event.
[09:21] With my app, I can snap the volume to a table
[09:23] and have it anchored horizontally.
[09:26] This is a start.
[09:28] However, I’d like to make the stage feel more present in my space.
[09:32] I want to have the robot stand directly on the table
[09:35] when the volume is snapped to it.
[09:38] We can get some information about the snapping state
[09:40] using the new SurfaceSnappingInfo API.
[09:44] The API gives us a simple isSnapped property
[09:47] to determine the general snapping status of our window.
[09:52] For more advanced use cases, we can get the ARKit classification
[09:55] of the snapped surface.
[09:57] Note that this level of detail requires user permission.
[10:01] I'll show you how.
[10:04] To enable detailed snapped surface information,
[10:07] I first need to set
[10:08] the 'Application Wants Detailed Surface Info' key to YES,
[10:13] as well as the 'Privacy World-Sensing Usage-Description'
[10:17] with a description to display when asking for permission.
[10:21] These two keys can be set in the app's Info.plist.
[10:26] Once that’s done, I can jump into the code.
[10:29] Here, I get the surfaceSnappingInfo from the environment.
[10:34] In the onChange, I check if the scene is currently snapped.
[10:38] And I check if I’m authorized to access the classification of the snapping surface.
[10:44] Checking the authorizationStatus will automatically ask the person
[10:48] for permission if needed.
[10:51] Now, when snapped to a table,
[10:54] I want to hide the platform under the stage.
[10:56] I’m using a state variable to keep track of this.
[11:01] With these changes, I can snap my volume to a table and the robot can act
[11:05] its heart out in my own environment.
[11:07] Awesome!
[11:10] I’ve also made it so that walking around
[11:12] the table hides the walls that are in my way,
[11:15] so I can always see into my volume.
[11:19] I did this by reacting to changes in point of view of the scene
[11:22] using the onVolumeViewpointChange modifier.
[11:26] Check out how Owen added it to BOTanist
[11:28] in “Dive deep into volumes and immersive spaces”
[11:31] from WWDC24 to learn more.
[11:36] I also want people to be able to place new props all around the stage.
[11:40] I can add a popover in my volume's toolbar with different props to add.
[11:45] Awesome! I can finally recreate The Tragedy of King Gear.
[11:51] Previously, presentations were only supported in Windows.
[11:55] With visionOS 2.4, support for nested presentations was added,
[11:59] allowing for things like popovers presented from sheets
[12:02] or context menus presented from ornaments.
[12:06] Now, with visionOS 26, presentations gained a whole new set of sources.
[12:12] You are free to present from within volumes,
[12:15] ornaments of volumes, attachments to RealityViews,
[12:19] or directly in RealityKit using the PresentationComponent.
[12:24] To learn more about using presentations
[12:25] in RealityKit with attachments and the PresentationComponent,
[12:30] see “Better Together: SwiftUI and RealityKit.”
[12:34] This isn't limited to a small subset.
[12:37] All presentation types are available, that is menus, tooltips,
[12:41] popovers, sheets, alerts, and confirmation dialogs.
[12:47] Check out the documentation to learn
[12:48] how to create these presentations with SwiftUI.
[12:52] These presentations all have special visual treatments
[12:55] to keep them visible when occluded by 3D content.
[13:00] By default, the presentation will subtly blend in with the occluding content.
[13:07] However, this can be customized
[13:09] to prominently break through or hide behind the occluding content.
[13:14] Use the subtle, prominent, or none options to customize this.
[13:20] These options can be applied
[13:22] to presentations using the presentationBreakthroughEffect modifier.
[13:27] For elements other than presentations, you can achieve the same effect
[13:31] with a breakthroughEffect modifier.
[13:34] With presentations, I can now add custom UI anywhere I want.
[13:37] Let's try to add some more.
[13:41] I added another popover menu to change the stage decor.
[13:45] With this, I can transport our robot friend away
[13:48] from the old theater and onto a tropical island.
[13:51] Perfect for The Tempest!
[13:55] This set has a lot of potential.
[13:57] However, I think it could use some more pizzazz.
[14:00] How about a waterfall?
[14:02] Oh, and some thunderous clouds.
[14:05] Still, I want to make sure that these don’t crowd
[14:08] the center of the action.
[14:10] I can use the new Clipping Margins for this.
[14:14] With Volumes, the new preferredWindowClippingMargins API
[14:17] lets you render content outside of your scene bounds.
[14:22] This content is not interactive.
[14:25] Thus, you should use it for visual flourish only.
[14:29] Note that these bounds may not be granted by the system.
[14:33] To account for this, read the granted margins
[14:36] with the windowClippingMargins environment variable.
[14:39] Let's see it in action.
[14:41] I can specify my desired clipping margins with the preferredWindowClippingMargins API.
[14:47] Here, I want margins at the bottom.
[14:50] I’m making sure to convert my maxWaterfallHeight,
[14:53] which is in meters, into points by multiplying
[14:57] with the pointsPerMeter factor I got from PhysicalMetric.
[15:03] I then read the granted margins with the windowClippingMargins
[15:06] environment variable.
[15:09] With this, I can scale my waterfall to render within the margins.
[15:14] I’m taking the minimum of the margins and the waterfall height
[15:17] to be sure we always render the entire waterfall model,
[15:21] regardless of what was granted.
[15:24] And there we go.
[15:25] That looks much better.
[15:27] The clouds add a nice stormy ambiance,
[15:30] and the waterfall renders below the base plate
[15:33] without shifting the content up,
[15:35] keeping our focus on the island and its robot.
[15:39] I hope the BOTanist is freshly oiled.
[15:43] And with that, our latest theatrical production
[15:45] feels more real than ever.
[15:47] With surface snapping and clipping margins,
[15:49] the content adapts to our physical space.
[15:52] And with presentations, I can create powerful interfaces
[15:55] to craft the perfect scene.
[15:59] Now, let’s see what I can do to improve the immersive experience of my app.
[16:07] Immersive spaces bring your spatial experiences all around you.
[16:11] And visionOS 26 brings in some great new ways
[16:14] to do even more with immersive spaces.
[16:17] I'll introduce a world recentering event, new capabilities with immersion styles,
[16:23] remote immersive space on macOS,
[16:25] and advances to Compositor-based immersive spaces for rendering with Metal.
[16:31] When navigating in their space, people can long press the digital crown
[16:34] to recenter the app’s experience around them.
[16:38] If your app uses ARKit data, this can invalidate positions
[16:42] you might have stored for later use.
[16:45] You can listen to the world recentering event
[16:47] with the new onWorldRecenter view modifier to be alerted about this.
[16:53] This is quite useful to recompute and store
[16:55] positions based on the new coordinate system.
[16:59] visionOS 26 also comes with some new customizations
[17:02] to the different immersion styles available to immersive spaces.
[17:08] The progressive immersion style
[17:09] is a great way to partially present an immersive space
[17:12] while keeping people grounded in the real world.
[17:16] The immersive content is presented inside a portal that can be resized by turning
[17:21] the digital crown.
[17:23] This range of immersion can be customized in the progressive immersion style.
[17:29] In visionOS 26 you can also customize the aspect ratio of this portal.
[17:35] You can use the existing landscape aspect ratio
[17:38] or the new portrait aspect ratio.
[17:41] Consider using the portrait aspect ratio for vertical experiences
[17:45] such as when bringing your iPhone games to Apple Vision Pro
[17:49] or for experiences that contain a high degree of motion,
[17:53] as having stable surroundings
[17:54] in the periphery can help people feel more comfortable.
[17:59] You can specify this aspect ratio with a parameter to the progressive style,
[18:03] as you might with the immersion range.
[18:06] In addition to the progressive style, there’s also new customization
[18:10] for immersive spaces in the mixed immersion style.
[18:14] When setting the immersion style to mixed,
[18:16] the immersive space’s content blends in with people’s surroundings.
[18:21] This is the default style in my app.
[18:25] In visionOS 26, immersive space content can blend in with system environments too.
[18:31] This means I can watch my robot’s latest production
[18:34] while on the moon.
[18:39] Use the immersiveEnvironmentBehavior scene modifier
[18:42] with the coexist behavior to allow this.
[18:46] Do this if your mixed immersive space does not require
[18:48] users to be aware of their real world surroundings.
[18:52] I love the props I've added to my app,
[18:55] but I just know people will want to bring in their own models
[18:58] when creating new scenes.
[18:59] They might create these models in their favorite macOS apps.
[19:04] To support using these models directly from their Mac,
[19:07] I brought my app to macOS with the same stage creation capabilities.
[19:13] For faster iteration,
[19:14] wouldn’t it be cool if people could preview their scenes as an immersive space
[19:17] directly without transferring their stage from macOS to visionOS?
[19:23] visionOS 26 and macOS Tahoe add RemoteImmersiveSpaces
[19:27] to help me do just that.
[19:29] With remote immersive spaces,
[19:31] you can use CompositorLayer to render content with Metal
[19:35] using app code and resources from your Mac
[19:40] and display it as an immersive experience on your Vision Pro.
[19:44] Let’s see it work in action in my app.
[19:48] On my Mac app, I built a new immersive space using Metal
[19:52] and added a “Preview in Vision Pro“ button.
[19:55] Clicking on this asks me to select a target Vision Pro device.
[20:01] Over on my Vision Pro, I’ll accept the connection request.
[20:06] And just like that, my ImmersiSpace opens up
[20:09] and I can see the new props I’ve added in my robot’s latest show.
[20:15] I did this by adding a RemoteImmersiveSpace scene
[20:18] containing my CompositorLayer.
[20:20] This will be presented on visionOS, whereas the rest of my scenes,
[20:25] like my main stage, will still present directly on the Mac.
[20:30] To learn more in adapting your CompositorLayer
[20:33] and ARKitSession to a remote Vision Pro device,
[20:36] check out “What’s new in Metal rendering for immersive apps.”
[20:41] Using CompositorLayer in my remote immersive space
[20:44] gives me a lot of power to create immersive experiences with Metal.
[20:48] However, CompositorLayer is not a View, and so it cannot be used in contexts
[20:54] that require Views, like my ImmersiveContent.
[20:58] So far, this has meant environment variables
[21:00] and View modifiers were not available to CompositorLayer.
[21:05] visionOS 26 adds a new CompositorContent builder type,
[21:08] which lets you use the full power of SwiftUI with CompositorLayer.
[21:14] You can now access environment variables, add modifiers,
[21:17] or use state variables just as you can with SwiftUI views.
[21:23] CompositorContent brings over
[21:24] a whole lot of useful environment variables
[21:27] like scenePhase and openWindow,
[21:30] and some modifiers like onImmersionChange and onWorldRecenter.
[21:36] All of these make CompositorLayer much more powerful to use
[21:40] in both remote immersive spaces, and regular ones
[21:43] running directly on visionOS.
[21:47] Upgrading my app to use CompositorContent has been a great way
[21:50] to revisit some of the Immersive Space modifiers that are available to me
[21:55] and to see how they can be applied to my app.
[21:59] So that’s what’s new with immersive spaces.
[22:01] We've got a world recentering event,
[22:03] new customizations for the immersion styles,
[22:05] immersive spaces from the Mac with RemoteImmersiveSpace,
[22:09] and CompositorContent.
[22:12] My app is looking amazing with all these capabilities.
[22:16] In fact, I think I want to add some of these cool volumetric
[22:19] experiences to more of my apps.
[22:23] However, some of my apps were built with UIKit,
[22:27] and UIKit doesn’t support volumes and immersive spaces.
[22:31] But now, it does with scene bridging.
[22:36] Scene bridging lets you take existing UIKit apps
[22:39] into the next dimension by adding SwiftUI volumes
[22:43] and immersive spaces.
[22:46] Consider Safari.
[22:47] It uses SwiftUI views, but is built with the UIKit lifecycle.
[22:52] Safari is making great use of scene bridging for their new Spatial Browsing feature.
[22:57] Let's see how we can do this too.
[23:01] To bridge a SwiftUI scene into my UIKit app,
[23:04] I start by creating a class type that extends from UIHostingSceneDelegate.
[23:10] With this type, I can declare my SwiftUI scenes
[23:13] in the rootScene property using the familiar scene body syntax.
[23:20] I can now request this scene as I would any other UIKit scene
[23:23] by creating a UISceneSessionActivationRequest.
[23:28] In this case, I pass in my hosting delegate class,
[23:31] which declares my scenes, and the ID of the scene I’d like to open.
[23:37] All that’s left to do is to send this request with activateSceneSession.
[23:43] You can also respond to external events by setting your hosting delegate class
[23:48] in configurationForConnecting.
[23:51] This API also comes with a matching AppKit API
[23:54] to bridge SwiftUI scenes into your existing macOS AppKit apps.
[24:00] My app is now taking full advantage of the new capabilities of visionOS 26,
[24:05] like locking in place, snapping to surfaces,
[24:08] and opening remotely from a Mac.
[24:10] I'm excited to show it off to my friends.
[24:14] Now, take a look at your apps.
[24:17] Audit your scenes and make sure they
[24:19] take full advantage of locking in place and restoration.
[24:23] Adapt your scenes to people’s surroundings with snapping and clipping margins.
[24:28] And immerse your macOS app's content
[24:31] on Vision Pro with remote immersive spaces.
[24:36] The curtain falls, but in our app, the show goes on, one scene at a time.
[24:41] Thanks for watching.

## Code

### 4:10 - Disabling restoration

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=250)

```swift
// Disabling restoration

WindowGroup("Tools", id: "tools") {
    ToolsView()
}
.restorationBehavior(.disabled)
```

### 4:36 - Disabling restoration in UIKit

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=276)

```swift
// Disabling restoration

windowScene.destructionConditions = [
    .systemDisconnection
]
```

### 5:02 - Specifying launch window

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=302)

```swift
// Specifying launch window

@AppStorage("isFirstLaunch") private var isFirstLaunch = true

var body: some Scene {
    WindowGroup("Stage Selection", id: "selection") {
        SelectionView()
    }

    WindowGroup("Welcome", id: "welcome") {
        WelcomeView()
            .onAppear {
                isFirstLaunch = false
            }
    }
    .defaultLaunchBehavior(isFirstLaunch ? .presented : .automatic)

    // ...
}
```

### 6:39 - "suppressed" behavior

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=399)

```swift
// "suppressed" behavior

WindowGroup("Tools", id: "tools") {
    ToolsView()
}
.restorationBehavior(.disabled)
.defaultLaunchBehavior(.suppressed)
```

### 7:44 - Unique window

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=464)

```swift
// Unique window

@AppStorage("isFirstLaunch") private var isFirstLaunch = true

var body: some Scene {
    // ...

    Window("Welcome", id: "welcome") {
        WelcomeView()
            .onAppear {
                isFirstLaunch = false
            }
    }
    .defaultLaunchBehavior(isFirstLaunch ? .presented : .automatic)

    WindowGroup("Main Stage", id: "main") {
        StageView()
    }

    // ...
}
```

### 10:24 - Surface snapping

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=624)

```swift
// Surface snapping

@Environment(\.surfaceSnappingInfo) private var snappingInfo
@State private var hidePlatform = false

var body: some View { 
    RealityView { /* ... */ }
    .onChange(of: snappingInfo) {
        if snappingInfo.isSnapped &&
            SurfaceSnappingInfo.authorizationStatus == .authorized
        {
            switch snappingInfo.classification {
                case .table:
                    hidePlatform = true
                default:
                    hidePlatform = false
            }
        }
    }
}
```

### 14:41 - Clipping margins

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=881)

```swift
// Clipping margins

@Environment(\.windowClippingMargins) private var windowMargins
@PhysicalMetric(from: .meters) private var pointsPerMeter = 1

var body: some View {
    RealityView { content in
        // ...
        waterfall = createWaterfallEntity()
        content.add(waterfall)
    } update: { content in
        waterfall.scale.y = Float(min(
            windowMargins.bottom / pointsPerMeter,
            maxWaterfallHeight))
        // ...
    }
    .preferredWindowClippingMargins(.bottom, maxWaterfallHeight * pointsPerMeter)
}
```

### 16:44 - World recenter

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=1004)

```swift
// World recenter

var body: some View {
    RealityView { content in
        // ...
    }
    .onWorldRecenter {
        recomputePositions()
    }
}
```

### 17:58 - Progressive immersion style

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=1078)

```swift
// Progressive immersion style

@State private var selectedStyle: ImmersionStyle = .progressive

var body: some Scene {
    ImmersiveSpace(id: "space") {
        ImmersiveView()
    }
    .immersionStyle(
        selection: $selectedStyle,
        in: .progressive(aspectRatio: .portrait))
}
```

### 18:37 - Mixed immersion style

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=1117)

```swift
// Mixed immersion style

@State private var selectedStyle: ImmersionStyle = .progressive

var body: some Scene {
    ImmersiveSpace(id: "space") {
        ImmersiveView()
    }
    .immersionStyle(selection: $selectedStyle, in: .mixed)
    .immersiveEnvironmentBehavior(.coexist)
}
```

### 20:14 - Remote immersive space

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=1214)

```swift
// Remote immersive space

// Presented on visionOS
RemoteImmersiveSpace(id: "preview-space") {
    CompositorLayer(configuration: config) { /* ... */ }
}

// Presented on macOS
WindowGroup("Main Stage", id: "main") {
    StageView()
}
```

### 20:48 - 'CompositorLayer' is a 'CompositorContent'

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=1248)

```swift
// 'CompositorLayer' is a 'CompositorContent'

struct ImmersiveContent: CompositorContent {
    @Environment(\.scenePhase) private var scenePhase

    var body: some CompositorContent {
        CompositorLayer { renderer in
            // ...
        }
        .onImmersionChange { oldImmersion, newImmersion in
            // ...
        }
    }
}
```

### 23:00 - Scene bridging

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/290/?time=1380)

```swift
// Scene bridging

import UIKit
import SwiftUI

// Declare the scenes
class MyHostingSceneDelegate: NSObject, UIHostingSceneDelegate {
    static var rootScene: some Scene {
        WindowGroup(id: "my-volume") {
            ContentView()
        }
        .windowStyle(.volumetric)
    }
}

// Create a request for the scene
let requestWithId = UISceneSessionActivationRequest(
    hostingDelegateClass: MyHostingSceneDelegate.self, id: "my-volume")!

// Send a request
UIApplication.shared.activateSceneSession(for: requestWithId)
```
