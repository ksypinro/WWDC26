---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/240/"
video_id: "meet-with-apple-240"
title: "Level up with Apple game technologies"
year: 2025
fetched_at: "2026-06-17T14:41:02+00:00"
---

# Level up with Apple game technologies

## Title

Level up with Apple game technologies

## Description

Explore the frameworks and technologies that can help you deliver great player experiences across the Apple ecosystem. Learn how to use frameworks like GameSave and MetalFX, and tools like Game Mode and Managed Background Assets, to boost performance, streamline launches, and create seamless gameplay on Apple devices. This session was originally presented as part of the Meet with Apple activity “Press Start: Game development on Apple platforms.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/240/2/b3ec888c-8046-4ed6-a6a0-d6e384975b0e/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [Download the Game Porting Toolkit](https://developer.apple.com/games/game-porting-toolkit/)
- [Human Interface Guidelines: Designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games)
- [Apple Technologies for Game Developers](https://developer.apple.com/games/)
- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/240/2/b3ec888c-8046-4ed6-a6a0-d6e384975b0e/downloads/meet-with-apple-240_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/240/2/b3ec888c-8046-4ed6-a6a0-d6e384975b0e/downloads/meet-with-apple-240_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

Not available on page

## Transcript

[00:07] Hi, I’m Alexey and I lead the Game Technologies team here at Apple.
[00:11] Your players expect the best possible experience in your games.
[00:14] And today I want to talk about the frameworks,
[00:17] tools and resources that are available to help you achieve it.
[00:22] In fact, the Apple Arcade system is really outstanding when it comes to gaming.
[00:27] The vast majority of players already have more than one device available,
[00:31] and they are carrying these devices around using them every day.
[00:36] They don't need an additional dedicated device just for gaming,
[00:39] which means your game is already always in the hands of a lot of players.
[00:45] As I mentioned previously, this is Apple's unified gaming platform,
[00:49] and game technologies that are available
[00:52] to you are also unified across Apple platforms, which means that in most cases,
[00:58] you don't need any special handling to support your game across Apple Cash system.
[01:03] Over the years, the OS and frameworks that help enable great
[01:07] gaming experience have continued to advance.
[01:10] As you can see, there are a lot of technologies available
[01:13] to you that can probably spend the whole day talking about.
[01:18] I'm going to talk to take you through just a few of these here,
[01:22] like Background Assets System Experiences and Core Game Technologies,
[01:26] and my colleagues will later deep dive into areas like Metal
[01:30] or Game Center integration.
[01:33] When you are bringing your game to Apple platforms, there are a few
[01:36] areas you can focus on that will make the biggest impact in terms of players wanting
[01:41] to return to your game over and over again.
[01:45] Let's start with your game's first launch.
[01:48] People who use Apple devices expect their apps to download pretty quickly
[01:53] and then immediately be ready to launch.
[01:56] That means you want to make sure players can jump into gameplay as soon
[02:01] as installation finishes.
[02:03] But if the first time the player launches your game,
[02:06] they see something like this a message saying that they need to download more assets
[02:12] before they can have any fun.
[02:14] Well, that's probably not the first launch experience they have been looking for.
[02:22] What you want, and more importantly, what they want,
[02:26] is to jump into the game as soon as possible, right when the installation finishes.
[02:32] To do this, you want to make sure the essential content
[02:35] of your game is downloaded and ready at launch.
[02:38] An example. Initial installation could include some tutorial
[02:41] content that you want your players to get familiar with,
[02:45] so they can start playing right away.
[02:48] You can continue downloading the rest of the content in the background,
[02:51] and the player doesn't even need to know it's happening.
[02:55] It can look seamless to them,
[02:57] and the whole game will feel playable from the first launch on Apple platforms.
[03:03] You can achieve this using the Background Assets framework.
[03:06] It is designed to deliver a great first launch experience.
[03:10] You can configure how the system downloads your assets to the device,
[03:13] and prioritize the content that is required to start playing.
[03:17] Using Background Assets, you can offer optional downloadable
[03:20] content that players can unlock within the game,
[03:23] and you are able to update your game assets separately from the main game bundle.
[03:28] The manage Background Assets framework, introduced earlier this year,
[03:32] improves the API and simplifies the workflow for games
[03:36] on TestFlight or the App Store.
[03:38] You get up to 200GB of Apple hosting capacity, and the API is simple to use,
[03:44] including built in support for automatic out-of-band asset updates
[03:48] and system management.
[03:50] Manage Background Assets are also tightly integrated into the same workflow you use
[03:54] for your game distribution on Apple platforms.
[03:57] You can use TestFlight to better test content changes in your game,
[04:01] and once these changes pass, App Store review delivered them to players.
[04:07] Now that your players can enjoy your game straight away,
[04:10] you want to make sure your game takes most of the system.
[04:15] Most of what system provides for gaming.
[04:17] Some examples of what it's important to players include latency
[04:21] for accessories like game controllers and headphones,
[04:24] achieving consistent frame rates and preserving battery life while gaming.
[04:31] The first thing I recommend is to let the system know your app is a game,
[04:36] so that the system can enable Game Mode Game Mode optimize the system behavior
[04:41] to give your game even more resources.
[04:44] It reduces background activity
[04:46] so your game gets access to more CPU time to process complex tasks like rendering
[04:50] or physics simulation, and Game Mode also improves Bluetooth latency,
[04:55] making input and headphones more responsive on macOS and iOS.
[05:00] Game Mode is enabled when a player launches the game in full screen.
[05:04] The Game Mode banner will let player know that it's active.
[05:09] It is simple to make sure your game enables Game Mode just add less,
[05:13] supports Game Mode key in your game's info.plist and set it to true.
[05:19] Once enabled. Game Mode gives more system resources to your game
[05:24] to improve its performance,
[05:25] and it's important to manage them correctly
[05:27] to ensure your player's experience will be consistent across
[05:30] the whole gaming session.
[05:32] To do that, you can ask the system to enable Sustained Execution Mode for your game.
[05:40] When it is enabled, the system will set performance
[05:42] to the steady state right from the game launch.
[05:45] This allows you to quickly identify a level of quality
[05:48] and performance appropriate for the target device,
[05:51] and you can be confident your players will have a consistent experience.
[05:57] It takes a couple of simple steps to enable Sustained Execution Mode. First,
[06:01] add the corresponding entitlement to your game.
[06:03] To do that, enable the capability in the sensing capabilities tools within Xcode.
[06:11] Next, log in to your Apple Developer account
[06:13] and include this entitlement in the provisioning profile for your game.
[06:17] Now your game News will work together to deliver a smooth gaming experience.
[06:22] Last but not least is Low Power Mode,
[06:25] which has been tuned specifically for gaming so people can play even longer.
[06:30] Starting with macOS Tahoe 26,
[06:32] if a game starts to use significant energy
[06:34] while the device is running on battery power,
[06:36] the system will send notification to the player
[06:39] and they'll have an option to enable low power mode.
[06:42] And not only that, with the new Game Overlay,
[06:45] players can toggle low Power Mode right inside it without even leaving the game.
[06:52] To further improve experience for your players,
[06:54] you can set your game to respond and adapt to low power mode.
[06:59] The system provides you an API to detect when low power mode is active.
[07:04] Listen for NS processing for power state change notification
[07:07] when the low power mode state changes to enabled.
[07:10] You might, for example,
[07:11] optimize the quality settings to help extend playtime even longer.
[07:16] Now the system is on your side.
[07:17] Let me tell you about some key game technologies that will level
[07:21] up your player's experience.
[07:24] I mentioned earlier how truly unique the gaming experience is
[07:27] on Apple unified gaming platform.
[07:30] People are using multiple devices every day
[07:32] and always have at least one handy all the time.
[07:37] Now they expect to be able to play their games across the devices they have.
[07:42] Your game can meet this expectation by synchronizing game state across all
[07:46] of your devices with cloud saves, so players can continue their progress at home,
[07:51] on the go, anytime, anywhere.
[07:56] One of the ways you can accomplish this is by using the GameSave framework.
[08:00] It automatically syncs GameSave data across devices with the same iCloud account,
[08:04] and supports cases where the player is offline or signed out of a cloud.
[08:10] The GameSave framework also provides you with default UI that you use
[08:15] to show progress, while saved data is being synchronized with iCloud.
[08:24] Notify the player about potential saved data conflicts and provide
[08:27] options to resolve them, or send an alert when the player is signed out of iCloud.
[08:32] And if you want to customize the player experience,
[08:35] you can use the GameSave API to integrate with your game's UI and add custom logic.
[08:41] It is easy to enable the GameSave framework in your game
[08:45] and only takes a couple of steps.
[08:47] First, at the iCloud entitlement to your game.
[08:51] To do that, enable the capability in signing capabilities tools within Xcode.
[08:55] Select the iCloud documents checkbox in Game Project settings
[08:58] and add your iCloud container entitlement.
[09:01] Next, login to your Apple Developer account
[09:04] and include the entitlement in the provisioning profile for your game.
[09:09] The GameSave framework is now ready to be used in your game.
[09:12] Let me show you how to start in the typical flow to use game framework.
[09:17] GameSave framework. First call Open Directory.
[09:19] GameSave will start fetching the user's saved data in the background
[09:24] while GameSave is sinking.
[09:26] You can check the status providing a window for user alert.
[09:31] And finally, when sinking is finished, the save will be available from the URL.
[09:38] Let's run these diagrams flow into the real code.
[09:41] In this talk, I will use Objective-C for simple code,
[09:43] because I know most of the game engines you use are written in C++,
[09:48] and this format will be easier for you to integrate into your existing code base.
[09:53] To start synchronization with iCloud,
[09:54] call Open Directory for container with your game's container identifier.
[09:59] While the GameSave framework performs a sync in the background,
[10:02] you can call the finish syncing, completion handler, and async logic to it.
[10:07] When cloud sync is done, you can check the state and handle any errors if needed.
[10:12] Finally, use the directory state URL to access players Savedata.
[10:17] Your game is now ready to share saves across all the devices it supports.
[10:22] Another important consideration when
[10:25] when you want to make your game shine across various devices is input.
[10:30] Apple platforms provide comprehensive support
[10:32] for peripheral input devices like keyboard, mouse, and game controllers.
[10:38] You can allow players to enjoy your game in exactly the same way as they do
[10:42] on other platforms. However, in addition to that,
[10:46] we are especially unique in our support for high end games on touch platforms.
[10:52] Apple's SDK provides a complete set of frameworks
[10:54] to support you, enabling all types of input in your game.
[10:58] Game Controller framework is an entry point to enable keyboard, mouse,
[11:02] and various game controllers input in your game,
[11:05] and Touch Controller framework is there to extend it to support touch input.
[11:11] Let's start with the Game Controller framework.
[11:14] The Game Controller framework's goal is making it easy to add support
[11:17] for all different kinds of efficient,
[11:19] low latency input across Apple platforms by abstracting input
[11:23] hardware through a common API.
[11:25] The Game Controller framework lets you lets you write your input
[11:29] code once without having to worry about how input may have been mapped
[11:33] or other differences among specific controllers, keyboards, or pointing devices.
[11:39] Players can create system wide and per application Game Controller input mappings,
[11:43] which help make your games more customizable and accessible.
[11:47] And you can build your UI to reflect the symbols
[11:50] and capabilities of the specific controller the player is holding.
[11:53] So whether your player is on team circle, square, triangle cross, or team Abxy,
[11:58] your game UI will look right for them.
[12:02] The basics of the Game Controller framework is reacting
[12:04] to notifications about different kinds of GC device objects,
[12:08] connecting and disconnecting,
[12:09] and either pulling active devices for input state
[12:13] or setting up a value change handlers to be notified about input state changes.
[12:21] When controller connect or disconnect from the system.
[12:24] GC controller objects are created and removed.
[12:27] The same applies to the GC keyboard and mouse objects.
[12:30] When keyboards or pointing devices connect or disconnect.
[12:34] All you need to do is add an observer to find out.
[12:37] For example, GC object connects or disconnects.
[12:42] Then it's up to you whether to set up change handlers to notify
[12:46] when the state changes, or pull the state of the controllers elsewhere.
[12:52] This is the same pattern you should use, whether it's a controller,
[12:55] a keyboard, or a pointing device.
[12:58] There are so many great controllers to choose from form fitting
[13:02] controllers like Backbone Pro or Vagabond or Razer Kishi V3 Pro XL.
[13:07] Easily turn your iPhone or iPad into a handheld gaming console.
[13:13] Game Controller framework also supports most of the modern
[13:15] and most popular controllers, like Xbox Controller or Sony DualSense controller.
[13:21] Also, players using latest macOS, iOS,
[13:24] and visionOS can now take advantage of easy pairing
[13:27] and easy switching for Sony controllers to allow even more diverse audience
[13:32] to access your games. Game Controller framework supports
[13:35] accessibility controllers like PlayStation and Xbox Adaptive Controller.
[13:40] Last but not least, starting with visionOS 26,
[13:43] players on Vision Pro can now enjoy your game using Sony PlayStation VR2 Sense
[13:49] controllers. Stay tuned later.
[13:52] Stay tuned. Later today,
[13:53] Nathaniel will tell you more how to build a special game for visionOS
[13:59] to further expand variety of input methods your game supports.
[14:02] Touch Controller framework provides an easy way to add touch input support
[14:06] into your game.
[14:08] Touch Controller frameworks comes with a wealth of button types
[14:11] and behaviors to support your game's common inputs.
[14:14] On top of that, each button can be customized to best fit the needs of your game,
[14:20] and the API Indirect Draws integrates directly with Metal
[14:23] to ensure the highest possible performance.
[14:26] Touch Controller framework shares the same core principles I
[14:29] have explained before for the Game Controller framework.
[14:32] When Touch Controller is enabled in your game,
[14:35] it will appear as GC controller object and you will be able to pull it state
[14:39] or provide handlers to lead to listen for input updates.
[14:43] It's very easy to integrate Touch Controller framework in your game.
[14:46] Here are some hints. How to start.
[14:49] First initialize this descriptor,
[14:51] which contains properties like drawable size or Metal device.
[14:54] You can fill them yourself, or if you're using Mbtc view, you can simply call init.
[15:00] M2 method. Then you create an instance of PC Touch Controller
[15:05] and initialize it by calling init with descriptor method
[15:08] and providing descriptor you've just created.
[15:11] Now you can start adding controls.
[15:13] For example, here I'm creating the thumbstick control.
[15:17] I feel the descriptor and simply call a thumbstick with descriptor Matter to add it
[15:21] to my Touch Controller.
[15:23] Once you are done adding controls,
[15:24] call Connect method to connect the controller to your game
[15:27] and make it ready to be displayed.
[15:30] Finally, you can draw your controller
[15:31] on the screen by calling render using Render Command Encoder
[15:35] and use existing Metal command encoder.
[15:36] For example, the one you are encoding your UI rendering tool
[15:42] to allow Touch Controller framework to handle touch events,
[15:45] you can simply bypass touch events you are receiving from UIKit
[15:48] directly to the Touch Controller by calling Handle Touch. Begin at point method.
[15:53] And if you are already using Game Controller framework
[15:56] to support Game Controller input, you won't need to do any special handling.
[15:59] Touch Controller provides the same mechanism
[16:01] to pull information about the current state of the gamepad,
[16:04] like pulling the thumbstick position.
[16:07] By enabling touch support for input in your game,
[16:10] you can easily provide players with options.
[16:12] Some will prefer to play using touch or just don't have a controller handy.
[16:17] They can enjoy your game any time they are ready.
[16:21] Now your players can enjoy your game on all the devices they have
[16:24] and interact with it the way they prefer.
[16:27] It is a great time to make sure it meets their and your performance
[16:31] and quality expectations while playing.
[16:34] Graphics is one of the most demanding parts of your game,
[16:37] and surely you want to render as much details as efficiently as you can.
[16:42] Metal is Apple's low level graphics and compute API.
[16:46] It powers multiple generations of complex applications,
[16:49] including the latest games and props.
[16:52] Metal supports all the features you need to deliver the best in class graphics
[16:55] and performance in your game.
[16:57] It is very easy to start using Metal in your game.
[17:01] It shares the same concepts you are used to
[17:03] when it comes to the render backend implementation using other
[17:06] graphics graphics APIs.
[17:08] Metal provides you an efficient way to submit graphics,
[17:11] compute and machine learning work,
[17:13] scaling to thousands of draw calls and dispatches per frame.
[17:17] You can enable all modern techniques supported by your game, like
[17:20] mesh shading and ray tracing,
[17:22] to take full advantage of hardware
[17:24] and provide your players with exceptional visual quality.
[17:28] Stay tuned as my colleague Ridge will tell you more about Metal later today.
[17:33] Is there ever growing complexity of graphical effects?
[17:36] It takes more effort to keep the frame time of your game in budget, and of course,
[17:41] you want to achieve that without sacrificing visual quality.
[17:46] You can do that by integrating MetalFX Upscaling support into your game.
[17:50] MetalFX scales lower resolution image up to the target resolution
[17:54] in less time than it takes, rendered directly at the output resolution,
[17:58] and it supports both spatial and temporal upscaling
[18:01] so you can balance between visual quality and performance.
[18:06] You can further boost your game's frame rate.
[18:07] When you integrate MetalFX Frame Interpolation in combination with MetalFX Upscaling,
[18:12] you will be able to get even more
[18:13] of a performance. Uplift Your game can use a Frame Interpolation
[18:18] to generate intermediate frames in much less time than it will take
[18:22] to render each frame from scratch.
[18:24] Pushing a game's performance even further.
[18:28] Before we wrap up, I wanted to get back to this slide.
[18:31] There are so many game technologies available on Apple platforms,
[18:34] and unfortunately, I wasn't able to tell you about all of them here,
[18:38] but I want to encourage you to look on some of those
[18:41] to level up players experience even further.
[18:44] Like HDR support in example,
[18:47] your game can take advantage of the gorgeous displays Apple devices have
[18:51] and give your game even more vivid look,
[18:53] or haptics and rumble support that give even more immersion for your players.
[18:59] Visit developer.apple.com and start exploring about these technologies
[19:04] and all the rest available to you,
[19:05] including best practices and sample code to get started.
[19:09] And now over to Charlyn. Thank you.

## Code

Not available on page
