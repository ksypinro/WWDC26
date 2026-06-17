---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/217/"
video_id: "meet-with-apple-217"
title: "What’s new in interactive media for visionOS"
year: 2025
fetched_at: "2026-06-17T14:41:19+00:00"
---

# What’s new in interactive media for visionOS

## Title

What’s new in interactive media for visionOS

## Description

Discover the latest updates to visionOS 26 that can help you build stunning interactive moments for your apps, games, and experiences. This session was originally presented as part of the Meet with Apple activity “Create immersive media experiences for visionOS - Day 1.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/217/2/1a830746-c9b0-4bfa-a0ac-0f55e1cf5d86/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/217/2/1a830746-c9b0-4bfa-a0ac-0f55e1cf5d86/downloads/meet-with-apple-217_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/217/2/1a830746-c9b0-4bfa-a0ac-0f55e1cf5d86/downloads/meet-with-apple-217_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 1](https://developer.apple.com/videos/play/meet-with-apple/209)
- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:09] Thank you Tim.
[00:11] Hi everyone! My name is Adarsh Pavani.
[00:13] I'm a technology evangelist for Apple Vision Pro.
[00:17] You just learned how you can deliver an incredible cinematic
[00:20] experience using immersive media.
[00:24] But what if I tell you that you can go beyond the screen
[00:28] and add a deeper level of immersion,
[00:30] where your audience can even interact with the characters in your story?
[00:33] Well, you don't have to take my word for it.
[00:36] Here's Encounter Dinosaurs.
[00:40] That's a visionOS app,
[00:42] and it starts out with a magical interaction where a butterfly flies to you
[00:46] and lands on your finger as you extend your hand out.
[00:52] Then a portal to a prehistoric world opens up
[00:56] and the butterfly flies right into that world.
[01:06] But the real thrill of the experience begins when a lightning strikes.
[01:14] And there's an earth shattering thunder that fills up the space.
[01:19] The story then introduces Izzy, a curious yet friendly little baby dinosaur.
[01:25] And as you continue with the experience, you come across Raja, the Rajasaurus
[01:32] who comes out of the portal into your room
[01:37] and looks you in the eye.
[01:41] But be careful if you fiddle with him, he may even try to bite you.
[01:47] Oh,
[01:49] the last one especially was bone chilling.
[01:52] Well, luckily I have a full blown presentation to warm you up to the idea
[01:56] of bringing similar capabilities into your storytelling apps
[02:00] on Apple Vision Pro.
[02:03] this morning, I'll take you through some of the capabilities
[02:06] in our native tools and frameworks that act as fundamental building blocks
[02:10] for making a great interactive experience.
[02:14] In particular, I'll cover some of the latest features in SwiftUI, RealityKit,
[02:20] and ARKit.
[02:22] Broadly speaking, SwiftUI helps you create great 2D
[02:26] and 3D immersion spatial interfaces.
[02:30] RealityKit gives you the ability
[02:32] to add fully interactive 3D scenes that can blend
[02:35] with the real world surroundings,
[02:38] and ARKit helps you connect that content to the physical world.
[02:43] Together, these frameworks offer the best and the easiest ways to add immersion
[02:48] and interactivity to your experiences.
[02:50] Hey, but again, don't take my word for it.
[02:54] Just go to developer.apple.com
[02:56] and check out these amazing sample code projects.
[03:00] These samples show you how to utilize the various capabilities on visionOS,
[03:04] like how to playback immersive media, create custom environments,
[03:09] utilize custom hand gestures to interact with 3D content,
[03:13] build interactive games, and much more.
[03:18] In fact, there are samples that even demonstrate the capabilities
[03:20] in the latest release of visionOS visionOS 26.
[03:26] I want to talk about some of the newest and the coolest
[03:28] features, alongside showing some inspiring examples that will help
[03:33] you create amazing storytelling experiences with rich 3D content
[03:37] and engaging interactions.
[03:40] I'll start with a quick overview of immersion on visionOS.
[03:45] Then I'll go through some new capabilities in visionOS that can help
[03:48] you create more immersive spatial experiences and interfaces.
[03:54] I'll also show you how you can bring 3D content to life
[03:58] so that it blends seamlessly with the real world surroundings.
[04:02] I'll take you through different ways in which people can interact
[04:04] with 3D content. I'll cover how multiple people can enjoy an immersive
[04:09] experience together using SharePlay.
[04:13] And lastly, I'll go through some cool capabilities for creating
[04:16] spatial experiences for the web.
[04:20] Let's start with a quick overview of immersive scene types.
[04:24] visionOS experiences are made possible using windows volumes and Spaces,
[04:29] and visionOS 26 adds new capabilities to each of these scene types.
[04:35] I want to focus on Windows and Volumes first.
[04:39] When an app is launched on Vision Pro,
[04:41] it opens into a shared space where it exists side by side with other apps,
[04:47] and apps typically start out with a window or a volume,
[04:50] which help people stay grounded to their surroundings
[04:54] while maintaining consistent and familiar interaction patterns.
[04:57] Like these are all windowed apps
[05:02] with visionOS 26. People can log these windows
[05:05] and volumes to particular locations in their physical surroundings,
[05:09] and the device will remember these positions even after a reboot.
[05:14] Also, windows can be snapped to vertical surfaces,
[05:17] while volumes can be snapped to horizontal surfaces.
[05:21] One cool characteristic of volumes is that they can be looked at from any side,
[05:26] and you can even customize the content based on the direction
[05:29] from which a person is looking at your content. Like in this example,
[05:33] the sidewall fades away when the volume is looked at from the side.
[05:37] So imagine a 3D scene come to life on someone's coffee table,
[05:41] where your audience can explore
[05:43] and interact with your story from multiple angles
[05:46] while your content adapts to their point of view.
[05:50] So that was windows and volumes.
[05:52] Next, I want to talk about Spaces.
[05:55] To give you an idea of this scene type, I want to show you the mindfulness app.
[06:00] It's a meditative experience and Apple Vision Pro.
[06:04] When you use a space scene type like this.
[06:06] Your app is the only one running.
[06:08] It adds a deeper level of immersion by expanding into three dimensions
[06:12] and filling up the entirety of the room.
[06:16] And you have a lot of different ways to take advantage of this kind
[06:19] of immersion.
[06:21] You can use the mixed style immersion,
[06:23] where your app can blend 3D content with physical space.
[06:27] That way, your app can continue to keep people grounded to their surroundings
[06:30] while offering a deeper level of immersion.
[06:34] Or, you could use progressive immersion that lets people
[06:36] choose an immersion level that fits their experience the best,
[06:40] and they can change that immersion level by turning
[06:42] the Digital Crown on Apple Vision Pro.
[06:46] And there is also an option to completely immerse them using the full
[06:50] immersion.
[06:51] Now there are a couple of interesting additions to immersive spaces this year.
[06:56] Like previously, progressive immersion style was only supported
[07:00] in the landscape aspect ratio. Now.
[07:03] In addition to landscape aspect ratio,
[07:05] progressive immersion style also supports a portrait aspect ratio.
[07:10] This can work really well with your vertical screen content.
[07:13] For example, if you have an existing iPhone experience that showcases
[07:18] the characters from your stories, you can recompile it for visionOS
[07:22] while maintaining its original aspect ratio.
[07:26] The example here on screen is Petite Asteroids.
[07:30] It's a sample project that utilizes the portrait style aspect ratio
[07:33] to take advantage of its vertical design.
[07:36] Later this afternoon,
[07:37] my colleague Nathaniel will show an end to end workflow of how some
[07:41] of the features of this experience were built.
[07:45] Another great addition to visionOS 26 is your immersive space.
[07:49] Content can blend in with system environments.
[07:52] So now your audience can choose to interact with your story in any
[07:56] of the system environments. Like, for example, people can watch
[07:58] immersive content on the moon
[08:01] and yes, even on Jupiter's moon Amalthea,
[08:04] which is a new system environment in visionOS 26. By the way, isn't that cool?
[08:11] Together, these scene types, windows, volumes,
[08:14] and spaces offer a spectrum of immersion that you can utilize
[08:18] for telling great stories on visionOS.
[08:21] Here's one more example.
[08:24] This is the museum's app that takes advantage of all three scene types
[08:28] to show off historic art and sculpture.
[08:30] While it tells the story behind each of those artifacts through an audio tour.
[08:37] Next, I want to talk about how you can create spatial interfaces that work
[08:41] with these immersive scene types.
[08:45] A great starting point for creating immersive interfaces
[08:48] on visionOS is using SwiftUI.
[08:51] And if you're familiar with building 2D apps on SwiftUI,
[08:55] you can use the same APIs
[08:58] and create rich 3D layouts the same way you're used to.
[09:02] visionOS 26 gives you some new ways to build 3D experiences
[09:06] and make them even more immersive, like the SwiftUI layout tools
[09:10] and Viewmodifiers that you may already be familiar with.
[09:13] Have added first class 3D analogs to give your views, depth and a z position,
[09:18] along with some functionality to act on those.
[09:22] A couple that I like to highlight today are the depth,
[09:25] alignment and rotation 3D layout
[09:28] starting with depth alignment.
[09:30] It's an easy way to handle composition for common 3D layouts.
[09:36] For example, a front depth alignment is applied to the name card here
[09:40] to automatically place it in front of the volume containing the 3D model,
[09:45] so any text callouts in your experience can really remain visible.
[09:49] Very simple.
[09:52] Another addition is the rotation 3D layout modifier.
[09:55] Notice how the top airplane model makes way
[09:57] for the middle one to rotate comfortably.
[10:00] Another really smart feature in SwiftUI these kind of features
[10:04] in SwiftUI can come really handy
[10:06] when you take your audience through an interactive, non-linear story.
[10:10] For example, in a non-linear story that has multiple endings,
[10:14] you may want to present text panels alongside a call to action.
[10:18] And based on the viewer's choice,
[10:19] you can decide which of the pre-determined climaxes you want to show them
[10:24] to.
[10:25] Build a feature like this.
[10:26] You need to use presentations in SwiftUI or presentation component.
[10:30] If you are using RealityKit.
[10:32] With presentations, you can enable transient content like
[10:35] this content card about the trail that shows a call to action at the bottom.
[10:40] You can also display menus, tooltips, popovers, alerts,
[10:46] and even confirmation dialogs alongside your 3D content.
[10:52] Normally, windows and volumes act as containers for your app's UI
[10:57] and its content in shared space.
[11:00] And now, a new feature in visionOS 26 called Dynamic Bounds
[11:03] bounce restrictions can allow your apps content like the clouds here
[11:08] to peek outside the bounds of the window, or the volume,
[11:11] which can help your content appear more immersive.
[11:16] One great aspect of visionOS 26 is that many
[11:19] of these new features were designed to create tight alignment between SwiftUI,
[11:23] RealityKit, and ARKit,
[11:25] which can make your 3D content
[11:27] and UI elements work in lockstep with each other.
[11:31] For instance, you can have observable entities in RealityKit.
[11:35] And what that means is that your 3D entities in RealityKit can send updates
[11:40] to SwiftUI elements. For example,
[11:42] the temperature indicator here can be updated
[11:45] as the 3D hiker's position changes over time.
[11:50] Another example of tight integration between SwiftUI
[11:53] and RealityKit is the new coordinate system that allows you
[11:56] to seamlessly move objects between different scene types.
[12:01] For example, notice how the robot on the right that's within the SwiftUI window
[12:07] in a 2D coordinate space can be brought over to the one on the left
[12:10] that belongs to an immersive space within a 3D coordinate
[12:14] system, all very seamlessly.
[12:18] Switching gears. visionOS 26 also makes interacting
[12:22] with your 3D objects very easy.
[12:23] So if your storytelling experience requires people to pick up
[12:27] and move 3D objects, they can do so using interactions that feel natural
[12:32] and mimic the real world
[12:34] like picking them, changing their position and orientation,
[12:39] scaling them by pinching and dragging with both hands,
[12:42] or even pass an object from one hand to the other.
[12:45] There's no need to implement a complicated set of gestures.
[12:50] You can apply this behavior to objects in your experience
[12:53] in literally one step.
[12:55] You can use the manipulable view modifier if you were building
[12:58] with SwiftUI or if you were using RealityKit,
[13:02] you can add the manipulation component to your 3D entity.
[13:06] It's really that simple.
[13:08] The goal of making these features so simple to adopt was really
[13:11] so that you can keep your focus on the core content of your immersive
[13:14] experience.
[13:16] That brings me to the next topic 3D content.
[13:20] Let me start with an inspiring example.
[13:23] This is CarAdvice, a special car museum that takes you back in time
[13:28] with some history of vintage cars rendered in beautiful detail.
[13:31] Notice how it starts out with a window and some images,
[13:34] a description of the car alongside a 3D model,
[13:38] and you can drag that 3D model out of that window
[13:41] and into your space to render it in life size.
[13:44] And check out its interiors in great detail.
[13:48] This experience was built with reality Kit, which is a very powerful 3D engine.
[13:57] It gives you complete control of your content,
[14:00] and it seamlessly blends your digital content with the real world surroundings.
[14:05] RealityKit provides a ton of functionality to make your 3D content engaging,
[14:09] like defining the look of your objects, lighting particles,
[14:14] and even adding physics to the objects in your scene.
[14:17] I want to highlight three new features in visionOS
[14:20] in RealityKit that will be very useful for creating immersive experiences,
[14:27] in particular anchoring, environment blending, and mesh instancing.
[14:33] Let's start with anchoring. The example that I just showed you uses anchoring
[14:38] in RealityKit to attach the 3D model of a car to a table or a floor plane.
[14:44] To attach your 3D models to real world surfaces,
[14:47] you would need to use a feature called Anchor Entity in RealityKit.
[14:52] You can think of anchor entities as anchors positioned
[14:54] in 3D space that can tether your 3D models to real world surfaces like a table.
[15:01] You can even use anchor entity to filter for specific properties
[15:04] of your anchor. For example,
[15:06] if your app experience is looking for a table with specific dimensions,
[15:10] you can use anchor entity to do that.
[15:13] And once the system finds an anchor matching your criteria,
[15:16] it will Dock the content right onto it.
[15:19] Next, I want to talk about how you can include your virtual content
[15:23] with real world surroundings using environment blending component.
[15:28] Think of 3D characters flying out of the screen and blending in seamlessly
[15:31] with your physical space
[15:33] while the objects in the room occlude them very realistically.
[15:37] You can achieve that kind of effect using the environment blending component.
[15:42] Just to give you an example, check out this virtual tambourine
[15:46] that's getting occluded by the real world ways in front of it.
[15:50] To enable this kind of an effect,
[15:52] all I had to do was add the environment blending component
[15:56] to the virtual tambourine and set it to blend with the surroundings.
[16:00] Very easy.
[16:02] Next up, mesh instancing
[16:05] In your 3D experience,
[16:07] there are oftentimes scenarios where you need to render hundreds of copies
[16:11] of a 3D object. For example, when you have pebbles on a beach, birds flocking,
[16:16] school of fish swimming, or some magical rock swirling
[16:21] in such scenarios, creating a large number of clones will result
[16:25] in a large memory and processing footprint,
[16:27] especially since the system will have to draw each entity individually
[16:31] while maintaining their position and orientation in space.
[16:36] Mesh instances component solves for that problem by using low level APIs
[16:40] to draw multiple copies of the 3D object while maintaining the position,
[16:44] rotation, and scale. You can even customize the look of each
[16:48] of those instances. It's super easy to use,
[16:51] yet an extremely powerful feature in reality.
[16:54] Kit.
[16:55] So those were some of the newest and extremely useful features
[16:58] in RealityKit that can help you add interactive content to your stories.
[17:04] Before I move on to the next section, there is one thing I wanted to call out.
[17:09] RealityKit is just one of the ways in
[17:11] which you can bring 3D experiences to visionOS.
[17:15] There are in fact several other choices. For example,
[17:17] you can bring your own proprietary rendering system
[17:20] to visionOS using Compositor Services framework
[17:23] and draw directly to the displays using metal.
[17:28] Or you could use one of the game engines like unity,
[17:30] Unreal or Godot to bring your existing content to Vision Pro.
[17:36] Here's an experience built by Mercedes Benz to show the various key features
[17:42] of their GLC EV.
[17:45] It's an experience that was built with unity
[17:48] and it renders the car in beautiful detail.
[17:56] Next, I'll move on to various ways in
[17:58] which you can interact with content on visionOS.
[18:02] Eyes and hands are the primary input methods
[18:04] on Vision Pro You can navigate entire interfaces based on where you're looking
[18:10] and using intuitive hand motions.
[18:13] And now on visionOS 26,
[18:15] hand tracking is as much as three times faster than before.
[18:19] This can make your apps and games feel very responsive,
[18:23] and there's no additional code needed.
[18:25] It's all just built in.
[18:28] There's also a new way to navigate content using just your eyes
[18:31] called Look to Scroll.
[18:33] It's a nice improvement, a very lightweight interaction that works
[18:37] right alongside scrolling with your hands.
[18:40] And you can adopt this into your apps with APIs, both in SwiftUI and UIKit.
[18:47] Along with hands and eyes.
[18:48] There's a new way to interact with 3D content in visionOS 26
[18:52] using spatial accessories.
[18:54] Spatial accessories give people finer control on the input,
[18:58] and visionOS 26 supports two such spatial accessories via
[19:01] the Game Controller framework.
[19:04] First is the PlayStation VR Vr2 sense controller from Sony,
[19:08] which is great for high performance gaming
[19:10] and other fully immersive experiences.
[19:12] It has buttons, joysticks, and a trigger, but most importantly,
[19:17] you can track its position and orientation in six degrees of freedom.
[19:22] The other new accessory is Logitech Muse,
[19:25] and it's great for precision tasks like drawing or sculpting.
[19:29] It has a pressure sensitive tip and two side buttons.
[19:38] One thing I wanted to call out is that you can anchor virtual content
[19:42] to these accessories using an anchor entity. In RealityKit
[19:46] I spoke about Anchor Entity a second ago,
[19:50] and you can do so using RealityKit and Anchor Entity class.
[19:56] And I have an example to demonstrate that
[20:00] this is Pixel Pro from Resolution Games,
[20:01] where you can play a game of pickleball,
[20:03] and they've anchored a virtual paddle onto the grip of one
[20:06] of the controllers and the ball onto the other one.
[20:10] So even in a fast paced interaction, such as swinging your paddle
[20:13] to play pickleball, the system can track the controller very precisely.
[20:18] Using these accessories,
[20:20] you can introduce precise interactions into your stories,
[20:23] like using the Logitech Muse as a magic wand
[20:26] or drumming with the PS VR controller.
[20:30] Since both these accessories support haptic feedback,
[20:33] your audience can really feel the interactions
[20:35] as you take them through an action or adventure scene.
[20:39] And it's all supported using the game controller framework alongside RealityKit
[20:43] and ARKit.
[20:45] All right, next let's talk about SharePlay.
[20:49] Using SharePlay, multiple people can go through your immersive
[20:52] storytelling experience together.
[20:56] And the way people see each other in a shared experience
[20:59] in visionOS is using spatial personas.
[21:03] Spatial personas are your authentic spatial representation
[21:06] when you're wearing the Vision Pro
[21:08] so other people can see your facial expressions
[21:11] and hand movements in real time.
[21:16] In visionOS 26, spatial personas are out of beta
[21:19] and have a number of improvements to hair complexion, expressions,
[21:23] representation and more.
[21:26] Also in visionOS 26, SharePlay
[21:28] and FaceTime have a new capability called Nearby Window Sharing.
[21:33] Nearby window sharing lets people located
[21:35] in the same physical space share an app and interact with each other.
[21:41] This is defined by rock, paper,
[21:43] reality. By the way, it's a multiplayer tower defense game
[21:46] and it comes to life right there in your space.
[21:50] And all of this starts with a new way to share apps.
[21:53] Every window now has a share button next to the window bar,
[21:56] and giving it a tab shows the people nearby
[21:59] so you can easily start sharing with them.
[22:02] The shared context isn't just for those in the same room,
[22:06] though you can also invite remote participants via FaceTime,
[22:10] and if they are using Vision Pro, they'll appear as special personas.
[22:15] But they can also join using an iPhone or an iPad or a mac.
[22:20] SharePlay is designed to really make it easy for you
[22:22] to build collaborative experience across devices.
[22:27] Let me show you an example.
[22:29] This is demo, a cooperative dungeon crawler from Resolution Games
[22:34] that's really fun to play with a group.
[22:37] One of the players here is having an immersive experience using Vision Pro,
[22:42] and our friends have joined in on the fun on an iPad and from a mac.
[22:47] So that's SharePlay.
[22:51] Next, I'll show you some cool features with spatial web that can enable you
[22:55] to take your storytelling experiences online.
[22:58] Safari on visionOS 26 brings in support for a variety of spatial media formats.
[23:05] So in addition to displaying images and 2D videos in Safari.
[23:08] You can also add support for spatial videos in all of the supported formats,
[23:13] including Apple Immersive Video,
[23:15] and you can do that by simply using the HTMLMediaElement.
[23:21] Alongside spatial media,
[23:22] you can also immerse your audience inside a custom environment
[23:26] using another feature in Safari called Web Backdrop.
[23:30] The example shown here is an immersive environment from the Apple TV
[23:33] show severance.
[23:37] Another cool feature is that you can embed 3D models within
[23:41] a web page using the HTML model element,
[23:45] and you can even drag that model out and bring it into your space.
[23:50] These features are really useful when you deploy your immersive stories
[23:54] to the web.
[23:56] I covered a lot today.
[23:58] I showed you how you could make your experiences more immersive
[24:01] with 3D content. I showed you how
[24:04] to make them more engaging using spatial interfaces and enhanced interaction,
[24:08] how multiple people can experience your story simultaneously using SharePlay,
[24:13] and even take those stories online with the latest additions to Spatial Web.
[24:19] Together, these features make it very easy for you to tell compelling stories
[24:23] on Apple Vision Pro.
[24:25] But visionOS 26 offers many more features that I couldn't get to today.
[24:30] Again, one more time.
[24:32] Don't take my word for it,
[24:35] just go to developer.apple.com. And if you haven't done so already,
[24:39] please check out the WWDC sessions on visionOS.
[24:42] They cover everything from enhancements to using metal with compositor services
[24:48] to updates to SwiftUI,
[24:49] enhancements to RealityKit support for third party accessories.
[24:54] The new video technologies, and so much more.
[24:58] And with that, I'll hand it back to serenity. Thank you.

## Code

Not available on page
