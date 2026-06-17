---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/221/"
video_id: "meet-with-apple-221"
title: "Build shared experiences for visionOS"
year: 2025
fetched_at: "2026-06-17T14:41:15+00:00"
---

# Build shared experiences for visionOS

## Title

Build shared experiences for visionOS

## Description

Learn how to build media apps, games, and experiences for visionOS that can be shared with others using SharePlay and FaceTime. Learn how to work with spatial Personas, enable simultaneous playback, hand off virtual objects, place people in scenes, and help people connect with local and faraway participants. And find out how you can combine these APIs as we prototype an all-new shared experience for visionOS. This session was originally presented as part of the Meet with Apple activity “Create immersive media experiences for visionOS - Day 1.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/221/2/1598d736-2906-4446-b80e-38c602d26c4e/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/221/2/1598d736-2906-4446-b80e-38c602d26c4e/downloads/meet-with-apple-221_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/221/2/1598d736-2906-4446-b80e-38c602d26c4e/downloads/meet-with-apple-221_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 1](https://developer.apple.com/videos/play/meet-with-apple/209)
- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:06] Hello, my name is Ethan Custers
[00:09] and I'm an engineer on the visionOS FaceTime team.
[00:12] Today I'll be joined by my colleague Alex Rodriguez,
[00:15] and we are really excited to talk to you all about how
[00:18] to build compelling shared experiences for Apple Vision Pro.
[00:23] One of the most powerful features of visionOS is its deep integration
[00:28] with FaceTime and SharePlay,
[00:30] that allow apps to create a shared context among participants
[00:33] in a group activity. You can build experiences where people who are both nearby
[00:39] and remote see the same virtual content in the same place,
[00:43] and visionOS does all the heavy lifting of creating that shared space for you.
[00:50] I'll kick things off today with an intro to SharePlay.
[00:53] The underlying technology that enables shared experiences on visionOS.
[00:58] Next, we'll take a look at some existing SharePlay experiences available today
[01:03] and how they intersect with the API available to you
[01:06] to build similar functionality into your own apps.
[01:10] Finally, I'll hand things off to Alex,
[01:12] who will dive into a case study prototyping a shared escape room
[01:16] for Vision Pro.
[01:19] So what is SharePlay?
[01:22] Well, SharePlay is the core technology that enables real time collaboration
[01:26] with others on Apple platforms.
[01:28] If you've ever played Apple Music
[01:30] or watched Apple TV together with someone on a FaceTime call,
[01:34] you've used SharePlay. Typically,
[01:36] SharePlay sessions happen as part of a FaceTime call.
[01:40] For example, if you're in a FaceTime call
[01:42] and start to play a song in Apple Music,
[01:44] the app will prompt you
[01:45] and ask if you'd like to SharePlay that song with the group.
[01:48] If you decide to SharePlay it, the music app will be launched
[01:51] on everyone's devices
[01:53] and everyone will hear the selected song played
[01:55] in sync across the group together.
[02:00] visionOS takes SharePlay even further by allowing participants
[02:03] to experience these activities together in a shared coordinate system.
[02:08] So when you watch TV with someone on visionOS,
[02:10] the player window is in the same position for all participants.
[02:16] I think it will be helpful to take a high level look at how
[02:18] developers actually adopt SharePlay in their apps.
[02:22] Starting with the Non-spatial components of a SharePlay session.
[02:27] When adding SharePlay support to an app, you start with group activities.
[02:31] The core framework that powers SharePlay.
[02:34] Within group activities, you'll find a number of helpful APIs.
[02:37] But to start, you should be aware of at least two.
[02:40] That's group session and group session.
[02:42] Messenger A group session is provided to your app whenever SharePlay is active,
[02:47] and it provides information about the state of the activity.
[02:51] It's also where you'll access the session's group session messenger,
[02:54] which is used to send messages between participants
[02:57] to synchronize the app's state.
[03:00] An important thing to understand about SharePlay is that state
[03:03] synchronization is entirely up to your app, and it's done in a distributed way.
[03:09] Let's walk through an example of how a music SharePlay session might work.
[03:13] Here Alex is in a FaceTime call with Willem and Gabby.
[03:18] Gabby recently started playing music and when prompted,
[03:21] decided to share it with the group, starting a SharePlay session.
[03:26] Alex's device then receives a message about the new activity,
[03:30] causing FaceTime to launch the music app on his behalf
[03:32] and providing the app with a group session.
[03:36] At this point, Alex's music app is unaware of Willem and Gabby,
[03:40] but then it joins the group session
[03:43] and the system establishes a communication channel with the other devices.
[03:49] So this is now a representation of an active music SharePlay session
[03:52] with three participants.
[03:54] Notice that each participant is running their own independent copy
[03:58] of the music app, just as they would outside of SharePlay.
[04:02] So the only thing that makes this a SharePlay session from
[04:05] the music apps perspective is that it was given a group session
[04:08] and has access to a group session messenger.
[04:12] Next, let's say one participant, Alex, presses pause on his music player.
[04:17] His music app will pause the song locally,
[04:20] and then we'll send a message to the other participants
[04:23] informing them of the new state.
[04:25] They'll receive that message, process it,
[04:28] and each pause their own local players
[04:30] so that it feels like Alex has direct control of a single copy
[04:34] of the music app that is just shared among three participants.
[04:39] If Willem decides to press play,
[04:41] the same thing will happen from his perspective.
[04:44] His local player starts playing and a message is sent to Gabby and Alex
[04:47] so that they know to match his state.
[04:52] You can imagine. Then the music app implementing support for a number
[04:55] of messages for controlling play, pause state, track selection,
[04:59] shuffle mode, and more.
[05:01] There might also be state that the music app decides to not
[05:03] synchronize. Maybe the team decides it makes for a better user experience.
[05:07] If one person can be reading lyrics without activating lyric mode
[05:11] for all participants.
[05:13] A major benefit of this architecture versus something like screen mirroring,
[05:18] is that group activities allows the experience to scale
[05:21] across different platforms.
[05:23] I can be on FaceTime on my .Mac and SharePlay,
[05:25] the music app with my friend on an iOS device,
[05:28] and we'll both have a great app experience designed for the platform we're on.
[05:35] A huge reason to build for visionOS with the native SDK.
[05:39] Adopting technologies like SwiftUI
[05:41] and RealityKit directly is that SharePlay is integrated into many
[05:45] of the APIs you'll be using,
[05:48] and this is especially true for the media experiences that many
[05:51] of you are working on. So if you were building a music player experience,
[05:55] the platforms built in player API has SharePlay support that handles all
[05:59] of the synchronization I just talked about for you.
[06:03] I'm going to be covering many of these APIs in the next section. But first,
[06:07] let's take a closer look at the spatial component of SharePlay on visionOS.
[06:13] On visionOS, SharePlay apps are placed in a shared coordinate system,
[06:16] allowing you to make use of a shared context with both spatial
[06:20] and visual consistency.
[06:23] When you're in a FaceTime call on visionOS using your spatial Persona,
[06:27] you'll be able to point and gesture at content in the shared app,
[06:30] and all other participants will see that content in the exact same place.
[06:35] It really creates an incredible sense of presence with others.
[06:40] And with visionOS 26, those participants can be a mix of people who are nearby,
[06:46] appearing naturally via pass through and remote people
[06:49] who appear as their spatial Persona.
[06:53] Critically, your app doesn't need to do anything to get this.
[06:57] Windowed apps like Freeform in this video are automatically
[07:00] placed by the system in a single coordinate system
[07:03] that guarantees spatial consistency.
[07:06] So, as serenity points to an object on the board,
[07:08] a niche knows exactly what she's referencing,
[07:11] and you can also choose to support multiple platforms.
[07:14] Here I'm joining the call from macOS,
[07:16] and I'm able to seamlessly collaborate with Serenity and Anish.
[07:22] When building for visionOS. There are two additional API you should be aware of
[07:26] and group activities.
[07:27] The System Coordinator is an API unique to visionOS that enables apps
[07:31] to coordinate the spatial placement of elements in a SharePlay activity.
[07:37] A key thing you'll configure there is your spatial template
[07:39] preference, which is how you influence where spatial participants are placed
[07:43] relative to your app.
[07:46] So a typical visionOS FaceTime call with spatial personas begins
[07:50] with them arranged in a circle,
[07:52] allowing participants to easily interact with one another.
[07:56] But at any moment, a participant could start a SharePlay activity
[07:59] and the call will transition into a spatial template,
[08:02] rearranging each participant's spatial persona relative
[08:05] to that newly shared app.
[08:08] This placement is handled automatically by the system
[08:11] and is what establishes spatial consistency among participants.
[08:16] Importantly though, this template is just defining the starting point
[08:19] or seat of each participant.
[08:22] Participants can get up and walk around leaving their assigned
[08:25] seat, but maintaining the spatial consistency.
[08:29] If a participant recenters by holding down their Digital Crown,
[08:32] or if the app changes its spatial template preference, the participant
[08:35] will be placed back in their seat.
[08:39] There are a handful of templates provided to you by group
[08:41] activities that your app can use to influence the way spatial
[08:44] personas are arranged relative to your content during SharePlay.
[08:48] And if you're building something that doesn't fit into a system
[08:50] standard template, you can design your own custom template,
[08:53] deciding exactly where each persona in the session should be placed.
[08:57] Alex will cover this in more detail later on.
[09:01] This shared context doesn't just apply to windowed apps either.
[09:04] Immersive apps also benefit from the system's handling of shared
[09:07] placement and the use of spatial templates,
[09:10] allowing you to decide where participants should be placed in a shared
[09:13] immersive space with a shared coordinate system.
[09:18] So that SharePlay. And what makes SharePlay special on visionOS.
[09:22] I think it's time to dig into some more concrete examples.
[09:25] Let's start with media playback.
[09:28] The TV app is a great way to watch both immersive
[09:31] and non immersive media together.
[09:33] It really exemplifies how to build a cohesive end to end SharePlay experience.
[09:40] A critical piece of TV is synchronized real time media playback.
[09:45] It's so important that all participants are seeing the exact same frame
[09:49] of video and hearing the same audio at the same time.
[09:53] Fortunately, there's system standard API for this.
[09:57] AVPlayer is an API provided by the AVFoundation framework,
[10:01] and is the most common way to play media on Apple platforms.
[10:04] It's a powerful and flexible API, and in my opinion,
[10:08] one of its coolest features is SharePlay support.
[10:11] You're already familiar with group session.
[10:13] This is your link to group activities and SharePlay.
[10:17] So to synchronize media playback across your group, you just
[10:20] pass that group session to your AVPlayer via the coordinate
[10:23] with session method. With just this handful of APIs,
[10:27] you can create a really compelling shared media experience for visionOS.
[10:31] Your shared window will be placed in the same location for all
[10:34] participants. The correct spatial template will be applied
[10:37] to give every participant a good view of each other and the app
[10:40] and AVFoundation will synchronize playback as participants pause and play,
[10:43] creating the illusion that all participants are looking at the same
[10:47] video window together.
[10:49] I know many of you are especially interested in Apple Immersive video playback,
[10:53] while AVPlayer supports shared playback of immersive video as well.
[10:57] When playing content like AIV that has a single good viewpoint,
[11:00] it will automatically hide spatial personas
[11:03] so that all participants can be placed in the ideal viewing location.
[11:07] Playback of the video will still be in perfect sync, and participants
[11:10] will be able to hear each other as they view the content
[11:12] in their private, immersive space.
[11:16] If you're building a more custom, immersive experience and you'd
[11:18] like to include spatial personas, you'll likely want to use RealityKits.
[11:22] Video player component.
[11:25] You can use Video Player Component to embed an AVPlayer
[11:28] into a RealityKit entity
[11:29] and create fully custom video experiences like 180 degree wraparound video,
[11:34] or projecting video onto a 3D model
[11:37] and the placement of your immersive space will be synchronized
[11:40] across the SharePlay session,
[11:41] meaning all participants will see each other
[11:44] and the entities in the space in the same place.
[11:48] Now this is all great if your media is stored on a server or ships
[11:51] with your app. But what if you want to bring personal media
[11:54] into a SharePlay session?
[11:57] Experiences like photos that involve sharing your own media
[12:00] can be really powerful,
[12:02] especially when combined
[12:03] with the feeling of physical presence provided by spatial personas
[12:07] and nearby sharing
[12:10] group activities.
[12:11] Provides a dedicated API for use cases like photos,
[12:14] where participants can share larger files with each other.
[12:18] The Group session journal enables efficient file transfer between participants
[12:23] and solves common problems like providing files to participants
[12:25] who joined even after that file was initially shared.
[12:29] You can think of Group Session Journal as a companion
[12:32] to Group Session Messenger.
[12:33] You should use the messenger for small real time messages
[12:36] and the journal for larger experience establishing file transfer.
[12:42] I'd really encourage you to think of the types
[12:44] of experiences the journal unlocks.
[12:46] Participants can bring their own media to an experience, or even
[12:49] create media on the fly that is shared with others.
[12:54] Finally, for a bit of extra magic,
[12:56] I recommend checking out the image presentation component.
[12:59] You can use this component to generate a spatial scene from
[13:01] an existing 2D image,
[13:03] and these scenes can be even more amazing when viewed with others.
[13:08] Possibly my favorite new experience with visionOS, 26,
[13:12] is sharing a 3D model with someone nearby.
[13:16] Physically handing a virtual object to someone standing next
[13:19] to me is just truly mind bending.
[13:23] The gestures used by Quicklook to enable these kinds
[13:26] of interactions are available as APIs,
[13:28] so you can integrate them into your own apps.
[13:31] If you're building an experience that involves manipulating
[13:34] 3D content, you should start by looking
[13:36] at the Manipulation Component API offered by RealityKit.
[13:40] Adarsh went in depth on this earlier today. You can use this API
[13:42] to enable rich gestures that will be familiar to your users.
[13:47] Manipulation component is designed for local interactions though,
[13:50] so you'll need to observe your entities transform as it's being manipulated,
[13:54] and use Group Session Messenger to synchronize those updates
[13:58] to remote participants.
[14:00] By default, any interactions done
[14:02] with the manipulation component will only be seen by the person
[14:05] actually performing the interactions.
[14:08] When you're using group session Messenger to synchronize real
[14:10] time interactions like this,
[14:12] I recommend taking a look at the unreliable delivery mode.
[14:16] This removes some of the network overhead involved in the Messenger's
[14:18] default mode. So for scenarios like this where you're sending a lot
[14:22] of transform updates in real time
[14:24] and none of the individual transforms are very important, it's perfect.
[14:29] Use of the unreliable mode is a place where your app can really
[14:32] differentiate itself.
[14:33] It will make your app more complicated, but when done correctly,
[14:36] the performance improvements can be the difference between
[14:38] an experience that feels lifelike and real time,
[14:41] and one that feels slow and immersion breaking.
[14:45] Game room is a standout SharePlay experience on the platform.
[14:49] I love getting together with friends who might be across the country
[14:53] and playing hearts or Battleship or chess while catching up
[14:56] and feeling like we're all actually together.
[14:59] This is an experience that works really well with a mix of people
[15:02] who are nearby and remote,
[15:04] and this is partly due to its use of a volume based virtual tabletop.
[15:09] This design pattern of placing interactive elements
[15:12] on a virtual tabletop is a great one to consider
[15:14] when building any kind of interactive experience for visionOS,
[15:17] whether it's a game or not.
[15:20] With visionOS two, we released a new purpose built framework
[15:23] to make it even easier to build experiences like this.
[15:26] It's called tabletop.
[15:30] TabletopKit automatically handles state synchronization
[15:33] during SharePlay by keeping items like player tokens
[15:36] and scenery in perfect sync during a multiplayer session,
[15:39] and it has great support for gestures as well.
[15:43] If you can think of a way to model your experience in the language
[15:46] of a tabletop game, TabletopKit can solve a lot of problems for you.
[15:54] Beat punch is one of my personal favorite SharePlay experiences.
[15:58] It's a great example of an app that really pushes the limits of what's possible
[16:02] with shared experiences on visionOS,
[16:05] and the result is something really special.
[16:08] It's thrilling to look over
[16:09] and see a friend struggling to keep up with the beat, in perfect sync with me
[16:13] and my experience, and it scales really well up to five spatial personas,
[16:18] making it great for group get togethers.
[16:22] I think this example is really relevant for this audience in particular,
[16:25] even if you're not thinking of building a game. The combination
[16:29] of a custom spatial template
[16:30] with a large virtual environment where the app is placing personas
[16:34] and custom locations around the space is really inspiring to me.
[16:39] Beat punch is the first app we've looked at today that uses a group
[16:42] immersive space.
[16:44] Group immersive spaces are really powerful on visionOS.
[16:48] When your app has an active SharePlay session and opens an immersive
[16:51] space, the system can automatically position your space
[16:54] so that its origin is in the center of your spatial template,
[16:57] and all participants have a shared context
[17:01] to opt into this behavior.
[17:02] You just set the supports group immersive space flag on the system coordinator,
[17:07] and the system will move your immersive space to a shared origin.
[17:11] This means that with no additional changes to your app, you
[17:13] can go from an incredible solo environment to a shared one.
[17:19] You can combine this with a custom spatial template
[17:21] to place participant spatial personas in specific positions
[17:24] of your immersive space.
[17:26] So in and Beet Punch.
[17:27] They are able to place each player on their own platform
[17:29] while maintaining the immersion of a fully custom environment.
[17:34] Finally, if you're considering building an immersive interactive experience,
[17:38] I would definitely take a look at AV Delegating Playback coordinator.
[17:42] This is maybe the API I'm most excited about for this audience.
[17:46] It's an API from AVFoundation that gives you direct access
[17:50] to the underlying system that powers AV players sync,
[17:53] and allows you to apply it to any time based synchronization.
[17:57] So, for example, if your immersive space contains some animations,
[18:01] you can use AV Delegating Playback Coordinator to guarantee that everyone
[18:04] in the session sees the same frame of that animation at the same time.
[18:12] Okay, so that was a lot.
[18:14] Before I hand things off to Alex to take us through the prototyping
[18:17] process for designing a new SharePlay app,
[18:19] I'd like to really encourage you to check out our SharePlay
[18:22] sample code. If you go to the sample code section of Developer.apple.com
[18:27] and look for a guessing game, you'll find the Guess Together sample app,
[18:30] which is a really great end to end example of how
[18:33] to build a SharePlay experience for visionOS.
[18:37] I think it will help put a lot of the API I've been talking about in context,
[18:41] and it's the way I recommend all developers get started with SharePlay
[18:45] on the platform.
[18:48] With that, let's see how we can put these APIs together in a new app.
[18:52] My colleague Alex has been working on Alex.
[19:01] Thanks, Ethan. So we just took a look
[19:04] at several great SharePlay experiences already available on visionOS today.
[19:09] Now I want to walk you through my process
[19:11] for prototyping a new experience built from the ground up
[19:15] for excellent SharePlay support and collaboration.
[19:19] The first core principle of a great SharePlay experience
[19:22] on visionOS is shared context.
[19:25] Spatial personas have a unique ability to allow participants to interact
[19:29] with virtual content as if it was really physically there.
[19:33] I can point at features on a window or in an immersive space,
[19:36] and everyone will see exactly what I'm gesturing at.
[19:39] I can draw directly on a canvas in Freeform,
[19:42] and everyone will see my strokes appear at the end of my personas fingertip.
[19:46] I can even pick up a chess piece in game room,
[19:49] and everyone will see exactly where I place it on the board.
[19:53] SharePlay will handle positioning the shared app in the same place
[19:56] for all participants,
[19:58] but it's the developer's responsibility
[20:00] to preserve shared context within your app.
[20:03] Shared context consists of two key pieces.
[20:06] First, visual consistency.
[20:08] Visual consistency means that everyone will see the same UI at the same time.
[20:13] Think back to the Freeform example.
[20:15] Freeform handles placing each sourdough image in the same place for everyone.
[20:19] So when one person resizes a drawing,
[20:22] everyone will receive an update and Freeform will resize the image as well.
[20:27] Second, spatial consistency.
[20:30] Spatial consistency means all content will be placed in the same place
[20:34] for all participants.
[20:35] Think of the Quicklook example. When one participant picks
[20:38] up the airplane model, the others see it in their hand directly.
[20:42] The developer must preserve both of these types
[20:44] of consistency by syncing transforms
[20:47] and state updates to maintain shared context in their app.
[20:52] The second core principle is to avoid surprises.
[20:55] SharePlay and visionOS let developers control
[20:58] so much all of the API we've explored today.
[21:01] Enable amazing custom experiences,
[21:04] but I can easily overwhelm a SharePlay participant by trying
[21:07] to do too much all at once.
[21:10] So here's a few good strategies for trying to avoid surprises
[21:14] in your experience.
[21:16] First, it's always best to minimize transitions.
[21:20] For example, let participants initiate big transitions like
[21:23] switching their template seed beat punch does a great job
[21:26] of this by offering a dedicated button to allow players
[21:29] to enter their custom spatial template.
[21:33] Second, consider placements of all content in your experience.
[21:37] Don't assume anything about a player's physical space.
[21:40] They might be in a small bedroom or in a giant conference room.
[21:43] When you place your content,
[21:45] don't require the players to have to physically move to interact
[21:48] with your UI, either present your UI close enough to read and to touch,
[21:52] or offer ways to virtually move throughout your space.
[21:57] And finally, if your app is immersive, it's always best to start out simple.
[22:01] Try starting with a window
[22:03] or a volume before you transition into your immersive space.
[22:06] Beat punch starts at SharePlay activity with a window,
[22:09] which gives players a great chance to get set up in their physical
[22:12] space before diving into some pretty intense punching.
[22:16] And the final principle is to simplify whenever you can.
[22:19] We have talked a ton about all of the excellent API available
[22:23] to build exactly the experience you're imagining, but that doesn't
[22:26] mean you have to customize everything all the time.
[22:29] APIs like AVPlayer give you great SharePlay experiences out of the box,
[22:33] and system templates like Side by Side often are a great fit for the type
[22:37] of window you're trying to share.
[22:40] So where do I start? Maybe you have a great single player experience you want
[22:44] to bring personas into.
[22:46] Or maybe you're starting from scratch with a new multiplayer story,
[22:50] or maybe you're just excited about a type of interaction
[22:52] you've imagined based off of some new visionOS API.
[22:55] Let me show you how I prototype my SharePlay experiences by
[22:59] bringing together storytelling
[23:00] and the unique capabilities of visionOS as a platform.
[23:05] Today I'm going to go into a design,
[23:07] a sci fi themed escape room that uses all of the API we've talked about today
[23:12] to tell an exciting story with three great interactive puzzles.
[23:16] My players are a ragtag crew of astronauts adrift in space.
[23:20] Their warp drive is broken when all of a sudden an alien craft appears.
[23:25] Players will first work together
[23:27] to decode a secret message the aliens are broadcasting.
[23:30] Then they will work together to use the transmitter to respond to the aliens.
[23:35] And finally, if the aliens are satisfied with their response,
[23:38] they will lend them a battery so that they can repair the warp drive
[23:41] and return to their home planet.
[23:44] So, to give an overview of the prototype I'm designing,
[23:47] I'm going to start out with a waiting room where players can get
[23:50] set up before they enter their immersive space.
[23:52] Next, I'm going to design the space itself
[23:55] and all of the mechanics necessary for the players to move
[23:58] between puzzles and start solving the escape room
[24:02] for the puzzles. I'm going to work with our AVKit APIs
[24:04] to play the decoded message.
[24:06] Then I'll work with the players local content to transmit the message.
[24:10] And finally, I'll make each piece of the engine manipulable
[24:14] so players can interactively work together to repair it.
[24:17] But before we throw players into the deep end,
[24:20] I want to make sure that I give them a good, simple experience to start.
[24:23] I'll start my app with a window where players can get started,
[24:27] talk about the game, and hear about the background story of the escape room.
[24:30] So first, I'll start out
[24:31] with a simple text field where players can enter their username.
[24:35] I'll also add a start button so that players can start sharing
[24:37] their game, and when they do,
[24:39] I can call activate on the group activity to start SharePlay.
[24:43] As players join the SharePlay activity, I'll be able to display
[24:46] their username on the window, just like a waiting room in any other game.
[24:50] Then, since I now have an active group session,
[24:52] I can use AVPlayer and AVPlaybackCoordinator to coordinate with the session
[24:57] to play synced playback.
[24:58] Here I can now play a video from Ground Control,
[25:01] where they tell the astronauts about their mission and the broken warp drive.
[25:05] This way, if players arrive late,
[25:07] the team can pause and rewind
[25:09] and make sure that everyone's seen anything they might have missed?
[25:13] And then finally, I'll let a liftoff button so that everyone
[25:16] can mark themselves as ready before they jump into the escape room.
[25:19] Once everyone presses it,
[25:20] I'll get a final countdown and we'll jump into the immersive space.
[25:25] So that's the waiting room.
[25:26] Now I have to build the ships actual immersive space.
[25:31] I'm going to start out with a little bit of brainstorming,
[25:32] using Image Playground
[25:34] to get a futuristic spaceship that I have in mind for my escape room.
[25:37] So now that I have it,
[25:38] I can jump into Reality Composer Pro
[25:40] to construct a reality scene just like you just heard about.
[25:42] And Reality Composer Pro will give me all the amazing abilities
[25:46] like scene editing and timelines and animations,
[25:49] but it will also let me place excellent assets for each one
[25:52] of my puzzles throughout my scene.
[25:54] First, I can place a futuristic monitor in one corner where players can go
[25:58] to decode the secret message.
[26:00] Then I can place a radio
[26:02] in another corner where players can transmit the response to the aliens.
[26:06] And then finally, I'll have an engine model where players
[26:08] can come together to reassemble the engine before they return home.
[26:12] So with my spaceship complete,
[26:14] I now need to configure my group session to support an immersive
[26:17] space. This way, players will be able to see the ship's immersive space
[26:21] with shared context. When one player starts and enters the ship,
[26:26] all the rest will automatically follow so that everyone
[26:28] preserves their shared context, whether that's the window or the ship itself.
[26:33] And then inside the spaceship, they'll see each puzzle in the same place,
[26:36] and if one points to a puzzle,
[26:38] everyone else will see exactly what they're pointing at.
[26:42] Now I have the immersive space itself,
[26:44] and I need to design the mechanics
[26:46] for players to be able to solve the escape room.
[26:48] So I'm starting out with three puzzles spread out throughout
[26:51] my immersive space the Secret Message, the transmitter, and the Warp drive.
[26:55] Now I can leverage custom spatial templates via spatial
[26:58] template Preference custom to allow players to move throughout the room.
[27:03] I first need a place for players to arrive when they enter
[27:05] the space, so I'll set up a row of seats facing all three of the puzzles.
[27:10] I'll preconfigure five seats so that no matter how many players or spatial
[27:14] and FaceTime, there is always enough seats for everyone
[27:17] to enter the immersive space.
[27:20] Next, I want to be able to let players move from the starting area
[27:23] to any puzzle they want to work on.
[27:25] So to do this, I can set up specific seats next to each puzzle
[27:29] with spatial template roles
[27:31] in visionOS, participants
[27:33] with spatial personas can have spatial template roles.
[27:36] These roles assign a purpose to a participant,
[27:38] whether that's a specific team on a board game
[27:41] or a presenter in a slideshow app.
[27:43] I can then specify seats with these roles in my custom spatial template,
[27:47] and allow participants to move into the correct position
[27:50] for their role in the shared experience.
[27:52] In the context of my escape room,
[27:54] participants will have roles corresponding to the puzzle
[27:57] they're trying to solve. Then I can add seats next to each puzzle
[28:01] for those corresponding roles.
[28:03] So let's take a closer look at my custom spatial template.
[28:06] I'll start out by putting five seats next to the message monitor. This way,
[28:10] if everyone wants to come work on the monitor at the same
[28:12] time, there's enough space for everyone. From there,
[28:15] I can add five seats by the transmitter
[28:17] and then another five seats by the engine.
[28:20] So for my escape room, players are going to come together to solve
[28:23] these puzzles one at a time. But all
[28:25] of these seats let each player explore the entire immersive
[28:28] space however they want.
[28:30] This way, they can discover which puzzle comes first and the order
[28:33] that they need to solve them to truly make it feel like a real escape room.
[28:38] So now if we zoom back out a little bit,
[28:40] all players will start without an assigned role.
[28:43] This means that they will start in the seats that I set up at the beginning.
[28:47] And if a player wants to work
[28:49] on a specific puzzle,
[28:50] for example, maybe the secret message puzzle, my app just
[28:52] needs to assign the correct role to the player,
[28:55] and SharePlay will handle automatically moving that player
[28:58] into an open seat next to the puzzle.
[29:00] But how will players choose which puzzle they want to work on.
[29:05] This is where I can utilize private UI for choosing your position in the room.
[29:09] I can make a custom control panel with buttons for each puzzle in the room,
[29:13] and then I can present my panel with the utility panel window placement.
[29:18] This way, visionOS will automatically handle presenting my controls close
[29:22] to the player in a convenient place for them to quickly switch
[29:24] between whichever puzzle they want to work on. Here,
[29:28] I can also abstract away the concept of custom spatial roles
[29:31] to just allow players to pick exactly
[29:33] which puzzle they want to work on, or if they want to be in the audience.
[29:37] So, for example, if one player wants to work on the secret message monitor,
[29:41] they collect the monitor button and my app will assign the role to them.
[29:46] From there, SharePlay will automatically move them into the seats
[29:49] corresponding to the puzzle for the monitor.
[29:52] Great. So now we have a rich,
[29:54] immersive space and a great set of mechanics for player
[29:57] to easily move between puzzles and explore the spaceship.
[30:00] Let's jump into building some of the actual puzzles themselves.
[30:03] We're going to start out with the secret message puzzle
[30:06] for the first puzzle.
[30:07] Players will receive a cryptic transmission from an alien craft,
[30:10] and just like I did in the waiting room,
[30:13] I can use the AVPlayer coordinator to coordinate with the session
[30:16] to sync the video across all the players as the aliens play it.
[30:21] This time though, we're inside of an immersive space and I
[30:24] already have an excellent 3D asset for my monitor.
[30:27] So here I can use the video player components
[30:30] to actually render the video itself inside of my monitor model.
[30:33] This way, the secret message puzzle will truly feel like part
[30:37] of the immersive space that players are in, but it's a trick.
[30:41] Aliens don't speak English,
[30:42] so the players can't possibly understand what they're saying
[30:45] in the recording. So I'm actually going
[30:47] to encode the secret message via morse code
[30:50] in the monitor's power button. I'll make a monitor light
[30:53] blink the code of the message.
[30:54] But then how will I sync the message for all of the players?
[30:57] I can't just use AVPlayer here because it's not a video.
[31:01] This is where Avi delegating playback coordinator comes in. By coordinating
[31:06] with the session, I can sync any time series content between players
[31:09] in the group session.
[31:11] That way I can play the power light blinking for all players in sync
[31:15] so that they can work on decoding it together.
[31:19] So now if the player successfully decode the message,
[31:21] they'll discover that the question is does your planet have water?
[31:26] And now we have one puzzle complete we can jump into the next.
[31:29] How do the players respond to this message?
[31:32] When players decode the message, they now need to provide
[31:34] proof that their planet has water.
[31:37] So to do this, if a player interacts with my transmitter model,
[31:40] I'll open the photos picker to allow them to transmit a photo
[31:42] from their own private library as proof that their planet contains water.
[31:48] But I want to give the whole team say in
[31:50] which photo they choose to respond to the aliens with. So
[31:53] this is where I can use the group session journal to share
[31:55] locally generated content like photos with other players.
[31:59] In the SharePlay session,
[32:01] one player can upload a photo of them swimming, for example,
[32:04] and then my app can distribute that shared photo via the group
[32:07] session journal and display it in everyone's immersive space.
[32:11] So even though we're building an experience for a great,
[32:14] great SharePlay interaction, we can also utilize all
[32:17] of the other frameworks available on visionOS.
[32:19] So when the team agrees to transmit their image,
[32:22] my app can use the Vision framework to classify the image.
[32:25] I can make a classify image request
[32:27] and check for classified keywords for containing water.
[32:30] I'll look for keywords like harbor or swimming pool
[32:33] or river to see if the photo has the correct information.
[32:37] Then, if the player succeed in choosing the correct photo,
[32:41] I'll apply the image presentation component to convert their picture
[32:44] into a spatial scene.
[32:45] This will give a satisfying conclusion to the puzzle and really
[32:48] make the photo feel like part of the immersive space.
[32:52] So now we only have one puzzle left.
[32:55] The engine itself.
[32:58] So, thanks to the player's smart decoding, the aliens have been kind
[33:01] enough to donate a charged battery to return to Earth.
[33:04] And so my first step for this puzzle is to make sure that each piece
[33:08] of the engine becomes interactive.
[33:11] To do this, I can apply the manipulation component to each engine entity
[33:15] to let a player directly grab
[33:16] and reposition pieces into the right configuration.
[33:20] But there's a problem.
[33:21] The manipulation component is designed for local interactions,
[33:25] so if one player comes to visit another
[33:27] while they're working on the warp drive puzzle, they won't
[33:29] see each other's movements if one is holding and moving
[33:31] around the engine pieces.
[33:34] This is where shared context gets broken,
[33:36] and it's so critical to SharePlay to preserve shared context
[33:39] and visionOS that we must make sure that we sync this context.
[33:43] Players will end up very confused if they come see,
[33:46] and one player is moving a piece that they can't see.
[33:49] So here we need to make sure that we have collaboration.
[33:52] So I need to sync each piece of the engine as it's being manipulated.
[33:56] So the group session messenger is actually a perfect use case for this,
[34:00] since it's easy to send quick updates of the positions of each piece.
[34:04] It even has the unreliable delivery mode
[34:06] so that I can get the best network performance and the smoothest
[34:09] movements as players move the pieces.
[34:12] This way, as one player moves an engine piece,
[34:15] they can quickly send the position to other players who can then
[34:18] have their apps update the parts in real time.
[34:21] It'll really feel like players are working with the same exact pieces.
[34:25] So now players can finally come together to complete the warp drive
[34:29] and finish the escape room.
[34:32] So as they finish the escape room,
[34:34] they can return back to Earth
[34:36] and hopefully they make sure the aliens don't follow them,
[34:38] because that would make for a pretty interesting sequel to my escape room.
[34:43] So earlier, Ethan showed you some of the amazing visionOS apps available today
[34:48] and some of the powerful API that backed those similar experiences.
[34:52] And now I've taken you through a prototype process to conceptualize
[34:55] a similar SharePlay experience.
[34:58] We started out our prototype using AVPlayer
[35:00] and coordinating with the session to play our tutorial video.
[35:04] Then I drew out the custom spatial template for our ship,
[35:07] and I talked about the role API I'd use to enable movement around the ship.
[35:14] And then we used AVPlayer again,
[35:17] but with Avi delegating playback coordinator to not just sync video,
[35:20] but my own custom secret message.
[35:23] And then we incorporated the group session journal
[35:25] so that players could transmit their own private photos as part
[35:28] of the aliens response.
[35:31] And then finally, I used the group session messenger
[35:33] and the manipulation component together to allow players
[35:36] to repair their warp drive in a truly hands on way.
[35:41] In just one escape room, we touched on almost all of the API.
[35:45] Ethan showcased earlier. It really goes to show that some of the richest
[35:49] and most exciting experiences on visionOS.
[35:51] Bring together many of these tools to build entirely new stories.
[35:56] So what's next for you?
[35:58] I really hope this talk got you excited to go bring your assets
[36:01] and your media into visionOS.
[36:03] For a great overview of SharePlay,
[36:05] go check out our session from 2023.
[36:07] And for custom spatial template information, go check out 2024. And finally,
[36:14] to come up with creative ways to incorporate others nearby with you.
[36:17] Take a look at our most recent talk from 2025.
[36:22] There are so many countless ways to combine all of the API available
[36:26] on visionOS and spatial personas
[36:29] and others nearby truly bring another level of presence to your experience.
[36:34] So think back on old stories, or maybe look forward to new ones, because truly,
[36:39] the best experiences are the ones that are worth sharing with others.
[36:42] Thank you.

## Code

Not available on page
