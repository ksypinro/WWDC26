---
source_url: "https://developer.apple.com/videos/play/wwdc2025/296/"
video_id: "wwdc2025-296"
title: "Support immersive video playback in visionOS apps"
year: 2025
fetched_at: "2026-06-17T14:42:06+00:00"
---

# Support immersive video playback in visionOS apps

## Title

Support immersive video playback in visionOS apps

## Description

Discover how to play immersive videos in visionOS apps. We'll cover various immersive rendering modes, review the frameworks that support them, and walk through how to render immersive video in your app. To get the most out of this video, we recommend first watching “Explore video experiences for visionOS” from WWDC25.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/296/4/5953ed86-1de9-408e-9d39-2efe18da426b/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 84 | [Open](https://developer.apple.com/videos/play/wwdc2025/296/?time=0) |
| 1:24 | Video profiles supported in visionOS 26 | 84 | 189 | [Open](https://developer.apple.com/videos/play/wwdc2025/296/?time=84) |
| 3:09 | Immersive video playback in Quick Look | 189 | 265 | [Open](https://developer.apple.com/videos/play/wwdc2025/296/?time=189) |
| 4:25 | Immersive video playback with AVKit | 265 | 551 | [Open](https://developer.apple.com/videos/play/wwdc2025/296/?time=265) |
| 9:11 | Comfort mitigation detection | 551 | 591 | [Open](https://developer.apple.com/videos/play/wwdc2025/296/?time=551) |
| 9:51 | Custom playback in RealityKit | 591 | 708 | [Open](https://developer.apple.com/videos/play/wwdc2025/296/?time=591) |
| 11:48 | Progressive immersion mode in RealityKit | 708 | 992 | [Open](https://developer.apple.com/videos/play/wwdc2025/296/?time=708) |
| 16:32 | Spatial video rendering with RealityKit | 992 | 1276 | [Open](https://developer.apple.com/videos/play/wwdc2025/296/?time=992) |
| 21:16 | Comfort mitigation detection in RealityKit | 1276 | 1377 | [Open](https://developer.apple.com/videos/play/wwdc2025/296/?time=1276) |
| 22:57 | RealityKit content integration with SwiftUI | 1377 | 1532 | [Open](https://developer.apple.com/videos/play/wwdc2025/296/?time=1377) |

## Resources

- [HTTP Live Streaming Examples](https://developer.apple.com/streaming/examples/)
- [Playing immersive media with RealityKit](https://developer.apple.com/documentation/visionOS/playing-immersive-media-with-realitykit)
- [Playing immersive media with AVKit](https://developer.apple.com/documentation/AVKit/playing-immersive-media-with-avkit)
- [RealityKit](https://developer.apple.com/documentation/RealityKit)
- [AVFoundation](https://developer.apple.com/documentation/AVFoundation)
- [AVKit](https://developer.apple.com/documentation/AVKit)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/296/4/5953ed86-1de9-408e-9d39-2efe18da426b/downloads/wwdc2025-296_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/296/4/5953ed86-1de9-408e-9d39-2efe18da426b/downloads/wwdc2025-296_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [Explore video experiences for visionOS](https://developer.apple.com/videos/play/wwdc2025/304)
- **WWDC25**: [Learn about Apple Immersive Video technologies](https://developer.apple.com/videos/play/wwdc2025/403)
- **WWDC25**: [Learn about the Apple Projected Media Profile](https://developer.apple.com/videos/play/wwdc2025/297)
- **WWDC25**: [What’s new for the spatial web](https://developer.apple.com/videos/play/wwdc2025/237)
- **WWDC24**: [Dive deep into volumes and immersive spaces](https://developer.apple.com/videos/play/wwdc2024/10153)
- **WWDC23**: [Enhance your spatial computing app with RealityKit](https://developer.apple.com/videos/play/wwdc2023/10081)

## Summary

### 0:00 - Introduction

This video covers new APIs in AVKit and Quick Look for immersive video playback, and details customizing immersive playback experiences with RealityKit.

### 1:24 - Video profiles supported in visionOS 26

visionOS 26 introduces new video profiles such as APMP for 180, 360, and Wide FOV videos, and Apple Immersive Video for the ultimate immersive experience. You can utilize Quick Look, AVKit, or RealityKit for playback in the app.

### 3:09 - Immersive video playback in Quick Look

Quick Look in visionOS 26 offers two APIs: PreviewApplication for out-of-process media presentation and QLPreviewController for in-app media previews. Both APIs are updated to support spatial photos videos, Apple Immersive Video, and Apple Projected Media Profile. Apps already using Quick Look APIs will automatically support these new immersive media profiles.

### 4:25 - Immersive video playback with AVKit

AVKit introduces 'AVExperienceController,' offering two main experiences: Expanded and Immersive. Now, you can configure the Expanded experience for immersive playback, with an option to disable automatic transitions. This allows for a 'portal treatment' of immersive content when detected. You can explicitly transition into the Immersive experience using the new Immersive experience API, which provides a configuration API to define the placement of immersive video playback. 'AVExperienceController' handles animations and transitions between experiences. The controller's Delegate Protocol is essential to monitor transition and presentation state changes, ensuring your apps adapt appropriately to different content types and user interactions.

### 9:11 - Comfort mitigation detection

visionOS 26 introduces comfort mitigation detection for immersive videos in Quick Look and AVKit. The system automatically reduces immersion levels during high-motion playback of Apple Projected Media Profile content to prevent viewer discomfort, with customizations available in the Settings app.

### 9:51 - Custom playback in RealityKit

RealityKit is the go-to framework for custom immersive video playback in visionOS, especially for games and apps with unique UIs. In visionOS 26, RealityKit's VideoPlayerComponent supports native playback of immersive videos including 180, 360, and Wide FOV formats, as well as Apple Immersive Video and spatial video rendering just like the Photos app. This component automatically handles mesh updates and animations, making it ideal for creating dynamic immersive video experiences.

### 11:48 - Progressive immersion mode in RealityKit

n visionOS 26, 'VideoPlayerComponent' supports three immersive modes for Apple Projected Media Profile and Apple Immersive Video: portal, progressive, and full. Portal mode presents the video in a portal. Progressive mode, new in visionOS 26, allows users to adjust immersion using the digital crown and is preferred for comfort and flexibility. It is equivalent to full immersion at 100%. To configure playback, set the 'desiredImmersiveViewingMode'. For progressive mode, use an 'ImmersiveSpace' with a progressive 'ImmersionStyle', and match the mode with the style. Immersive viewing mode events signal when to toggle UI visibility during transitions.

### 16:32 - Spatial video rendering with RealityKit

RealityKit now natively supports spatial videos, enabling immersive rendering with full spatial styling. You can configure spatial styling using the 'desiredSpatialVideoMode' property on 'VideoPlayerComponent'. Setting this property to '.spatial' opts in to spatial styling, allowing for rendering in either '.portal' or '.full' ImmersiveViewingModes. The '.full' mode is always used for immersive spatial videos, which render at a fixed size based on the content's field-of-view. The default mode, '.screen', renders spatial videos in traditional stereo on a screen mesh. You can subscribe to the 'SpatialVideoModeDidChange' event to monitor updates to the 'spatialVideoMode' property. To create a spatial video portal, set 'desiredSpatialVideoMode' to '.spatial' and 'desiredImmersiveViewingMode' to '.portal'. For immersive spatial video rendering, use the '.full' mode with a mixed immersion style and the 'coexist' option for 'immersiveEnvironmentBehavior'.

### 21:16 - Comfort mitigation detection in RealityKit

RealityKit automatically detects high motion in Apple Projected Media Profile videos and applies comfort mitigation. Your app is notified of these adjustments via the 'VideoComfortMitigationDidOccur' event. Progressive rendering is required for the 'reducedImmersion' mitigation, and portal rendering doesn't need them because it's already comfortable for most content. The 'ContentTypeDidChange' event helps you adapt to different video types and their specific viewing mode and mitigation requirements.

### 22:57 - RealityKit content integration with SwiftUI

When integrating RealityKit's VideoPlayerComponent with SwiftUI, ensure uniform scaling of the video entity's X and Y axes to maintain aspect ratio, especially in portal mode. Use 'GeometryReader3D' to scale the video based on the available window size to prevent clipping. Custom UI on the same plane as the video mesh has undefined sorting behavior. To resolve sorting issues with custom UI on the same plane, add a 'ModelSortGroupComponent' with a 'planarUIPlacement' category.

## Transcript

[00:07] Hi!
[00:08] I'm Jamal, and I’m a media applications engineer in the AVKit team.
[00:13] And I’m Michael, a software engineer on the visionOS Spatial Media team.
[00:18] One of my favorite things to do on visionOS is watch videos
[00:22] in a way that is unique to the platform.
[00:24] In visionOS 2, that includes amazing experiences like docked playback
[00:30] and spatial videos.
[00:32] On visionOS 26, we’ve expanded all your favorite media frameworks,
[00:36] such as Quick Look, AVKit, and RealityKit,
[00:39] to support more immersive media profiles, and to help you create a great,
[00:43] immersive video playback experience in visionOS.
[00:47] Today, Jamal and I will share
[00:49] how to support this immersive video playback in your application.
[00:53] Take it away, Jamal.
[00:55] Thanks, Michael.
[00:56] First, I’ll briefly review the different types of video profiles.
[01:00] Then, I will go over how Quick Look,
[01:03] and new APIs in AVKit support immersive media playback.
[01:07] Finally, Michael will go over how applications
[01:10] can customize immersive playback experiences with RealityKit.
[01:14] By the end of this video, you will learn everything you need to know,
[01:19] to support and create an immersive video playback experience,
[01:22] in your visionOS application.
[01:24] I’ll start by reviewing the different types of video profiles
[01:27] supported in visionOS 26.
[01:30] In visionOS 1,
[01:31] 2D and 3D video were the main way of offering video playback in applications.
[01:37] Spatial media enabled people to shoot compelling stereo content
[01:41] and enjoy their creation in an immersive way.
[01:43] visionOS 26, now includes Apple Projected Media Profile or APMP,
[01:49] for 180, 360, and wide field-of-view videos.
[01:53] And for the ultimate immersive experience, there is Apple Immersive Video.
[01:57] Each of these profiles are unique in their own way.
[02:00] If you're unfamiliar with the terms,
[02:02] the “Explore video experiences for visionOS” session, will have you covered.
[02:07] There are many ways to support all the video profiles I just listed.
[02:11] For this, choosing the right technology for your application,
[02:15] is important for offering an exceptional immersive experience.
[02:20] Quick Look, is an ideal framework for quickly presenting any kind of media,
[02:25] including immersive media.
[02:27] AVKit, provides a familiar and consistent video experience on every platform,
[02:32] while offering enhanced controls for the playback experience.
[02:36] RealityKit, is designed for applications
[02:39] that demand a one-of-a-kind immersive playback experience,
[02:42] like those found in video game environments.
[02:45] Lastly, if you are looking for immersive playback support in a browser.
[02:49] Check out our session “What's new for spatial web”,
[02:52] for a more detailed explanation about immersive playback for web content.
[02:58] Next, I’ll review the tools available for Quick Look and AVKit in visionOS 26,
[03:03] so you can go ahead and get started
[03:06] creating your immersive video playback application
[03:09] Quick Look offers two APIs for quickly displaying and previewing media in apps.
[03:15] There’s PreviewApplication,
[03:17] an API that enables an out-of-process window for media presentation.
[03:22] And QLPreviewController, an API for previewing media within an app’s window
[03:27] or in a modal presentation style.
[03:29] in visionOS 26,
[03:31] QLPreviewController, has been enhanced to support spatial photos and videos.
[03:36] Alongside this, PreviewApplication now supports Apple Immersive Video,
[03:41] and Apple Projected Media Profile,
[03:43] including 180, 360, and wide field-of-view videos.
[03:48] QLPreviewController and PreviewApplication
[03:51] can manage the presentation and transitions of new video profiles.
[03:56] They also adapt their preview with the appropriate video styling.
[04:00] In visionOS 26, all applications already implementing Quick Look APIs,
[04:05] will automatically support immersive media profiles.
[04:09] To learn more about how to implement the PreviewApplication
[04:12] or QLPreviewController APIs,
[04:15] refer to our videos “Discover Quick Look for spatial computing” from WWDC23
[04:20] and “What’s new in Quick Look for visionOS” from WWDC24
[04:25] Next, I’ll go over new AVKit APIs,
[04:28] which we introduced to fully support immersive video playback.
[04:32] In visionOS 26, The AVExperienceController API
[04:36] is leveraged to achieve transitions into a new immersive experience.
[04:41] There are various options to achieve transitioning
[04:44] into an immersive experience with AVExperienceController.
[04:48] The first option being, with Expanded.
[04:51] The Expanded experience allows AVPlayerViewController
[04:54] to consume the entire UI window Scene,
[04:56] And now in visionOS 26,
[04:58] Expanded is configurable to achieve immersive video playback.
[05:03] New in the Expanded configuration,
[05:05] the AutomaticTransitionToImmersive property
[05:08] is used to determine if automatic transitions
[05:10] to an immersive experience should be initiated.
[05:14] The AutomaticTransitionToImmersive property can be set
[05:18] to a value of either default for when the system’s default behavior is preferred
[05:22] or none for when no automatic transitions are desired.
[05:27] Setting none as the value
[05:28] for the Automatic Transition To Immersive property
[05:31] property gives the AVPlayerViewController
[05:33] a portal treatment for immersive content when detected.
[05:36] While keeping AVExperienceController in the Expanded experience.
[05:40] Here is an example for disabling automatic transitions to an immersive experience,
[05:45] for when portal treatment for immersive content is desired.
[05:50] I’ll first create an AVPlayerViewController and set it up
[05:53] with the immersive media content.
[05:55] Then, I will add to its experienceController the recommended set,
[06:00] which includes the appropriate experiences for the platform,
[06:03] while ensuring Expanded, and Immersive is part of it.
[06:07] Given that the AutomaticTransitionToImmersive property
[06:10] is initially default,
[06:12] I will now need to specify the value of the property to be .none.
[06:16] Assuming that AVPlayerViewController
[06:18] is already in the applications view hierarchy,
[06:21] I'm ready to transition the AVExperienceController
[06:24] into the Expanded experience.
[06:26] With the new Immersive API, as part of the Experiences in AVExperienceController,
[06:31] it is possible to transitions explicitly into this experience,
[06:36] rather than just relying on an automatic trigger.
[06:39] Just like its done for Expanded.
[06:42] The Immersive experience API comes with a new configuration API,
[06:46] that allows apps to define the placement
[06:49] of where immersive video playback should be experienced.
[06:53] This code snippet demonstrates
[06:55] how to use the Immersive experience with the Configuration API.
[06:59] Assuming that the AVPlayerViewController has not been added to the view hierarchy.
[07:03] You will need to specify this through the Configuration API.
[07:07] Do this by accessing the Experience Controller Configuration,
[07:11] and provide the placement value with the .over function
[07:14] for your preferred window UI Scene.
[07:16] Once defined,
[07:17] AVExperienceController is ready to transition into an Immersive experience.
[07:22] If the AVPlayerViewController is already contained in the view hierarchy,
[07:26] AVExperienceController will assume that the window scene where it is contained,
[07:30] is the desired placement scene.
[07:33] And that's how applications
[07:34] are able to transition into an Immersive experience with AVKit.
[07:38] When transitioning in and out of the Immersive experience,
[07:41] AVExperienceController handles the animations
[07:44] and transitions between experiences.
[07:47] These transitions are initiated at any moment,
[07:50] either by the user, the application logic, or by the system.
[07:56] Therefore, when using AVExperienceController
[07:59] it is important to understand any transition or presentation state changes,
[08:03] this will give you the flexibility
[08:05] to appropriately handle your application active state.
[08:08] For this, AVExperienceController’s Delegate Protocol is the solution.
[08:14] The protocol has 3 delegate methods:
[08:17] didChangeAvailableExperiences,
[08:19] which notifies when the possible available experiences have changed.
[08:24] prepareForTransitionUsing,
[08:26] which notifies when AVExperienceController is about to transition,
[08:30] enabling your app to prepare for the new state one last time.
[08:35] and didChangeTransitionContext,
[08:37] which notifies when the transition into the new experience has finalized.
[08:42] Immersive as an experience, is dependent on the type of content provided.
[08:47] Use the didChangeAvailableExperiences method,
[08:49] to determine whether an immersive experience
[08:51] is available for the current content type.
[08:54] For example, if 2D media content is provided to the AVPlayerViewController,
[08:59] the Immersive experience will not be available.
[09:02] To learn more about how to use AVExperienceController
[09:05] and its delegate methods,
[09:07] check out the “Playing immersive media with AVKit“ sample code.
[09:11] Additional to the new APIs for immersive video playback,
[09:15] Quick Look and AVKit now support comfort mitigation detection in visionOS 26.
[09:22] Immersive videos can exhibit substantial camera motion,
[09:26] which could lead to viewers discomfort.
[09:28] To address the issue,
[09:30] motion detection is now supported for Apple Projected Media Profile content.
[09:35] Now, QuickLook and AVKit, detect high motion during playback
[09:40] and automatically reduce immersion level.
[09:43] The viewer can adjust the options in the Settings app,
[09:46] allowing for Quick Look and AVKit to behave exactly how the viewer wants.
[09:51] For most immersive video playback experiences,
[09:54] Quick Look and AVKit are great!
[09:56] For a more custom immersive experience,
[09:59] RealityKit is the ideal choice,
[10:01] and I’ll let Michael tell you why.
[10:02] Thanks, Jamal.
[10:04] And I agree RealityKit is a great framework for custom video playback,
[10:09] like including video in an immersive game,
[10:12] or rendering video with a custom user interface.
[10:15] And in visionOS 26, RealityKit supports native playback of immersive videos.
[10:23] In this section, I’ll review a new progressive immersive mode for 180,
[10:28] 360 and wide field-of-view videos, and Apple Immersive Video,
[10:33] And spatial video rendering with full spatial styling,
[10:37] just like the Photos app.
[10:39] I’ll also demonstrate how to detect when video comfort mitigations are applied.
[10:45] And finally, I’ll share some tips
[10:47] about using RealityKit for video playback in a SwiftUI scene.
[10:52] VideoPlayerComponent is a powerful API for rendering videos in RealityKit.
[10:58] When attached to a RealityKit entity,
[11:01] it creates its own mesh and material,
[11:04] based on the current video in the AVPlayer, and properties on the component.
[11:09] This makes VideoPlayerComponent ideal
[11:12] for rendering videos with immersive viewing modes,
[11:16] because mesh updates and animations are handled automatically,
[11:21] like in this example of video docking
[11:23] from the Destination Video project on developer.apple.com.
[11:28] Check out “Enhance your spatial computing app with RealityKit”
[11:32] for an introduction to VideoPlayerComponent.
[11:36] In visionOS 26,
[11:39] VideoPlayerComponent supports all of the same immersive video profiles
[11:44] that Quick Look and AVKit now support.
[11:48] I’ll start with Apple Projected Media Profile videos, and Apple Immersive Video.
[11:55] VideoPlayerComponent supports three immersive modes for these video profiles.
[12:01] Portal mode renders the video in a portal, for a windowed presentation.
[12:06] Progressive mode is new API
[12:09] that allows people to dial in their own immersion level using the digital crown,
[12:15] allowing them to stay connected to the world around them,
[12:18] while continuing to enjoy the video.
[12:21] And at 100% immersion,
[12:23] progressive mode is equivalent to the full immersive viewing mode.
[12:29] Starting with visionOS 26,
[12:32] progressive immersive viewing mode is preferred over full immersive viewing mode
[12:38] for Apple Projected Media Profile videos, and Apple Immersive Video,
[12:43] because of the additional flexibility it provides,
[12:47] and also to support comfort mitigation, which I’ll cover in more detail later.
[12:53] Here, I’ll make a view to render a 180-degree video in portal mode,
[12:58] and I’ll place it in a WindowGroup in the shared space.
[13:03] To configure portal playback,
[13:05] first, create an AVPlayerItem and AVPlayer,
[13:09] with either a local or HTTP Live Streaming URL.
[13:15] Then, initialize a VideoPlayerComponent with the player.
[13:19] Set the component’s desiredImmersiveViewingMode to portal,
[13:23] and attach the component to an entity.
[13:25] VideoPlayerComponent’s mesh has a 1 meter height by default.
[13:30] I scale the video to .4 meters, to fit inside the SwiftUI window scene.
[13:36] Finally, add the entity to the scene.
[13:39] To render this video in progressive mode instead,
[13:43] change the component’s desiredImmersiveViewingMode
[13:46] from portal to progressive.
[13:49] Since the component controls scale in progressive mode,
[13:52] scale operations have no effect.
[13:55] I’ll remove it to keep things clear.
[13:58] But updating the component to progressive is not enough,
[14:02] when rendering in a SwiftUI scene.
[14:05] To avoid clipping against window scene bounds when the mesh expands,
[14:10] I have to put the new ProgressiveVideoView in an ImmersiveSpace.
[14:15] And when rendering with progressive mode,
[14:17] that ImmersiveSpace must have a progressive immersion style.
[14:22] Here, the initial immersion level is 1:
[14:25] equivalent to full immersion.
[14:28] I chose a wide range of 10% to 100%,
[14:31] so people can dial their own immersion level.
[14:35] If I had included 0%, immersion could be dialed down until the content disappeared,
[14:41] which is not the behavior I want for my app.
[14:45] Both SwiftUI’s ImmersionStyle
[14:47] and the component’s immersive viewing mode are important for configuring playback.
[14:52] Always match desiredImmersiveViewingMode with ImmersionStyle,
[14:57] when rendering in a RealityView.
[15:00] For more information about Immersion Styles,
[15:03] check out the 2024 video “Dive deep into volumes and immersive spaces”
[15:09] To transition between portal and progressive modes,
[15:13] wait for the ImmersiveViewingModeDidChange event when switching SwiftUI scenes.
[15:20] ImmersiveViewingModeWillTransition and DidTransition events
[15:24] signal when to toggle UI visibility during animated transitions,
[15:28] to reduce motionand stereo conflicts.
[15:32] For examples of these events in action,
[15:35] look through the Playing immersive media with RealityKit sample code,
[15:40] on developer.apple.com.
[15:43] To review: for portal rendering for Apple Projected Media Profile videos,
[15:48] and Apple Immersive Video,
[15:51] set desiredImmersiveViewingMode to portal.
[15:54] Portals are typically in a SwiftUI WindowGroup in the shared space,
[15:59] but can also be exclusive in an immersive space with a mixed immersion style.
[16:05] For immersive rendering,
[16:07] set desiredImmersiveViewingMode to progressive,
[16:11] in an ImmersiveSpace with a progressive ImmersionStyle
[16:14] like my code earlier.
[16:16] To get preferred system behavior, don’t set desiredViewingMode.
[16:21] viewingMode will automatically be mono for monoscopic videos,
[16:26] and stereo for stereo videos such as stereo 180 and Apple Immersive video.
[16:32] Spatial videos are stereo videos that people like maybe you
[16:37] have already been capturing across the Apple ecosystem.
[16:41] They contain spatial metadata that enable more comfortable and immersive rendering.
[16:46] Just like Apple Projected Media Profile videos and Apple Immersive Video,
[16:52] spatial videos are now natively supported in RealityKit,
[16:56] and render with full spatial styling and immersive modes.
[17:01] Spatial styling for spatial videos is configured
[17:04] with the desiredSpatialVideoMode property on VideoPlayerComponent.
[17:10] Set this property to specify how a spatial video should be rendered.
[17:15] Read the get-only spatialVideoMode property
[17:18] to determine how a spatial video is being rendered.
[17:22] To opt in to spatial styling for spatial videos,
[17:26] set desiredSpatialVideoMode to .spatial.
[17:31] Spatial rendering supports both .portal and .full ImmersiveViewingModes.
[17:37] Unlike other immersive video types,
[17:40] spatial video immersive rendering
[17:42] is always configured with an immersive viewing mode of full.
[17:47] Immersive spatial videos render at a fixed size
[17:50] based on the field-of-view of the content.
[17:54] Set desiredSpatialVideoMode to .screen, the default value,
[17:58] to render spatial videos in traditional stereo on a screen mesh.
[18:03] SpatialVideoMode will not update
[18:06] unless the current video is a valid spatial video.
[18:10] As the name suggests, this mode only applies to spatial videos.
[18:15] Subscribe to the new VideoPlayerEvent:
[18:18] SpatialVideoModeDidChange, or directly observe the`spatialVideoMode` property,
[18:24] to determine if and when the spatialVideoMode property has updated,
[18:31] To render as patial video in portal mode,
[18:34] first create a VideoPlayerComponent with an AVPlayer that holds a spatial video.
[18:39] Set the desiredViewingMode to stereo.
[18:42] This is default for spatial videos, but I like to be explicit.
[18:47] Then set the desiredSpatialVideoMode to spatial,
[18:50] and choose portal as desiredImmersiveViewingMode.
[18:54] Like earlier, scale the video to fit inside the window.
[18:58] When in spatial mode, the video can be expanded
[19:02] by setting immersive viewing mode to full.
[19:06] I’ll also remove the scaling operation,
[19:08] since the component controls size during immersive presentation.
[19:13] Like in my earlier example,
[19:15] the view will need to be in an ImmersiveSpace to avoid clipping.
[19:19] But immersive spatial video rendering
[19:22] is not headlocked like other immersive video types,
[19:26] so I’ll need to set the entity’s position.
[19:29] I’ll choose a meter and a half above the floor, and a meter forward.
[19:34] But for a more robust solution,
[19:37] use a head anchor to initialize the entity with a position in front of the viewer.
[19:42] And finally,
[19:44] I’ll wrap this ImmersiveSpatialVideoView in an ImmersiveSpace.
[19:49] For spatial videos, use a mixed ImmersionStyle,
[19:52] to render immersive mode over passthrough.
[19:55] To allow spatial videos to also render in system environments,
[20:00] which is behavior I always want,
[20:02] use the new immersiveEnvironmentBehavior scene modifier with the coexist option.
[20:09] To review, spatial video portals
[20:12] are configured with a desiredSpatialVideoMode of spatial,
[20:16] and a desiredImmersiveViewingMode of portal, in either the shared space
[20:22] or an ImmersiveSpace with mixed ImmersionStyle.
[20:26] Viewing mode will default to stereo for spatial videos.
[20:31] Spatial video immersive mode is set with a desiredImmersiveViewingMode of full
[20:37] and an ImmersiveSpace with a mixed ImmersionStyle,
[20:40] to render over passthrough.
[20:43] To render as traditional stereo, without spatial styling,
[20:48] set desiredSpatialVideoMode to screen.
[20:52] Immersive viewing modes do not have an effect in this mode.
[20:57] Spatial videos can also render monoscopically
[21:01] with a desiredViewingMode of mono.
[21:04] In this mode, neither SpatialVideoMode nor ImmersiveViewingMode have an effect.
[21:10] These non-immersive modes are typically in a WindowGroup, in the shared space.
[21:16] Watching immersive videos is an incredibly, well, immersive experience.
[21:21] This means playback can be super sensitive to high motion in the video.
[21:26] So for Apple Projected Media Profile videos,
[21:30] RealityKit automatically performs comfort mitigations during playback,
[21:35] like Jamal described earlier for AVKit and Quick Look.
[21:40] The new VideoComfortMitigationDidOccur event
[21:43] signals when a comfort mitigation is applied by the system,
[21:47] in response to high motion in the video.
[21:50] No action is needed upon receiving this event,
[21:54] it’s simply a signal that a certain mitigation has been applied.
[21:59] The reducedImmersion mitigation is only available during progressive rendering
[22:05] That’s why it’s important to use a progressive immersive viewing mode
[22:10] and immersion style, instead of full, for Apple Projected Media Profile videos.
[22:16] During portal rendering, no mitigations occur,
[22:20] as portal playback is already comfortable for most content.
[22:24] The supported behaviors and rendering styles of a VideoPlayerComponent
[22:29] depend on the specific video profile being presented.
[22:34] Use the ContentTypeDidChange event
[22:37] to detect the kind of video in a VideoPlayerComponent,
[22:40] including new types like Apple Projected Media Profile videos.
[22:45] React whenever the video type changes:
[22:49] to understand what viewing modes are available,
[22:51] if comfort mitigation will be applied, or to update UI elements.
[22:57] When VideoPlayerComponent is combined with UI,
[23:00] or just presented in a SwiftUI scene,
[23:03] I have some tips for smooth integration between RealityKit content and SwiftUI.
[23:09] For example,
[23:11] managing the scale of a mesh is important for placing media alongside UI.
[23:17] In portal mode, the mesh size is reflected by the playerScreenSize property,
[23:23] in the entity’s local coordinate space.
[23:26] The portal mesh is always created with a height of 1 meter.
[23:31] When scaling a video entity,
[23:33] always scale X and Y uniformly, to maintain aspect ratio.
[23:38] If the window scene has a height smaller than 1 meter,
[23:42] the mesh will be clipped by the scene bounds,
[23:45] unless the entity is scaled down.
[23:48] To scale a video to fit inside the scene,
[23:52] set the scale based on window size available using GeometryReader3D
[23:58] Refer back to the sample project “Playing immersive media with RealityKit”
[24:03] on developer.apple.com
[24:05] for an example of scaling a video portal to fit a scene.
[24:11] And also, a note on sorting:
[24:13] custom UI on the same plane as the video mesh will have undefined sorting behavior.
[24:20] Add a ModelSortGroupComponent to the same entity the VideoPlayerComponent is on,
[24:25] and use a ModelSortGroup that specifies a planarUIPlacement category,
[24:31] to explicitly sort the entity against co-planar UI.
[24:36] Whether its QuickLook, AVKit or RealityKit,
[24:39] it’s up to you to choose which framework to use for immersive video playback,
[24:44] and you have the tools to build these incredible experiences into your app!
[24:50] Create new immersive experiences in your app
[24:52] by adding 360 APMP video to an immersive game,
[24:57] or streaming Apple Immersive Video or spatial video, among other use cases.
[25:03] To dig into the new APMP video types,
[25:05] watch the video “Learn about the Apple Projected Media Profile“
[25:09] And to dive deeper into Apple Immersive Video,
[25:13] check out the video “Learn about Apple Immersive Video technologies.“
[25:18] Now, go forth and create amazing immersive video experiences!

## Code

### 5:03 - AVExperienceController - AutomaticTransitionToImmersive

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=303)

```swift
struct ExpandedConfiguration {
    enum AutomaticTransitionToImmersive {
  		case `default`
  		case  none
    }
}
```

### 5:50 - Disable Automatic Transitions to immersive

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=350)

```swift
import AVKit

let controller = AVPlayerViewController()

let experienceController = controller.experienceController
experienceController.allowedExperiences = .recommended(including: [.expanded, .immersive])

experienceController.configuration.expanded.automaticTransitionToImmersive = .none

await experienceController.transition(to: .expanded)
```

### 6:26 - AVExperienceController - Immersive

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=386)

```swift
enum Experience {
    case immersive
}

struct Configuration {
		struct Placement {
			static var unspecified: Placement
			static func over(scene: UIScene) -> Placement
		}
}
```

### 6:53 - Transition to immersive

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=413)

```swift
import AVKit

let controller = AVPlayerViewController()

let experienceController = controller.experienceController
experienceController.allowedExperiences = .recommended(including: [.immersive])

let myScene = getMyPreferredWindowUIScene()
experienceController.configuration.placement = .over(scene: myScene)

await experienceController.transition(to: .immersive)
```

### 8:13 - AVExperienceController.Delegate

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=493)

```swift
func experienceController(_ controller: AVExperienceController, didChangeAvailableExperiences availableExperiences: AVExperienceController.Experiences)

func experienceController(_ controller: AVExperienceController, prepareForTransitionUsing context: AVExperienceController.TransitionContext) async

func experienceController(_ controller: AVExperienceController, didChangeTransitionContext context: AVExperienceController.TransitionContext)
```

### 12:52 - PortalVideoView

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=772)

```swift
@main
struct ImmersiveVideoApp: App {
    var body: some Scene {
        WindowGroup {
            PortalVideoView()
        }
    }
}
```

### 13:03 - Portal Rendering

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=783)

```swift
import AVFoundation
import RealityKit
import SwiftUI

struct PortalVideoView: View {
    var body: some View {
        RealityView { content in
            guard let url = URL(string: "https://cdn.example.com/My180.m3u8") else { return }
            let player = AVPlayer(playerItem: AVPlayerItem(url: url))
            let videoEntity = Entity()
            var videoPlayerComponent = VideoPlayerComponent(avPlayer: player)
            videoPlayerComponent.desiredImmersiveViewingMode = .portal
            videoEntity.components.set(videoPlayerComponent)
            videoEntity.scale *= 0.4
            content.add(videoEntity)
        }
    }
}
```

### 13:57 - Progressive Immersion Rendering

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=837)

```swift
import AVFoundation
import RealityKit
import SwiftUI

struct ProgressiveVideoView: View {
    var body: some View {
        RealityView { content in
            guard let url = URL(string: "https://cdn.example.com/My180.m3u8") else { return }
            let player = AVPlayer(playerItem: AVPlayerItem(url: url))
            let videoEntity = Entity()
            var videoPlayerComponent = VideoPlayerComponent(avPlayer: player)
            videoPlayerComponent.desiredImmersiveViewingMode = .progressive
            videoEntity.components.set(videoPlayerComponent)
            content.add(videoEntity)
        }
    }
}
```

### 14:20 - ProgressiveVideoView

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=860)

```swift
import AVFoundation
import RealityKit
import SwiftUI

@main
struct ImmersiveVideoApp: App {
    var body: some Scene {
        ImmersiveSpace {
            ProgressiveVideoView()
        }
				.immersionStyle(selection: .constant(.progressive(0.1...1, initialAmount: 1.0)), in: .progressive)    
    }
}
```

### 17:22 - SpatialVideoMode

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=1042)

```swift
if let vpc = components.get[VideoPlayerComponent.self] {
	vpc.desiredSpatialVideoMode = .spatial
}
```

### 18:32 - Spatial Video Portal Rendering

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=1112)

```swift
import AVFoundation
import RealityKit
import SwiftUI

struct PortalSpatialVideoView: View {
    var body: some View {
        RealityView { content in
            let url = Bundle.main.url(forResource: "MySpatialVideo", withExtension: "mov")!
            let player = AVPlayer(url: url)
            let videoEntity = Entity()
            var videoPlayerComponent = VideoPlayerComponent(avPlayer: player)
            videoPlayerComponent.desiredViewingMode = .stereo
            videoPlayerComponent.desiredSpatialVideoMode = .spatial
            videoPlayerComponent.desiredImmersiveViewingMode = .portal
            videoEntity.components.set(videoPlayerComponent)
            videoEntity.scale *= 0.4
            content.add(videoEntity)
        }
    }
}
```

### 19:02 - Spatial Video Immersive Rendering

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=1142)

```swift
import AVFoundation
import RealityKit
import SwiftUI

struct PortalSpatialVideoView: View {
    var body: some View {
        RealityView { content in
            let url = Bundle.main.url(forResource: "MySpatialVideo", withExtension: "mov")!
            let player = AVPlayer(url: url)
            let videoEntity = Entity()
            var videoPlayerComponent = VideoPlayerComponent(avPlayer: player)
            videoPlayerComponent.desiredViewingMode = .stereo
            videoPlayerComponent.desiredSpatialVideoMode = .spatial
            videoPlayerComponent.desiredImmersiveViewingMode = .full
            videoEntity.position = [0, 1.5, -1]
            videoEntity.components.set(videoPlayerComponent)
            content.add(videoEntity)
        }
    }
}
```

### 19:46 - ImmersiveSpatialVideoView

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=1186)

```swift
import AVFoundation
import RealityKit
import SwiftUI

@main
struct SpatialVideoApp: App {
    var body: some Scene {
        ImmersiveSpace {
            ContentSimpleView()
        }
        .immersionStyle(selection: .constant(.mixed), in: .mixed)
        .immersiveEnvironmentBehavior(.coexist)
    }
}
```

### 21:40 - Comfort Mitigation Event

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/296/?time=1300)

```swift
switch event.comfortMitigation {
case .reduceImmersion:
    // Default behavior
    break
case .play:
    // No action
    break
case .pause:
    // Show custom pause dialog
    break
}
```
