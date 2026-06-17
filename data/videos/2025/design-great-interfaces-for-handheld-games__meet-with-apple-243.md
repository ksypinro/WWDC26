---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/243/"
video_id: "meet-with-apple-243"
title: "Design great interfaces for handheld games"
year: 2025
fetched_at: "2026-06-17T14:40:59+00:00"
---

# Design great interfaces for handheld games

## Title

Design great interfaces for handheld games

## Description

Get practical guidance from Apple Design team member Dylan Edwards about adapting console and PC game interfaces to iPhone and iPad. Learn how to create flexible layouts, maximize the full screen, maintain legibility, and design intuitive and responsive touch controls that make handheld gaming feel natural. This session was originally presented as part of the Meet with Apple activity “Press Start: Game development on Apple platforms.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/243/2/d40ce656-fd6d-43e8-a636-d4aa405bae4c/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [Human Interface Guidelines: Designing for games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games)
- [Human Interface Guidelines: Game controls](https://developer.apple.com/design/human-interface-guidelines/game-controls)
- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/243/2/d40ce656-fd6d-43e8-a636-d4aa405bae4c/downloads/meet-with-apple-243_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/243/2/d40ce656-fd6d-43e8-a636-d4aa405bae4c/downloads/meet-with-apple-243_sd.mp4?dl=1)

## Related Video Links

