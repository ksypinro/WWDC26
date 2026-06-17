---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/239/"
video_id: "meet-with-apple-239"
title: "Chart your game's course to Apple platforms"
year: 2025
fetched_at: "2026-06-17T14:41:00+00:00"
---

# Chart your game's course to Apple platforms

## Title

Chart your game's course to Apple platforms

## Description

Explore key strategies for bringing existing games to the unified Apple ecosystem, whether you're creating in engines or porting custom PC titles with the Game Porting Toolkit. Learn how you can leverage Apple tools, frameworks, and open-source Unity plug-ins to optimize performance, integrate native features, and reach players across iPhone, iPad, Mac, and Apple Vision Pro. This session was originally presented as part of the Meet with Apple activity “Press Start: Game development on Apple platforms.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/239/2/f166d1f9-6cd8-4676-ad1c-80826d50b120/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [Download the Game Porting Toolkit](https://developer.apple.com/games/game-porting-toolkit/)
- [Human Interface Guidelines: Designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games)
- [Apple Unity Plug-Ins on GitHub](https://github.com/apple/unityplugins)
- [Apple Technologies for Game Developers](https://developer.apple.com/games/)
- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/239/2/f166d1f9-6cd8-4676-ad1c-80826d50b120/downloads/meet-with-apple-239_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/239/2/f166d1f9-6cd8-4676-ad1c-80826d50b120/downloads/meet-with-apple-239_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

Not available on page

## Transcript

[00:07] Yeah. Good morning.
[00:09] So my name is Allan Schaffer.
[00:11] I'm part of the technology evangelism team here at Apple.
[00:15] And just delighted to be here with an audience of game developers.
[00:20] I feel like I'm among family here. This is great.
[00:23] So thank you all for being with us here today.
[00:26] Also up there, thank you to the online audience as well.
[00:31] So you've just heard about the incredible momentum
[00:35] and the opportunity that's available across our platforms,
[00:39] everything from Triple-A titles that are launching day
[00:42] and date on the Mac to groundbreaking games coming into Apple Arcade.
[00:46] All of that energy is very real, and we want you to be a part of it.
[00:52] And if you've been developing for Apple platforms for a while,
[00:56] or if it's been a while since you've dived in,
[00:59] you might be surprised to see how much the technology stack has evolved over time.
[01:06] You know, with the introduction of Apple Silicon to the entire lineup now,
[01:11] it's now possible for your game to target Mac, iPad,
[01:15] and iPhone from a single code base.
[01:18] We call this Apple's unified gaming platform,
[01:21] and this architecture means that even very graphically demanding games,
[01:26] high performance games can run across this full range of hardware and platforms.
[01:33] And the unified architecture is also the foundation for building games
[01:37] for spatial computing on Apple Vision Pro.
[01:40] So many of the core principles are the same here.
[01:43] So optimizing your assets,
[01:45] tuning performance for Apple Silicon and taking advantage of our native frameworks.
[01:51] And later this afternoon we'll show you how to take some of those first steps.
[01:57] But. So how do you bring your game to this platform?
[02:01] And of course, there's many different starting points.
[02:04] All of you have a unique starting point for you.
[02:08] You know, some of you might be building your first game from scratch.
[02:11] Perhaps you already have a successful title or multiple titles up on the App Store
[02:17] or on another platform, but for the next few minutes,
[02:21] I'm going to focus on two specific scenarios
[02:24] for bringing existing high performance games to the full, unified platform.
[02:30] So the first of these scenarios is for those of you
[02:33] who are using a major game engine.
[02:35] The second is for developers
[02:37] who are developing a custom engine from an existing PC game
[02:42] and coming from DirectX X over to Metal,
[02:45] and we'll see if some of you might fit into either of these categories.
[02:48] But so let's start with those of you who are using a game engine.
[02:53] So if you're an expert in unity or unreal,
[02:57] your path to the platform is very streamlined.
[03:01] These both of these engines have very deep support for our platforms,
[03:05] and they both leverage Metal in their renderers for direct access to the GPU.
[03:11] And that makes it just very easy.
[03:13] They do the heavy lifting
[03:14] and makes it easy for you to target Apple platforms right out of the box.
[03:20] Now, of course, many of you are targeting unity, right?
[03:24] I imagine here in the room.
[03:25] Yep. So and quite often for you it's just as simple.
[03:29] Or it can be as simple as going into the editor and choosing a mac or an iPhone
[03:33] or a Vision Pro as your build target and then use build pipeline.
[03:37] It understands our platforms, it understands it,
[03:40] understands our tools like Xcode and packages up all your assets.
[03:44] You know your materials, your shaders into the right formats automatically for you.
[03:50] And the situation is much the same for Unreal Engine as well.
[03:53] It has fully native support for Apple Silicon,
[03:56] and you can use the editor to target iOS, macOS and visionOS.
[04:01] But now let's go back to unity for a second.
[04:04] So because all day today,
[04:06] you're going to hear us talk about various features
[04:10] and native APIs that you should be using.
[04:14] But if you're a unity developer, chances are you'll be thinking, well, okay, sure,
[04:19] those are great features, but how do I use them in a unity project, right?
[04:25] And the answer is our Apple Unity plug-ins.
[04:29] We have a wide set of them.
[04:32] So these provide a bridge to native APIs
[04:36] into the features that players really have come to expect in games that are running
[04:41] on Apple devices. So each plugin exposes a C-sharp based unity script,
[04:47] which maps directly to the underlying framework.
[04:50] And this makes it easy to add new mechanics.
[04:53] Make your games more accessible.
[04:55] Tap into the latest features and game services on our platforms.
[05:01] All right so let's start with these.
[05:03] Dive into these starting with Game Center.
[05:06] So Game Center is Apple's social gaming network.
[05:10] And with the Game Center plugin you can easily integrate Leaderboards, Achievements,
[05:14] Challenges matchmaking and so on.
[05:18] And it's how you can tap into the Apple Games app helping you to connect
[05:23] with more players. And Misha is going to cover more of this this afternoon.
[05:29] The Game Controller plugin gives you flexible input features with support for all
[05:35] of our Made for iPhone or MFI compliant controllers,
[05:39] as well as the popular controllers from Sony and Microsoft.
[05:45] Now, in addition to game controllers,
[05:47] that framework supports input from keyboard and mouse.
[05:50] You also have access to controller specific button glyphs,
[05:56] so you can customize your UI at runtime based
[05:59] on the input device that the player has connected.
[06:03] And for mobile devices,
[06:05] the framework also includes a fully customizable virtual on screen controller.
[06:12] And the key to that is that it behaves just like a physical controller.
[06:18] So with that same API, you can support touch input on screen without having
[06:23] to change any of your existing game logic.
[06:27] All right. Now moving on to accessibility.
[06:30] So the accessibility plugin helps you to build experiences that are more playable
[06:34] for everyone by giving you access to assistive features like VoiceOver
[06:40] and Dynamic Type.
[06:43] So with VoiceOver, this is our built in screen reader.
[06:47] You can make your UI more navigable for players who are blind or who have low vision.
[06:53] And with Dynamic Type, your game's text can automatically adjust
[06:58] to the player's preferred reading size to ensure that it's always legible.
[07:05] You can also create more immersive physical feedback,
[07:10] so the Core Haptics plugin lets you design
[07:13] and playback custom patterns that tightly synchronize haptics on the device
[07:19] and audio from what we call an app asset.
[07:24] But the real power of this API is that the patterns aren't just static.
[07:30] You can modify them programmatically by adjusting parameters like their intensity
[07:35] and sharpness in real time.
[07:38] So, for example, you could tie the haptic intensity of an explosion
[07:43] to the player's distance from the blast.
[07:46] And so this means that haptic feedback can be driven dynamically by your game state.
[07:52] Now let's mention audio.
[07:54] So I know that many of you are bringing your own audio middleware like Fmod or Wise.
[08:01] And both of those are great workflows, if that's what you're using, stick with them.
[08:06] But if you want to tap into a native solution, you can also use the Phase plugin.
[08:13] So Phase isn't just a sound player, it's a full spatial audio engine.
[08:18] That means it understands your scene's geometry
[08:21] and materials to automatically handle effects like occlusion
[08:25] and reflection and reverberation.
[08:28] So you can build up whole soundscapes in unity using the Sound Event Composer
[08:33] and create audio logic that then reacts to the game parameters in real time.
[08:41] And then finally, tying all of this together is what we call the Apple Core plugin.
[08:47] Get it? So yeah, it helps you to.
[08:52] Hey, that landed all right.
[08:53] So it helps you to manage build settings and simplifies all the build process.
[08:59] So this acts as a foundation for and dependency of all the other plugins.
[09:05] All right. So this Apple Unity all these plugins are all open source.
[09:10] They're available for you today on GitHub.
[09:13] And you'll find the project source the documentation there, sample code,
[09:18] etc.. Everything you need to get started right here at this URL.
[09:24] All right. So now let's talk about our second situation
[09:28] which might apply to some of you,
[09:31] which is porting an existing PC game over to our platform.
[09:36] So if your goal is to bring a windows or a console game to Apple platforms,
[09:41] we have actually a dedicated end to end suite of tools
[09:46] for you called the Game Porting Toolkit.
[09:51] Now, the philosophy behind this toolkit is really to meet you where you are.
[09:57] If you're working on PC and leveraging, excuse me,
[10:00] enabling you to leverage your existing PC workflows and tools.
[10:06] And obviously it's not just one thing,
[10:08] it's a whole suite of tools
[10:10] and resources that are designed to help you throughout your entire porting process,
[10:15] from the initial evaluation to native implementation and then the final polish.
[10:21] So let me walk through these.
[10:25] So if you've already got a PC game that you're working on,
[10:30] the first tool that you can use is this evaluation environment.
[10:35] You can actually take your existing x86 windows binary as is and run it on your Mac.
[10:43] So it's going to use an emulation layer to translate the windows API calls
[10:48] to our platform APIs in real time.
[10:52] And then just like that, your PC game will be up and running on a mac.
[10:57] So here you can see control by Remedy Entertainment.
[11:00] It's running on a MacBook Pro through the evaluation environment,
[11:04] and there's a new beta of the evaluation environment, by the way,
[11:09] that can support Sparse Textures, Sparse Buffers,
[11:12] etc. it has experimental support now for MetalFX Upscaling denoising
[11:19] and frame generation as well.
[11:22] And then over there you see the Metal performance HUD enabled.
[11:26] And with that you can get just an immediate idea
[11:29] of your game's baseline performance running on a mac.
[11:33] And this is really going to help you triage your effort,
[11:36] showing you what's working well and which areas will need focus
[11:40] when you begin the porting effort.
[11:44] Another thing is in while your game is running in this evaluation environment,
[11:49] all our graphics profiling tools in Xcode just work.
[11:53] So you can still use things like the Metal Debugger to capture and inspect a frame.
[11:58] You can use Metal System Trace to analyze the performance and all.
[12:02] That's before you've even written a single line of native Mac code.
[12:07] Okay, so that's the evaluation environment.
[12:10] Moving on. So for those of you with established asset pipelines on windows,
[12:17] we also provide a whole set of Metal developer tools for windows.
[12:23] And this lets you use your existing infrastructure to compile your graphics
[12:28] and compute shaders, convert textures into optimized formats for our GPUs,
[12:33] and do all of that. All of that on your windows machines.
[12:38] If that's where you're working,
[12:41] then when it comes to your build workflow, this is something that's brand new.
[12:45] This is the Mac remote developer tools for windows.
[12:50] So this enables you to set up a mac for remote project building and debugging,
[12:56] and then trigger builds and debugs right from within Visual Studio.
[13:02] So this is a way that you can bootstrap your port and really catch issues early.
[13:06] And cross platform projects that are also targeting Apple platforms.
[13:13] Now, once you've evaluated performance,
[13:16] the next step often is to use the Metal Shader Converter.
[13:19] So this will automatically convert direct Intermediate language
[13:23] or DXIL into a Metal library.
[13:26] And it does things like preserve your debug information
[13:29] so that you can use the Metal tools in Xcode to validate
[13:34] and profile all those converted shaders right away.
[13:39] Now, for those of you, if you're working on a PC,
[13:42] chances are your engine code is probably written in C++.
[13:47] And so that's where Metal-cpp, which is just another piece of this toolkit,
[13:51] comes into play. It's a very lightweight,
[13:54] header only C++ wrapper for the entire Metal API.
[13:59] And that allows you to use Metal in a language that's already familiar with you
[14:03] and integrate it seamlessly into your existing code.
[14:09] Now, this toolkit also includes our Human Interface guidelines for games.
[14:15] And now let me stop and think for a second,
[14:16] because this is actually something that's really essential for every developer here,
[14:23] regardless of your path,
[14:26] whether you're using an engine or you're porting from PC or just building natively
[14:32] or from scratch on our platforms.
[14:35] This is something that will really help you understand the platform
[14:38] conventions that players will be expecting.
[14:42] It has advice on everything from your first launch experience to designing great
[14:48] on screen controls, handling input and a lot more.
[14:52] And we're actually going to deep dive on this
[14:55] in a session coming up a little later this morning.
[15:01] And then the final piece here is the last piece
[15:03] of the toolkit is the game porting sample code.
[15:08] Now don't let the name fool you
[15:10] in a way just like the the Human Interface guidelines,
[15:13] this is actually meant to have value for everybody.
[15:17] It's really useful as a tutorial for porting,
[15:21] but it's also just a complete standalone example of a native game built for Mac
[15:28] and targeting iPad and iPhone,
[15:32] so that makes it just a great reference for best practices really.
[15:36] Whether you're porting something from DX or building a custom engine,
[15:40] or if you want to use it as a foundation for a new project.
[15:46] So let me show you a closer look.
[15:48] So this project is structured to guide you kind
[15:51] of step by step through the main elements of the reporting process,
[15:56] showing you the best practices for each element of your game.
[16:00] And it's all organized into all the source code tutorial documentation and
[16:05] so on into these folders,
[16:08] with each one showing you exactly how to port your game systems like the graphics,
[16:13] shaders, audio game controllers, and everything else.
[16:19] Really. So for example, inside the folder for game input,
[16:24] I can see all the files that are in the project that handle that.
[16:29] But also there's a Readme file that explains exactly how
[16:33] to bring game input support over from another platform,
[16:37] and it just helps you understand and how to simplify your code.
[16:42] And because it's a full Xcode project,
[16:45] you can just build it and run it and see how it all comes together.
[16:48] You can play around, use it as a base for a brand new game project,
[16:52] or feel free to take parts of it for use in your own projects.
[16:57] And because it it builds, it includes build targets for both macOS and iOS,
[17:04] so you can just as easily build and run this game on an iPhone or an iPad.
[17:08] So that's a real time saver for bringing up a new game on our devices.
[17:15] But okay, so that's a quick overview of the Game Porting Toolkit
[17:19] and just how it helps you to bring your PC games to our platforms.
[17:24] We're going to cover more of this process in the bring your PC
[17:28] and console games to Mac session.
[17:30] That's coming up a little later, and you can find the Game Porting Toolkit.
[17:36] Version three is now in beta,
[17:39] along with more sample code and documentation
[17:41] and lots of videos at developer.apple.com. Okay,
[17:48] so I've covered two of the paths here now for bringing your game
[17:51] to the unified platform.
[17:52] Whether you're using a third party engine or porting your existing PC game,
[17:58] or maybe for many of you, building from scratch.
[18:01] Just to show, it's easy for you to target the full range of Apple devices
[18:06] and the path you choose.
[18:07] There is just the start.
[18:10] But. So now to take you on the next step,
[18:12] I’d like to hand things over to my colleague Alexey.
[18:15] He's going to tell you more about our native gaming technologies.
[18:18] So thank you. And over to Alexey.
[18:21] Thank you.

## Code

Not available on page