- **WWDC24**: [Design advanced games for Apple platforms](https://developer.apple.com/videos/play/wwdc2024/10085)

## Summary

Not available on page

## Transcript

[00:07] Hi. I'm Dylan. I'm a designer here at Apple,
[00:10] and I want to help you make great interfaces for handheld games.
[00:15] The earlier talks have gone into great detail about how
[00:17] to get your incredible high end games running on iPhone and iPad.
[00:21] But regardless of whether you've ported your own custom metal renderer
[00:25] or if you've built with an engine like Unity or Unreal,
[00:28] you'll eventually need to deal with concepts like touch input and new screen sizes.
[00:33] So I'm going to give you all the info you need to adapt your console
[00:36] or PC games interface to a handheld device.
[00:40] I'll walk you through how to create flexible, scalable layouts,
[00:44] how best to make use of different screen shapes and sizes,
[00:47] how to keep your interface legible,
[00:49] and how to adapt input schemes for handheld devices.
[00:54] While these tips will help you adapt your game to handheld,
[00:57] many of these are just great general guidelines as well.
[01:00] This isn't just extra work to do to bring your game to iPhone or iPad.
[01:04] Doing this right can make it easier to design your game for all devices.
[01:09] That's especially true when it comes to creating flexible layouts.
[01:14] You may be an expert in designing and developing games for TV or computer screens,
[01:18] where the display is a big rectangle somewhere around a 16 nine aspect ratio.
[01:23] But handheld devices come in a wide range of sizes
[01:25] and aspect ratios for your game to look great on handheld devices.
[01:30] You've got to design an interface that scales gracefully across
[01:33] different types of displays.
[01:36] This will make it easy for your game to support all of our iPhones
[01:39] and iPads without putting in manual work for each one.
[01:42] It also future proofs your design,
[01:44] creating something that will fluidly adapt to new displays.
[01:48] The simplest place to start is to make sure your layout reacts
[01:51] to different aspect ratios.
[01:54] Even on the same platform,
[01:55] different devices can have drastically different aspect ratios,
[01:58] as you see here on iPad.
[02:01] taking the larger iPad Pro and the smaller iPad mini as examples,
[02:05] I could simply scale down my interface to fit the smaller device,
[02:11] but this isn't actually great.
[02:13] My controls don't end up where I want them
[02:15] because the screens have such different aspect ratios.
[02:19] Simple scaling puts things in unpredictable locations
[02:23] and makes them difficult to reach, too small or too large,
[02:27] and just generally misaligned and poorly fit to the device.
[02:32] A better strategy is to break up your interface into smaller components,
[02:36] based on their position relative to the edges of the display.
[02:40] You can then anchor those elements to their respective edges,
[02:44] and as you move between device shapes and sizes,
[02:47] you can keep each component at a consistent size
[02:50] and distance away from those anchor points.
[02:52] This keeps controls physically comfortable across any shape or size device,
[02:57] while making the best use of screen space across devices.
[03:02] Using this method, you can take your games interface from something
[03:05] that looks awkwardly shoehorned into the device to a layout that feels comfortable
[03:09] and purposeful.
[03:12] Flexible layouts will help your game look great across all sorts
[03:15] of screen sizes and aspect ratios.
[03:18] But in addition to different screen dimensions,
[03:21] some devices may also have screen shapes you're unfamiliar with.
[03:25] But this next piece of advice will help your full screen content
[03:27] look great regardless on iPad and iPhone.
[03:32] Designing a full screen gaming experience means keeping safe areas in mind.
[03:37] Safe areas are the regions
[03:39] of the display where you can safely place content without worrying
[03:42] about overlapping hardware or software features.
[03:46] Safe Areas help you avoid placing items where they could be obscured
[03:50] by the device's rounded corners.
[03:53] They also help you avoid the system's Home Indicator and gesture regions,
[03:57] as well as the Dynamic Island on iPhone,
[03:59] all of which could potentially overlap your controls.
[04:04] Designing within safe areas will ensure every part of your interface is visible
[04:08] and accessible to your players.
[04:11] This doesn't have to be tricky, though.
[04:13] You can find help with all of this.
[04:16] Of course, there are APIs for getting a display safe area insets,
[04:20] and we also provide safe area templates on our developer website.
[04:25] If you've used Xcode, you're probably familiar with the simulator app.
[04:29] This is an easy way to preview your game's layout on different device models
[04:33] and orientations, making it easy to check whether your design conflicts with any
[04:37] of these hardware features.
[04:40] Remember, safe areas are meant as guides,
[04:43] but aren't meant to be the actual margins for your game.
[04:46] Take advantage of every pixel on the screen for your game's environment.
[04:51] If there's important content
[04:52] in your game that's getting clipped by device proportions,
[04:56] first try adjusting your game's camera.
[04:59] Play with different zoom levels and angles.
[05:01] See if you can fit that content in. In some cases, like a cinematic cutscene,
[05:06] you might already have a pre-rendered.
[05:08] You might already have pre-rendered content that only exists
[05:11] at a specific aspect ratio.
[05:14] In those cases, you can make use of letterboxing to fit all the important
[05:17] details on the screen to make letterboxing still feel like a full screen experience.
[05:22] You can either fill that area in with custom game artwork,
[05:26] or tint it black to blend in with the device's physical hardware bezels.
[05:31] But only use letterboxing if you have to.
[05:33] Your game will feel way more immersive if you make use of the entire screen.
[05:39] With that, hopefully you can make the best use of every pixel
[05:42] on the display, no matter the device.
[05:44] Now I want to talk about keeping your game legible at small sizes.
[05:48] I see a lot of people get tripped up on this
[05:50] when bringing their game to smaller screens, and I want to help
[05:53] you avoid this pitfall.
[05:55] Something that is often overlooked when bringing games from console
[05:59] or desktop to smaller screens.
[06:01] Is that what might look great on a large TV can be barely legible if it's shrunk down
[06:06] to compact sizes without adjustments.
[06:10] One of the smallest considerations that can make the biggest difference
[06:14] in your players experience is to make sure your text is large enough to read,
[06:19] and it sounds a little backwards, but the smaller a device is,
[06:22] the larger your text should be.
[06:25] Apple platforms have recommended default and minimum type sizes on iPhone and iPad.
[06:31] Aim for a type size of 17 points or higher.
[06:35] This size works great for body text and call outs.
[06:38] For less essential information.
[06:40] Try not to go lower than an 11 point type size,
[06:43] or you risk your players not being able to read what's on the screen.
[06:48] And just as you want your players to be able to read your game's
[06:50] text, you also want them to comfortably use your controls.
[06:55] Make sure your controls are large enough to make them easy to select.
[06:59] A mouse pointer can point at a single pixel.
[07:03] I don't know about you all, but my fingers are a lot bigger than one pixel.
[07:07] So on a touch screen, players need bigger buttons
[07:09] for their fingers than what's required on a PC or console.
[07:14] On iPhone and iPad, the default tap target size you should aim
[07:17] for is 44 by 44 points.
[07:20] This is comfortable for most people's fingers and will make your controls
[07:23] easy to target.
[07:26] For less critical elements, you can push it down to 28 points.
[07:29] But keep in mind that buttons at this size are going to be harder to tap.
[07:34] You don't want people feeling uncertain about their inputs while
[07:36] trying to play your game.
[07:39] For both text and buttons, aim for the defaults.
[07:41] It'll make your game more comfortable for more people.
[07:45] Now, if you're wondering how you'll fit these larger text
[07:47] and control sizes on such small screens,
[07:50] remember that people are very used to scrolling on mobile devices.
[07:54] You can use scroll views to present as much content as you see fit.
[07:58] So, for example, instead of needing to cram all your game settings onto the screen
[08:02] at once, you can utilize scrolling to take advantage of more vertical space,
[08:06] which also gives you some breathing room to increase the size of your controls.
[08:10] Same thing with text. Use scroll views if you have an overflow of information instead
[08:15] of shrinking text to solve the problem.
[08:18] If you're ever in doubt about whether players can read your text
[08:21] or reach your controls,
[08:22] there's nothing I recommend more than testing it on a real device.
[08:27] Experiencing it yourself will give you the best sense of whether your game looks good
[08:31] and behaves correctly.
[08:33] Better yet, try your game on as many devices as you can with as many testers
[08:37] as you can. That way, you can be confident people will feel
[08:42] comfortable no matter what hardware they're playing on.
[08:46] So far, I've talked a lot about your game's output.
[08:49] What's on the screen? Let's talk input.
[08:52] Good control schemes are a huge differentiator,
[08:55] setting apart great handheld games from clunky, awkward ports.
[08:59] It's an opportunity to define how your game feels.
[09:03] For that reason, I'm going to go real deep on input.
[09:09] I'll talk considerations for different input methods,
[09:11] and then I'll show you how to design great touch controls by
[09:14] adapting movement and camera, placing controls intuitively, responding to gameplay,
[09:19] and providing feedback.
[09:22] Just because we're talking about handheld devices doesn't mean
[09:25] players are necessarily using touch.
[09:27] As Alexi mentioned in his gaming Technologies talk.
[09:30] iPhone and iPad have excellent support for more traditional input methods, too.
[09:35] Someone may be gaming on their iPhone with a controller
[09:38] or on iPad with a keyboard and mouse.
[09:41] That said, bringing your existing console
[09:43] and PC control schemes to our platform is pretty straightforward.
[09:46] There's just a couple of things to note.
[09:48] For one, we support a broader range of controllers than most other platforms,
[09:52] each with their own set of glyphs printed on the controls.
[09:56] You can handle this in your design work with our SF symbols app,
[10:01] which provides an enormous library of glyphs like these and many more.
[10:05] But you shouldn't bake this art into your game.
[10:08] That will be a headache supporting every controller out there.
[10:12] You want to use the right artwork for whatever controller players
[10:15] may have, and you want it to update when people remap controls.
[10:18] The game controller framework makes this easy to do dynamically,
[10:22] and for the unity folks out there,
[10:24] this is all in the plugin that Alan mentioned earlier.
[10:28] When implementing keyboard support,
[10:30] remember that the modifier keys on Apple keyboards are arranged
[10:33] in a different order than your typical PC keyboard,
[10:36] so you'll want to test and make sure that your controls are comfortable
[10:39] and adjust as necessary.
[10:43] In addition to mouse, keyboard, and controller support,
[10:46] Apple is especially unique in our support for high end games on touch screen devices.
[10:52] And while some players may play your game on their iPhone or iPad
[10:54] with a controller, the vast majority of them will play using their touch screen
[10:59] Because of that, touch controls are a critical part of any iPhone or iPad game.
[11:04] You don't want your awesome game to fall flat because of a poor control scheme.
[11:09] The good news is, it's not hard to create great touch controls.
[11:13] You can easily create, configure,
[11:15] and customize touch controls for your iPhone
[11:17] and iPad games with the Touch Controller framework.
[11:20] But whether you're using our framework, a third party game engine,
[11:23] or creating your own controls from scratch,
[11:26] I'll provide some universal guidance that applies equally to anyone designing games
[11:30] for a touch screen.
[11:34] Designing for touch is a bit different from designing for controller.
[11:37] Traditionally, you have a rich design space within your game to react
[11:41] to the static inputs of your controller.
[11:44] But on a touch screen, your input surface is also the output.
[11:48] Designing your game means designing your inputs to your touch.
[11:51] Controls aren't constrained by a physical controller.
[11:54] They exist on this dynamic screen.
[11:56] They can be informed by your game.
[12:00] I have here a game I've built with a straightforward port of console controls
[12:04] to the iPhone. In its current form, the controls clutter the screen.
[12:07] They obscure content, and they make it difficult to comfortably
[12:10] and reliably press the right buttons.
[12:13] I'm going to rebuild this control scheme from the ground up
[12:15] and show you how to create something much better for touch.
[12:19] I'll start with the fundamentals of movement and camera controls.
[12:23] How to adapt from thumbsticks on a physical controller to touch for a first
[12:29] or third person game like mine.
[12:31] I create a virtual replacement for the left thumbstick.
[12:34] The dynamic nature of a touch screen means I can hide this control
[12:38] when it's not in use, to avoid obstructing the game.
[12:43] While a game controller has thumbsticks at a fixed location and size,
[12:47] you're not bound by those pesky physical constraints here.
[12:50] On a touch screen, players can't physically feel where their hand is relative
[12:54] to a thumbstick, and because of that,
[12:56] it's important to make your input area as broad as possible with a Game Controller.
[13:03] My game uses a left thumbstick press to make the character sprint,
[13:07] but a virtual thumbstick can't do that.
[13:10] I could create a separate button for this, but it's cumbersome to use.
[13:14] I have to stop moving to toggle sprint on and off,
[13:16] defeating the whole purpose of the control.
[13:19] Instead, I'll take advantage of the large dynamic range of the touch surface
[13:23] and build the sprint function directly into the virtual thumbstick.
[13:26] Instead of adding a button as I drag my finger further, the character can run faster.
[13:32] This is easier to use, and it has the added benefit
[13:35] of removing a control from the screen.
[13:38] For camera control, which is typically on the right thumbstick.
[13:42] I could use another virtual thumbstick to port my controller input to touch,
[13:46] but this is missing out on one of the touch screens.
[13:49] Great capabilities, which is fast and precise tracking.
[13:54] Instead, I'll use direct touch input to pan the camera.
[13:57] Notice how as the finger is moved left, right, up and down,
[14:01] it's directly manipulating the position of the camera like a mouse input
[14:05] for a PC game. This is way faster
[14:08] and more precise than any thumbstick, virtual or physical.
[14:13] And just as I said for movement,
[14:15] the input area for your camera control should be as broad as possible.
[14:21] In a game with an overhead or isometric perspective,
[14:24] there are a couple of different things to keep in mind.
[14:27] While a virtual thumbstick might work for movement,
[14:29] you should also consider letting a player tap to move.
[14:33] And while panning, the camera transfers over well,
[14:35] you can add inertia to help quickly traverse large distances
[14:39] and use a two finger pinch to zoom in and out.
[14:43] These behaviors will be very familiar to people using iOS
[14:46] as they appear all over the system, like in maps.
[14:51] Now that I have my core movement and camera functionality sorted out,
[14:55] I'll talk about how to place controls for all of the other actions in my game.
[15:00] Just as I mentioned earlier, when placing controls,
[15:04] I'll need to be mindful of the safe area insets
[15:06] and avoid the regions at the edge of the screen.
[15:09] But I also want to avoid putting controls in the areas where I
[15:12] expect movement or camera input to happen.
[15:17] And of course, I want to avoid covering my character
[15:20] so I won't place any controls in the center of the display.
[15:23] This leaves me with the regions around the thumbs,
[15:26] which are ideal for placing frequent or more important actions.
[15:29] And the region at the top of the screen,
[15:31] which is a great place to put less frequently used controls like menu buttons,
[15:37] because players will likely be playing your game with only their two thumbs,
[15:40] you have to consider which controls might need to be used at the same
[15:43] time, so that you can place them on the appropriate side of the screen.
[15:48] A common control scheme is to use a left trigger
[15:51] or L2 button for zooming a camera to aim,
[15:54] while R2 performs an aimed ability like my fire action.
[16:00] This control scheme doesn't translate well to touch as is.
[16:03] You can't aim and move at the same time,
[16:06] and you can't adjust your target while firing.
[16:10] If I swap these controls and place the zoom control on the right,
[16:14] I can combine the zoom with my camera input, which is a natural combination.
[16:19] You can see that I can hold R2 button and aim at the same time,
[16:23] and my left thumb is free to move my character or fire.
[16:29] So with that guidance, my controls will be well placed,
[16:31] but I could really elevate them
[16:33] with some new dynamic behaviors that are only possible on a touch screen.
[16:39] What's great about touch controls is that they can change updating
[16:43] in real time to react to your game.
[16:45] These things aren't made out of plastic, and you can do things you
[16:48] could never do with a physical controller.
[16:51] For starters, instead of showing static controller button glyphs,
[16:55] you should use glyphs that represent your game's Actions.
[16:59] Rather than having to teach people your input schemes,
[17:01] players can simply look at the controls to learn what they do.
[17:06] When a control changes its behavior based on context,
[17:09] you should update its symbol to match.
[17:12] And importantly, when an action isn't available or relevant,
[17:15] you should remove it entirely to avoid cluttering the screen.
[17:20] Applying this to my game,
[17:21] I'll replace those standard console button glyphs
[17:23] with descriptive glyphs for each control.
[17:27] I'll remove controls entirely
[17:28] when they're not available, like my fire button that's only available while aiming,
[17:33] and when the player begins aiming, I'll update which controls are visible,
[17:37] revealing the fire button and hiding everything else.
[17:42] I can even use my controls to reflect details about the state of the game.
[17:46] Here I'm using my fire button to visually represent a cooldown or
[17:49] when that action will be available to use again.
[17:53] And of course, when I show my menu, I hide all my controller buttons completely.
[17:58] It's crucial that your menus respond to touch.
[18:01] Virtual controls cover up content and make navigating difficult,
[18:05] navigating menus slow and difficult.
[18:07] No one wants to use a virtual controller to interact with buttons that are right
[18:11] in front of them.
[18:14] At this point, I've created a great touch control scheme,
[18:17] but there's one final missing piece feedback.
[18:21] Touch screens don't have the tactile feedback of physical controls,
[18:25] so you need to provide feedback in other ways.
[18:28] It's extremely important that any touch control you create has a press.
[18:32] State press states give the player confidence that they've pressed a button,
[18:37] and without them, controls feel unresponsive and dead.
[18:41] This could be as simple as darkening or highlighting buttons when pressed,
[18:44] but in the context of a busy game,
[18:46] you might want to draw visual effects like a glow outside of the bounds
[18:49] of your control. This helps provide feedback even
[18:53] when a finger is covering the button itself.
[18:55] You can also theme these effects to better integrate them into the visual
[18:58] style of your game.
[19:02] Sound and haptics are another great form of feedback,
[19:04] and can even go beyond the feel of a simple button press.
[19:07] You can add subtle haptics on, touch down,
[19:09] and touch up to provide a sense of responsiveness.
[19:12] In addition to designing sound
[19:14] and haptics for the in-game actions that your controls perform.
[19:19] With that final step of adding feedback to my controls,
[19:22] I've totally overhauled the input scheme
[19:24] and made something that will really shine on a touch screen.
[19:28] I hope all of this guidance helps you create an incredible handheld
[19:31] experience for your games.
[19:33] Following these simple techniques,
[19:35] things you might have seen as obstacles to handheld gaming are easily avoided
[19:38] with smart design decisions.
[19:41] With the right design, handheld gaming doesn't have to be a compromise.
[19:45] And importantly for developers, it doesn't have to be difficult either.
[19:50] Thank you everyone. I’ll hand it back to Charlyn.

## Code

Not available on page
