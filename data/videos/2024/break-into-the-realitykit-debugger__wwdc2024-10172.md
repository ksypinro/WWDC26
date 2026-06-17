---
source_url: "https://developer.apple.com/videos/play/wwdc2024/10172/"
video_id: "wwdc2024-10172"
title: "Break into the RealityKit debugger"
year: 2024
fetched_at: "2026-06-17T14:49:54+00:00"
---

# Break into the RealityKit debugger

## Title

Break into the RealityKit debugger

## Description

Meet the RealityKit debugger and discover how this new tool lets you inspect the entity hierarchy of spatial apps, debug rogue transformations, find missing entities, and detect which parts of your code are causing problems for your systems.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2024/10172/4/F5FD7DC0-A6BA-481C-B21E-AE269E0B8A1E/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 23 | [Open](https://developer.apple.com/videos/play/wwdc2024/10172/?time=0) |
| 0:23 | Agenda | 23 | 53 | [Open](https://developer.apple.com/videos/play/wwdc2024/10172/?time=23) |
| 0:53 | Prepare for the Journey | 53 | 101 | [Open](https://developer.apple.com/videos/play/wwdc2024/10172/?time=53) |
| 1:41 | Meet the RealityKit debugger | 101 | 160 | [Open](https://developer.apple.com/videos/play/wwdc2024/10172/?time=101) |
| 2:40 | Transform the BOTanist | 160 | 242 | [Open](https://developer.apple.com/videos/play/wwdc2024/10172/?time=160) |
| 4:02 | Traverse hierarchy issues | 242 | 440 | [Open](https://developer.apple.com/videos/play/wwdc2024/10172/?time=242) |
| 7:20 | Address bad behaviors | 440 | 652 | [Open](https://developer.apple.com/videos/play/wwdc2024/10172/?time=440) |
| 10:52 | Find what's missing | 652 | 1124 | [Open](https://developer.apple.com/videos/play/wwdc2024/10172/?time=652) |
| 18:44 | Embrace uniqueness | 1124 | 1354 | [Open](https://developer.apple.com/videos/play/wwdc2024/10172/?time=1124) |
| 22:34 | Wrap up | 1354 | 1450 | [Open](https://developer.apple.com/videos/play/wwdc2024/10172/?time=1354) |

## Resources

- [Forum: Developer Tools & Services](https://developer.apple.com/forums/topics/developer-tools-and-services?cid=vf-a-0010)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10172/4/F5FD7DC0-A6BA-481C-B21E-AE269E0B8A1E/downloads/wwdc2024-10172_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10172/4/F5FD7DC0-A6BA-481C-B21E-AE269E0B8A1E/downloads/wwdc2024-10172_sd.mp4?dl=1)

## Related Video Links

- **WWDC24**: [Discover RealityKit APIs for iOS, macOS, and visionOS](https://developer.apple.com/videos/play/wwdc2024/10103)

## Summary

Not available on page

## Transcript

[00:06] Hey, I’m Jeremiah!
[00:08] I make developer tools that help you
[00:10] make awesome spatial apps and games.
[00:12] Today, I want to talk about some of the common bugs
[00:14] that might creep into your RealityKit apps.
[00:17] And in the process,
[00:18] I’ll introduce you to the RealityKit debugger -
[00:21] a new tool that helps you catch them.
[00:23] We’ll begin with a quick tour of the RealityKit Debugger,
[00:27] which we will then use to inspect an app and track down some bugs.
[00:31] We’ll traverse entity hierarchies,
[00:33] in search of unexpected transformations;
[00:36] address bad behaviors in our systems,
[00:39] by exposing the mistakes in our components;
[00:42] we’ll find missing content, when we overcome some rendering pitfalls;
[00:46] and finally, I’ll share some tips & tricks
[00:49] for adapting the RealityKit Debugger to the uniqueness of your app.
[00:54] Are you ready?
[00:55] Then let’s begin!
[00:57] With RealityKit you can build jaw-dropping 3D apps,
[01:00] and deploy them to iOS, macOS and visionOS.
[01:03] Like the Botanist sample you might have seen
[01:05] with those cute robots tending to plants.
[01:08] But rushing around all day, carrying those big backpacks...
[01:12] That’s hard work!
[01:13] And sometimes...
[01:15] Even a robot needs a spot to just kick back and chill.
[01:18] A space to meet friends, enjoy premium oils,
[01:21] have a dance, the robot of course, and generally just let off some steam.
[01:25] So, for this session,
[01:26] we’ll be extending the BOTanist sample with a chill out mode.
[01:30] I’ve been working on a prototype that transforms the garden into a club.
[01:34] But I’m not quite ready to open the doors,
[01:37] as there’s still a bunch of bugs running amok.
[01:39] Let’s use the RealityKit debugger to track them down.
[01:43] The RealityKit Debugger takes a 3D snapshot of your running app,
[01:46] and loads it in Xcode for you to explore.
[01:50] From the debug area, on the bottom of your screen,
[01:52] click the “Capture Entity Hierarchy” button to begin.
[01:57] When the snapshot completes,
[01:59] captured RealityKit scenes are listed in the debug navigator on the left.
[02:04] Selecting a scene,
[02:05] displays its entity hierarchy in an adjacent outline view.
[02:11] It also reconstructs the content in a 3D viewport.
[02:16] Selecting an entity in the hierarchy or the viewport,
[02:19] displays its properties,
[02:21] and those of its components, in an inspector on the right.
[02:26] There’s also an inspector to show statistics
[02:28] about the currently selected hierarchy.
[02:31] The RealityKit Debugger fits into your existing Xcode workflow,
[02:35] and exposes new insights that make your 3D development experience
[02:38] more productive, and enjoyable.
[02:41] Now, with our new tool in hand, let’s go and fix up this club.
[02:46] The code patch for transforming the sample is pretty big.
[02:51] So, if you want to follow along, download the ClubView Swift file,
[02:55] drag it into your Xcode project, and include it in your target.
[02:58] We then need to make two small changes.
[03:02] First, we define a new volumetric scene for the club.
[03:05] And add this to the body of the BOTanistApp.
[03:10] Second, we need a button to open the club.
[03:12] I added it to the body of the RobotView,
[03:15] next to the existing button to “Start Planting”.
[03:18] We can now build and run our app to the visionOS simulator.
[03:24] Once the app launches, it will open on the Robot View.
[03:27] Rather than create a robot, we click the disco ball, to sneak into the club.
[03:33] We can use the camera controls to move in closer.
[03:39] I’ve modified many of the existing assets in the scene,
[03:41] like transforming planters into teleporters.
[03:44] I’ve also generated some new entities from scratch, like the disco ball.
[03:48] That’s currently looking a little wonky.
[03:50] Let’s inspect our scene and find out why.
[03:54] In Xcode, launch the RealityKit Debugger,
[03:57] using the button in the debug area.
[04:04] Before we dive in, let’s take a moment to consider,
[04:07] how Transformation hierarchies work.
[04:09] When you place content in a 3D scene, you set a position, orientation and scale.
[04:15] One of the common bugs you might encounter,
[04:17] is having that content not appear, where you set it.
[04:21] This usually happens because,
[04:23] the final placement of an entity is actually a combination
[04:26] of its own transformations and those of all of its ancestors.
[04:30] This often leads to an entity exhibiting a transform
[04:33] that you only wanted applied to a single entity.
[04:36] I suspect, this is what is happening with our Disco Ball.
[04:39] Let’s confirm that using the RealityKit Debugger.
[04:44] In the debug navigator, expand the scene wrapper
[04:47] and select the RealityKit content.
[04:49] This will open that scene in the Debugger.
[04:53] At this point, we can hide the navigators
[04:55] and debug area to give us some more space to work with.
[05:01] In the viewport, double click on the Disco Ball to select and center it.
[05:06] The main viewport shows us entities, as they appear in our scene,
[05:10] with the transformations from their ancestors applied.
[05:13] Selecting an entity in the viewport,
[05:16] also selects it in the Entity Hierarchy, and the entity inspector.
[05:20] Our currently selected entity is named Outline.
[05:24] This entity displays the lines on the disco ball.
[05:27] In the Entity Inspector, there is a smaller secondary viewport.
[05:31] This viewport, previews the ModelComponent
[05:33] of the entity without any transformations applied.
[05:37] The Outline entity is undistorted in the preview,
[05:41] so the problem is not caused by its mesh.
[05:44] Also, the Transform component for this entity,
[05:47] visible below the preview window, has uniform scale values of 1.
[05:52] So the entity is not distorting itself.
[05:55] The problem is likely inherited from its ancestors.
[05:59] Lets traverse the hierarchy to find the rogue transformation.
[06:03] In the entity hierarchy click on the parent, the Background entity.
[06:08] In the inspector, both the preview viewport
[06:10] and the Transform component,
[06:12] show that this entity is also not producing the distortion.
[06:16] In the hierarchy, let’s click on its parent,
[06:19] the Support entity.
[06:23] In the inspector, notice the Support entity
[06:26] has a large scale value along the Y axis of its Transform component.
[06:31] The fact that we’re scaling this entity to achieve a desired shape is not wrong.
[06:35] The mistake here, is that we’re unintentionally,
[06:38] applying this scaling to all of its descendants.
[06:42] Making the Support and the “Background” siblings,
[06:45] rather than parent and child, will fix the problem.
[06:50] They will still look connected in the scene
[06:52] but the transform of the support will no longer affect the ball.
[06:56] Let’s re-run our app,
[06:58] enter the club, and check out the result.
[07:08] Using the RealityKit Debugger to traverse our scene hierarchy,
[07:11] we were able to find the rogue transformation
[07:13] that was squishing our entity.
[07:15] And fix it by changing its parent.
[07:18] Now we can have a ball.
[07:20] The transformed club is starting to look the part.
[07:23] And now it’s time to bring some of these objects to life.
[07:26] RealityKit uses an Entity Component System, ECS approach
[07:30] to object and behavior management.
[07:33] We characterize entities by assigning them various components,
[07:36] that can hold data.
[07:38] We then make systems that perform updates
[07:40] on entities that have specific components.
[07:43] If an entity’s components are misconfigured or missing,
[07:47] then the behavior of the system is unpredictable.
[07:50] Let’s head back to the club, so I can show you an example.
[07:56] I’ve transformed all the planters in the club into teleporters.
[08:00] The Teleportation System should have started spawning robots
[08:03] but nobody is showing up.
[08:05] Let's break into the debugger to work out why.
[08:14] Let me first explain how the Teleportation System works.
[08:19] The system stores its data in a Control Center Component.
[08:22] Every update, our system decreases a countdown value.
[08:26] When the countdown value reaches 0,
[08:28] it finds all entities in the scene with a TeleporterComponent.
[08:32] And picks a random one.
[08:34] It then spawns a robot at that position.
[08:37] The counter is reset, and the process repeats until the club is at capacity.
[08:42] Let’s switch over to the Debugger,
[08:44] and inspect these components.
[08:48] My first suspicion is that I’ve forgotten to add Teleporter Components
[08:51] to the Teleporter Entities.
[08:53] This would cause us to never find a teleporter
[08:56] and so have nowhere to spawn from.
[08:58] With the RealityKit Debugger this is easy to confirm.
[09:01] In the entity hierarchy,
[09:03] expand the Bot Club and the Teleportation Center,
[09:06] and double-click the first Teleporter.
[09:11] In the Entity inspector,
[09:13] notice that there is actually a Teleporter Component.
[09:16] Let’s check the other two teleporters to be sure.
[09:23] They also have their Teleporter components.
[09:26] So, maybe the problem is the Control Center.
[09:29] In the hierarchy, select the parent entity, the Teleportation Center.
[09:37] Let’s examine the properties of the control center component,
[09:42] what sticks out to me, is the countdown value.
[09:46] Notice that it matches the initial value.
[09:48] The RealityKit debugger captures the app state at the moment you hit pause,
[09:53] so this value should have changed if our system was working.
[09:57] For some reason, the control center component is not being updated.
[10:01] Let’s inspect the code and work out why.
[10:05] In each update,
[10:06] I decrease the countdown value in the control center component.
[10:09] I then...
[10:11] Ah, I was going to say I saved the updated component back to the entity,
[10:15] but looks like I forgot that step.
[10:18] Let’s add the missing step and re-run the app.
[10:21] This is a common mistake.
[10:23] Modified components need to be assigned back to their entity.
[10:27] Let’s switch over to the simulator and find out if that solved it.
[10:32] With the RealityKit debugger,
[10:33] we tracked down and fixed a badly behaving system.
[10:36] We can now return to the club, and wait for a visitor.
[10:41] I really hope we get some customers soon.
[10:43] The rent on this place?
[10:45] Astronomical!
[10:46] Hey!
[10:47] Our first guest just phased in.
[10:53] We now have robots teleporting in, but there’a a problem!
[10:57] There are supposed to be bottles of oil on the counter,
[11:00] but they aren’t in sight.
[11:01] I thought I restocked them.
[11:03] If we don’t find them soon, these bots will stop dancing,
[11:07] and this place is going to grind to a halt.
[11:10] I suspect they’ve been hidden by the renderer.
[11:12] Let me explain!
[11:14] 3D renderers like RealityKit achieve their performance in part,
[11:18] by being selective of what they spend time rendering.
[11:21] For example, something might be far away
[11:23] or maybe it’s too close,
[11:25] occluded by other content,
[11:27] or have its opacity set too low.
[11:29] It might be looking for an ARKit anchor,
[11:32] or even missing its assets entirely.
[11:34] In all these cases, and many others, our content will not be rendered.
[11:38] And working out why, is often a process of elimination.
[11:44] Using Reality Compose Pro to prepare, test and package our assets,
[11:49] can help to avoid these issues.
[11:51] But if you still end up losing content,
[11:53] then the RealityKit debugger can help you find it.
[11:57] Let’s switch over to it now,
[11:58] and try to solve the case of the missing bottles.
[12:03] Double-click the counter in the viewport,
[12:05] and adjust your camera to get a nice close up.
[12:09] Yeah, that looks good.
[12:11] On the counter, there should be nine green bottles of the finest oil.
[12:15] But there’s currently only one, and even that is not rendering correctly.
[12:19] Lets work out why.
[12:21] In the entity hierarchy, expand the Counter and BottleGroup,
[12:25] and select the first bottle.
[12:30] An entity’s selection highlight is visible
[12:33] even when the entity itself is occluded by other entities,
[12:37] In this case, it reveals that this bottle is there,
[12:41] but it is under the counter.
[12:43] This is confirmed by the inspector,
[12:45] where the bottle’s Transform component,
[12:47] has a negative value in the Y direction.
[12:50] This is an easy fix that we’ll make later.
[12:52] For now, let’s move on and investigate the next problem.
[12:57] Pick bottle 2 in the hierarchy.
[13:01] Notice that there is no selection highlight in view.
[13:05] If we double-click the entity in the hierarchy,
[13:07] it will focus the camera on it.
[13:11] Oh, it’s really far out.
[13:13] So far in fact, that it exceeds our scene’s bounds,
[13:16] as indicated by the yellow box.
[13:19] Because of this, it will be clipped by the renderer, and never shown.
[13:23] Like the first bottle, the solution here, will be to correct the translation.
[13:30] Let’s continue.
[13:31] In the hierarchy, double-click the third bottle to select and focus it.
[13:37] Wow! The bottle is so big, that we were actually inside it.
[13:42] The triangles that make up a mesh,
[13:43] are usually only visible on one side.
[13:46] So from inside the mesh, it is often not visible at all.
[13:50] Reducing the scale of this object will fix our problem.
[13:55] We’re quite far from the counter now, so in the hierarchy,
[13:58] let’s double-click on bottle number 4, to fly back in.
[14:02] Notice, that in the hierarchy, alongside bottle 4, there is an icon.
[14:07] This lets us know that the entity is not active.
[14:10] Entities that are not active will not be rendered.
[14:13] Inspecting its components can help us discover what's wrong.
[14:18] Unlike the previous bottles, this one has an OutOfStock component.
[14:22] I use this component to tag out of stock items, and hide them.
[14:26] So, this not being rendered is actually the intended behavior.
[14:31] Let’s continue on to bottle 5.
[14:37] The inspector for this bottle, reveals another unexpected component.
[14:41] An Anchoring component.
[14:43] This is actually some legacy code from an early prototype
[14:46] where I wanted to add dinner service at the club.
[14:49] Looks like I forgot to remove the component,
[14:51] when I removed the feature.
[14:53] The presence of an Anchoring component
[14:55] without a matching ARKit anchor in the scene,
[14:58] stops the entity from being rendered.
[15:01] Let’s move on to bottle 6.
[15:05] In the viewport, there is no selection outline, just an axis.
[15:09] This means there is no model component on the entity,
[15:12] which we can also confirm in the inspector.
[15:15] Maybe it failed to load, or maybe we attached it to the wrong entity.
[15:19] We can’t tell which from here, so we’d need to check our code later.
[15:23] But we know what the problems is and where to focus.
[15:28] Moving on to Bottle 7.
[15:33] This is not visible in the main viewport, nor the preview viewport -
[15:37] this means, it is likely a ModelComponent issue.
[15:39] The selection shape in the main viewport looks accurate.
[15:43] This leads me to suspect that the mesh is ok,
[15:46] and the issue is with the material.
[15:48] Let’s expand and inspect the properties of the material in the ModelComponent
[15:57] This material is setup to be semi-transparent,
[16:00] but also has an opacity threshold of 1.
[16:03] My misconfiguration is effectively telling the engine
[16:06] that any parts of the model
[16:07] with an opacity less than 1 should not be rendered,
[16:10] but to also set all parts of the model to have an opacity less than one.
[16:14] The result is that the whole bottle is invisible.
[16:19] The next bottle, number 8, is actually visible.
[16:22] Well, part of it.
[16:25] In the inspector, I don’t notice anything obviously wrong.
[16:28] For situations like this,
[16:30] the RealityKit debugger gives us some additional displays
[16:33] that help us spot problems we might otherwise miss.
[16:37] In the preview viewport,
[16:39] use the far right dropdown to change the rendering mode.
[16:42] Lets select the first option to visualize Normals.
[16:46] This colors the object using the normal value at each point.
[16:50] The normal value indicates the direction a surface faces,
[16:54] and is used in lighting and rendering calculations.
[16:57] This might seem intimidating at first,
[17:00] but if we switch between this and a known good bottle like Bottle 1,
[17:05] we can observe that something is, a mess in our mesh.
[17:09] Errors like this are usually found in imported assets
[17:13] and need to be fixed in a 3D content creation tool.
[17:18] Ok, one more to go.
[17:20] Select bottle 9.
[17:22] Oh, there is no bottle 9.
[17:24] I probably forgot to add it to the scene.
[17:27] I can confirm this by using the filter bar
[17:30] at the bottom of the hierarchy view,
[17:32] and showing only entities whose name contains BT.
[17:39] As expected, it’s not in the scene.
[17:43] We sped through a lot of issues here, so I’ll quickly recap.
[17:46] The first few bottles we couldn’t see
[17:48] because their transforms caused them to be occluded, clipped or inside out.
[17:53] One bottle was hidden because we disabled it,
[17:55] while another bottle was hidden because it was missing its anchor.
[17:59] We had a bottle with a broken mesh, one missing its mesh,
[18:02] and one was being made invisible by a misconfigured material.
[18:06] And one we just forgot to add to the scene.
[18:09] My bottle creation code included a lot of errors due to copy and pasting.
[18:14] So I’m going to replace it with a single creation loop.
[18:18] Positioning and setting up 3D assets directly in code is challenging,
[18:23] so I would recommend preparing scene layout
[18:25] in Reality Composer Pro whenever possible.
[18:28] Let’s re-run the app and enter the club.
[18:35] Using the various tools in the debugger,
[18:37] we were able to find our missing bottles.
[18:39] Our counter is now fully stocked with oil.
[18:42] And we can move smoothly on.
[18:45] From rogue transformations,
[18:47] through to misconfigured components,
[18:49] and rendering gotchas,
[18:50] we’ve already covered many of the common problems
[18:52] you might encounter when building your own apps.
[18:55] But many parts of an app are unique.
[18:58] And as they grow in complexity,
[18:59] so too do the challenges in debugging them.
[19:02] However, you can leverage the flexibility of ECS,
[19:05] to customize the RealityKit Debugger experience.
[19:08] Let me show you how.
[19:11] This is our Dance System.
[19:12] It works through a collection of invisible attractor entities,
[19:16] that are positioned around the dance floor.
[19:18] When a Newcomer teleports into the club,
[19:20] it is targeted by a vacant attractor.
[19:23] And each update it is driven closer in.
[19:26] Once our friend reaches an attractor,
[19:28] the motivator kicks in and they begin to dance.
[19:31] But you may have noticed that something is up.
[19:34] A Robot teleports in, but they just stand there,
[19:37] not moving towards our attractors.
[19:40] Let's build some RealityKit debug-ability into this system.
[19:45] First, we’ll add basic model entities to the scene
[19:49] to visualize the invisible attractors.
[19:51] We’ll give each a custom component
[19:53] to store the values we want to present in the inspector,
[19:56] such as the attractor state.
[19:59] And we’ll group these under a single invisible entity,
[20:01] so none of this shows up during play.
[20:04] We’ll also give this parent entity a custom component,
[20:07] to display information about the system as a whole.
[20:12] This is a simplified version of the code,
[20:14] with the full version already included in the ClubView swift file.
[20:18] It seems like a lot, but it’s just using standard RealityKit.
[20:22] Entities, components and systems.
[20:25] The only odd thing you might notice
[20:28] is that I’ve placed all this inside a debug compilation block.
[20:32] This ensures that the code will be complied out of the released app,
[20:36] and means I don’t need to worry about the performance implications.
[20:40] With our new debug system in place, let’s now run the app,
[20:44] wait for a robot to appear, and break into the debugger.
[20:50] In the hierarchy, find and select the " Dance System entity".
[20:56] Notice that the properties of our debug component appear in the inspector.
[21:00] The RealityKit debugger can display most of the types
[21:03] you’ll regularly use in your apps.
[21:05] You can utilize this in straightforward ways such as displaying counters
[21:09] or more creative ways such as display a swift chart
[21:12] by saving it as a UIImage property.
[21:15] This new debug component helps us spot the problem in our dance system.
[21:19] All of our attractors are in the attracting state,
[21:23] which shouldn’t be possible.
[21:25] Another way we can observe this, is with our visualizations.
[21:28] In the entity hierarchy, secondary-click the " Dance System entity"
[21:33] to open the context menu and toggle visibility.
[21:39] Our visualization shows us the state of each attractor.
[21:42] And indeed, they are all orange,
[21:44] which is the color we used to indicate the attracting state.
[21:47] A robot is only meant to be targeted by a single attractor.
[21:51] When a robot teleports in, we tag it with a Newcomer component,
[21:55] and remove that tag when it is targeted by an attractor.
[21:58] Let’s select one of our debug visualizations
[22:01] to inspect its debug component.
[22:06] We set up this component to store a reference to the target robot,
[22:10] which the RealityKit debugger converts into a link.
[22:13] Let’s click on it to find our target.
[22:18] Inspecting the Robot’s components reveals the problem.
[22:21] It still has its newcomer component,
[22:23] which should have been removed when it was first targeted.
[22:27] Since it wasn’t, every attractor finds this same robot,
[22:30] and attempts to attract it,
[22:32] and the robot, overwhelmed by choice, is frozen.
[22:37] With the problem identified, we can now head to the code to fix it.
[22:42] In the dance system when the target is set,
[22:44] I should be removing the Newcomer component, but I’m not.
[22:48] Let’s add the code to do that.
[22:50] Then re-run our app.
[22:53] This type of bug is easy to fix, but can be tricky to track down,
[22:56] especially as we increase the complexity of our systems and the scale of the app.
[23:01] But by leveraging those same systems to build visualizations,
[23:04] and using custom components to add inspectors,
[23:07] we can ensure that our developer experience
[23:09] is just as enjoyable
[23:10] as the experiences we build for our players,
[23:13] and our robots.
[23:15] With that, let’s finally open up our club and enjoy our success.
[23:34] With the help of the RealityKit debugger,
[23:36] we were able to track down and fix issues in our entity hierarchies and components.
[23:41] And Leveraging the flexibility of ECS,
[23:43] we added visualizations and custom inspectors.
[23:46] So that we could better debug the unique parts of our app.
[23:50] We’ve covered a lot in this session!
[23:52] So now, like our robot friends, I’m off to go and chill.

## Code

### 2:45 - ClubView

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10172/?time=165)

```swift
/*
Abstract:
The full club patch. SwiftUI view, state, extensions and helpers.
*/

import SwiftUI
import RealityKit
import OSLog
import BOTanistAssets
import Combine
import Charts

struct ClubView: View {
    @State var state = ClubViewState()
    
    var body: some View {
        ZStack {
            RealityView { content in
                state.loadEnvironment()
                
                state.rootEntity.scale = SIMD3<Float>(repeating: 0.5)
                
                content.add(state.rootEntity)
            } update: { updateContent in
                if !state.doorSupervisor.doorsOpen {
                    state.transformIntoClub(content: updateContent)
                }
            }
        }
    }
}

@Observable
@MainActor
final public class ClubViewState: Sendable {
    let rootEntity = Entity()
    
    private var loadedEnvironmentRoot: Entity?
    private var robotRevolutionController: Entity?
    private var host: Entity?
    
    private(set) var doorSupervisor: DoorSupervisor {
        get {
            rootEntity.components[DoorSupervisor.self]!
        } set {
            rootEntity.components[DoorSupervisor.self] = newValue
        }
    }
    
    init() {
        RevolvingSystem.registerSystem()
        HoverSystem.registerSystem()
        TeleportationSystem.registerSystem()
        DanceMotivationSystem.registerSystem()
        
        rootEntity.name = "The B0T Club"
        rootEntity.components[DoorSupervisor.self] = DoorSupervisor(capacity: 9)
    }
    
    /// Load the existing garden assets
    func loadEnvironment() {
        guard loadedEnvironmentRoot == nil else {
            return
        }
        
        if let environment = try? Entity.load(named: "scenes/volume", in: BOTanistAssetsBundle) {
            environment.name = "Environment"
            self.loadedEnvironmentRoot = environment
            
            rootEntity.addChild(environment)
        }
    }
    
    /// Renovate the loaded environment to build our club
    func transformIntoClub(content: RealityViewContent) {
        guard !doorSupervisor.doorsOpen else {
            return
        }
        
        // Build a teleportation center and use it to spawn robots
        addTeleportationCenterToTheClub()
        
        // Haphazardly clean up the space by hiding anything un-club-like
        hideStuffInTheEnvironment()
        
        // Polish that floor and add some spin
        addRevolvingDanceFloorToTheClub()
        
        // Keep the robots moving in an orderly fashion
        addRobotRevolutionControllerToTheClub()
        
        // Install some attractors to entice robots to the dance floor
        addDanceFloorAttractors()
        
        // Set the mood
        addSpotlightsToTheClub()
        
        // Stock up on oil to keep the moves smooth
        addCounterToTheClub()
        
        // And add a huge Disco Ball, because...
        addDiscoBallToTheClub()
        
        // Let the party begin
        openDoors()
    }
    
    /// Construct a Teleportation Center and add it to the Club's root entity
    private func addTeleportationCenterToTheClub() {
        let teleportationCenter = Entity()
        teleportationCenter.name = "Teleportation Center"
        rootEntity.addChild(teleportationCenter)
        
        // Liven up the planters to look more like teleporters
        let positions: [SIMD3<Float>] = [[0.128, 0, 0.14], [-0.255, 0, 0.23], [0.05, 0, -0.17]]
        let colors: [(UIColor, UIColor)] = [(.green, .yellow), (.magenta, .purple), (.cyan, .blue)]
        for index in 0...2 {
            if let teleporter = rejigPlanter(identifier: String(index + 1), position: positions[index], colors: colors[index]) {
                teleportationCenter.addChild(teleporter)
            }
        }
        
        // Create a Control Center and provide a closure to handle robot spawning
        let teleportationControlCenter = ControlCenterComponent(
            initialValue: 10,
            interval: 5,
            rootEntity: rootEntity) { teleporter in
                self.spawnRobot(from: teleporter)
                self.countVisitor()
                
                // Have the host say hello
                if let hostCharacter = self.host?.components[AutomatonControl.self]?.character {
                    hostCharacter.transitionToAndPlayAnimation(.idle)
                    hostCharacter.transitionToAndPlayAnimation(.wave)
                }
        }
        
        // Assign the new control center component to the teleportation center entity
        teleportationCenter.components[ControlCenterComponent.self] = teleportationControlCenter
    }
    
    /// Transforms the visuals of the planters to look more teleporter-y
    private func rejigPlanter(identifier: String, position: SIMD3<Float>, colors: (UIColor, UIColor)) -> Entity? {
        if let rim = rootEntity.findEntity(named: "heroPlanter_rim_\(identifier)"),
           let dirt = rootEntity.findEntity(named: "dirt_hero_\(identifier)"),
           let rimModelComponent = rim.components[ModelComponent.self],
           var dirtModelComponent = dirt.components[ModelComponent.self] {
            // Apply the luminous material from the rims to the dirt (trust me it will look cool).
            dirtModelComponent.materials = rimModelComponent.materials
            dirt.components[OpacityComponent.self] = OpacityComponent(opacity: 0.7)
            dirt.components[ModelComponent.self] = dirtModelComponent
        }
        
        // Make a teleporter container entity
        let teleporter = Entity()
        teleporter.name = "Teleporter-T\(identifier)"
        teleporter.position = position
        teleporter.components[TeleporterComponent.self] = TeleporterComponent()
        
        // Add a particle emitter
        let radius: Float = 0.035
        var particleEmitter = ParticleEmitterComponent.Presets.teleporter
        particleEmitter.emitterShapeSize = .init(repeating: radius)
        particleEmitter.mainEmitter.color = .constant(.random(a: colors.0, b: colors.1))
        
        let particleEntity = Entity()
        particleEntity.orientation = .init(angle: -.pi / 2, axis: [1, 0, 0])
        particleEntity.components[ParticleEmitterComponent.self] = particleEmitter
        particleEntity.name = "Photons"
        particleEntity.scale = .init(repeating: 1)
        teleporter.addChild(particleEntity)
        
#if DEBUG
        // Add a debug marker in case we want to visually inspect this in the RealityKit Debugger
        teleporter.addDebugMarker(radius: radius, color: colors.0)
#endif
        
        return teleporter
    }
    
    /// adds a random robot to the club root, positioned at the provided point
    private func spawnRobot(from spawnPoint: Entity) {
        guard let robotCharacter = randomRobot() else {
            logger.error("Robot creation malfunction 🤖💥")
            return
        }
        
        let guest = Entity()
        
        guest.addChild(robotCharacter.characterParent)
        guest.position = spawnPoint.position(relativeTo: rootEntity)
        guest.components[Newcomer.self] = Newcomer()
        guest.components[AutomatonControl.self] = AutomatonControl(character: robotCharacter)
        
        rootEntity.addChild(guest)
        
        // Play a little flashy burst on the particle emitter
        if let particles = spawnPoint.findEntity(named: "Photons") {
            var component = particles.components[ParticleEmitterComponent.self]
            component?.burst()
            particles.components[ParticleEmitterComponent.self] = component
        }
    }
    
    /// misuses AppState as a robot factory - don't try this at home, or do, but don't ship it!
    private func randomRobot() -> RobotCharacter? {
        let robotMaker = AppState()
        
        // Use offsets from the loaded animation rig, with some random parts
        guard let skeleton = robotMaker.robotData.meshes[.body]?.findEntity(named: "rig_grp") as? ModelEntity else {
            logger.error("Failed to find a robot animation rig... all dancing in cancelled ❌🕺")
            return nil
        }
        
        robotMaker.randomizeSelectedRobot()
        
        guard let head = robotMaker.robotData.meshes[.head]?.clone(recursive: true),
              let body = robotMaker.robotData.meshes[.body]?.clone(recursive: true),
              let backpack = robotMaker.robotData.meshes[.backpack]?.clone(recursive: true) else {
            fatalError()
        }
        
        let robotCharacter = RobotCharacter(
            head: head,
            body: body,
            backpack: backpack,
            appState: robotMaker,
            headOffset: skeleton.pins["head"]?.position,
            backpackOffset: skeleton.pins["backpack"]?.position
        )
        
        // Pick a random robot name from the sequence
        robotCharacter.characterParent.name = RobotNames.next
        
        // Remove the character controller and animation state, as we'll manually control these
        robotCharacter.characterParent.components[CharacterControllerComponent.self] = nil
        AnimationState.handlers.removeAll()
        
        // The robots are here to chill, so actually, let's put their backpacks in the cloakroom
        backpack.removeFromParent()
        
        // Say Hi
        robotCharacter.transitionToAndPlayAnimation(.wave)
        
        return robotCharacter
    }
    
    /// Update capacity when we have a visitor
    private func countVisitor() {
        var management = self.doorSupervisor
        management.visitorCount += 1
        self.doorSupervisor = management
    }
    
    /// Find and hide a bunch of stuff in the loaded environment
    private func hideStuffInTheEnvironment() {
        // We used the RealityKit Debugger to identify the names of things we want to hide in the club
        ["setDressing", "MovementBoundaries", "planter_side", "planter_Hero", "planter_Hero_1", "planter_Hero_2", "PlantLightGroup",
         "PlantLightGroup_1", "PlantLightGroup_2", "SidePlanterLights", "pipe_2", "pipe_3", "dirt_coffeeBerry_1", "dirt_coffeeBerry_2",
         "dirt_coffeeBerry_3", "dirt_side"].forEach { name in
            if let entity = rootEntity.findEntity(named: name) {
                entity.removeFromParent()
            }
        }
    }
    
    /// Repurpose some existing bits in the environment to create a makeshift revolving dance floor - if it looks like dirt, that's because it is
    private func addRevolvingDanceFloorToTheClub() {
        guard let dirtFloor = loadedEnvironmentRoot?.findEntity(named: "dirt_end") else {
            return
        }
        
        // Add a revolving container entity
        let revolvingDanceFloor = Entity()
        revolvingDanceFloor.name = "Revolving Dance Floor"
        revolvingDanceFloor.scale = [1, 1, 1]
        revolvingDanceFloor.position = [0, 0.181, 0]
        revolvingDanceFloor.components[RevolvingComponent.self] = RevolvingComponent(relativeTo: rootEntity)
        
        // Polish up the dirt floor
        let geometry = dirtFloor.clone(recursive: false)
        geometry.name = "Dirt Floor"
        geometry.transform = .identity
        geometry.position = [0, 0, 0]
        geometry.scale = dirtFloor.scale(relativeTo: rootEntity)
        
        let polish = geometry.clone(recursive: false)
        polish.name = "Polish Layer"
        polish.position = [0, 0.0004, 0]
        
        if var modelComponent = geometry.components[ModelComponent.self] {
            var polishedFloorMaterial = PhysicallyBasedMaterial()
            
            polishedFloorMaterial.baseColor = .init(tint: .gray)
            polishedFloorMaterial.roughness = .init(floatLiteral: 0.2)
            polishedFloorMaterial.metallic = .init(floatLiteral: 0.8)
            polishedFloorMaterial.blending = .transparent(opacity: .init(floatLiteral: 0.5))
            polishedFloorMaterial.clearcoat = .init(floatLiteral: 0.4)
            
            modelComponent.materials = [polishedFloorMaterial]
            
            polish.components[ModelComponent.self] = modelComponent
        }
        
        // Add it to the revolving container
        revolvingDanceFloor.addChild(geometry)
        revolvingDanceFloor.addChild(polish)
        
        rootEntity.addChild(revolvingDanceFloor)
    }
    
    /// Creates a revolving container entity to keep robots moving in sync with the dance floor
    private func addRobotRevolutionControllerToTheClub() {
        let robotRevolutionController = Entity()
        robotRevolutionController.name = "Robot Revolution Controller"
        robotRevolutionController.components[RevolvingComponent.self] = RevolvingComponent(relativeTo: rootEntity)
        
        rootEntity.addChild(robotRevolutionController)
        
        self.robotRevolutionController = robotRevolutionController
    }
    
    /// Add invisible attractors to the dance floor to position and control robots
    private func addDanceFloorAttractors() {
        guard let robotRevolutionController else {
            logger.error("The Robot Revolution Controller is missing 😱")
            return
        }
        
        // Add a few dance spots on the outside of the club that we know don't obstruct the furniture
        let staticAttractors = Entity()
        staticAttractors.name = "Static Attractors"
        
        let placementRadius: Float = 0.25
        let outerRadius = placementRadius * 0.8
        addDanceFloorAttractor(to: staticAttractors, angle: Angle2D(degrees: 10), placementRadius: outerRadius, name: "Static-A1", variation: 0)
        addDanceFloorAttractor(to: staticAttractors, angle: Angle2D(degrees: 90), placementRadius: outerRadius, name: "Static-A2", variation: 0)
        addDanceFloorAttractor(to: staticAttractors, angle: Angle2D(degrees: 130), placementRadius: outerRadius, name: "Static-A3", variation: 0)
        addDanceFloorAttractor(to: staticAttractors, angle: Angle2D(degrees: 240), placementRadius: outerRadius, name: "Static-A4", variation: 0)
        addDanceFloorAttractor(to: staticAttractors, angle: Angle2D(degrees: 325), placementRadius: outerRadius, name: "Static-A5", variation: 0)
        
        rootEntity.addChild(staticAttractors)
        
        // The remaining center attractors are on the revolving dance floor and can be more randomly positioned
        let innerRingCapacity = doorSupervisor.capacity - 5
        
        let revolvingAttractors = Entity()
        revolvingAttractors.name = "Revolving Attractors"
        
        addDanceFloorAttractors(to: revolvingAttractors, count: innerRingCapacity, placementRadius: placementRadius * 0.3, namePrefix: "Revolving")
        
        robotRevolutionController.addChild(revolvingAttractors)
        
#if DEBUG
        // Add some debug visualizations
        let debugRoot = Entity()
        debugRoot.name = "[Debug] Dance System"
        debugRoot.isEnabled = false
        debugRoot.components[DanceSystemDebugComponent.self] = DanceSystemDebugComponent()
        
        rootEntity.addChild(debugRoot)
        
        let allAttractors = Array(staticAttractors.children) + Array(revolvingAttractors.children)
        
        // Create a new visualization for each attractor
        allAttractors.forEach { attractor in
            if let visualization = Entity.makeDebugMarker(height: 0.08, radius: 0.03, enabled: true) {
                guard let attractorComponent = attractor.components[AttractorComponent.self] else {
                    return
                }
                
                let debugComponent = AttractorDebugComponent(state: attractorComponent.state, attractor: attractor)
                
                visualization.position = [0, 0.04, 0]
                visualization.components[AttractorDebugComponent.self] = debugComponent
                debugRoot.addChild(visualization)
            }
        }
#endif
    }
    
    /// Add multiple dance floor attractors along the circumference of a circle with the specified placementRadius
    private func addDanceFloorAttractors(to danceFloor: Entity, count: Int, placementRadius: Float, namePrefix: String, variation: Float = 0.005) {
        let angleIncrements = 360 / count
        
        for offset in 0..<count {
            let angle = Angle2D(degrees: Double(angleIncrements * offset))
            let name = "\(namePrefix)-A\(offset + 1)"
            addDanceFloorAttractor(to: danceFloor, angle: angle, placementRadius: placementRadius, name: name, variation: variation)
        }
    }
    
    /// Adds a single dance floor attractor at a point on the circumference of a circle with the specified placementRadius
    private func addDanceFloorAttractor(to danceFloor: Entity, angle: Angle2D, placementRadius: Float, name: String, variation: Float = 0.005) {
        let attractor = Entity()
        attractor.name = name
        attractor.components[AttractorComponent.self] = AttractorComponent(club: rootEntity)
        attractor.position = pointOnCircumference(angle: angle, radius: placementRadius, variation: variation)
        danceFloor.addChild(attractor)
    }
    
    /// Adds some revolving spot lights to the club
    private func addSpotlightsToTheClub() {
        let placementRadius: Float = 0.5
        let lightsWrapper = Entity()
        lightsWrapper.name = "Light Rig"
        
        let magentaLight = SpotLight()
        magentaLight.light.color = .magenta
        magentaLight.light.intensity = 500
        var lightPosition = pointOnCircumference(angle: Angle2D(degrees: 0), radius: placementRadius, y: 0.5)
        magentaLight.look(at: .zero, from: lightPosition, relativeTo: rootEntity)
        lightsWrapper.addChild(magentaLight)
        
        let greenLight = magentaLight.clone(recursive: true)
        greenLight.light.color = .green
        lightPosition = pointOnCircumference(angle: Angle2D(degrees: 120), radius: placementRadius, y: 0.5)
        greenLight.look(at: .zero, from: lightPosition, relativeTo: rootEntity)
        lightsWrapper.addChild(greenLight)
        
        let cyanLight = magentaLight.clone(recursive: true)
        cyanLight.light.color = .cyan
        lightPosition = pointOnCircumference(angle: Angle2D(degrees: 240), radius: placementRadius, y: 0.5)
        cyanLight.look(at: .zero, from: lightPosition, relativeTo: rootEntity)
        lightsWrapper.addChild(cyanLight)
        
        lightsWrapper.components[RevolvingComponent.self] = RevolvingComponent(speed: -0.2, relativeTo: rootEntity)
        
        rootEntity.addChild(lightsWrapper)
    }
    
    /// Repurpose some planters to make a counter and stocks with a premium aged oil, and a friendly host
    private func addCounterToTheClub() {
        guard let planter = rootEntity.findEntity(named: "planter_big"),
              let dirt = rootEntity.findEntity(named: "dirt_big") else {
            logger.error("Making the counter failed... too much dancing may now cause rust 🤖")
            return
        }
        
        // Group into a container entity
        let counter = Entity()
        counter.name = "Counter"
        counter.position = [0.333, 0.05, -0.09]
        rootEntity.addChild(counter)
        
        // Repurpose existing assets
        let counterGeometry = Entity()
        counterGeometry.name = "Counter Geometry"
        counterGeometry.addChild(planter, preservingWorldTransform: true)
        counterGeometry.addChild(dirt, preservingWorldTransform: true)
        counterGeometry.scale = [2, 6, 2]
        counterGeometry.position = [-0.3335, -0.15, 0.09]
        counter.addChild(counterGeometry)
        
        var counterTopMaterial = PhysicallyBasedMaterial()
        counterTopMaterial.baseColor = .init(tint: .white)
        counterTopMaterial.roughness = .init(floatLiteral: 0)
        counterTopMaterial.metallic = .init(floatLiteral: 1)
        
        dirt.components[ModelComponent.self]?.materials = [counterTopMaterial]
        dirt.position += [0, 0.001, 0]
        
        // Add a fancy hover rail
        if let rim = rootEntity.findEntity(named: "bottom_rim_1") {
            let hoverRailing = rim.clone(recursive: true)
            hoverRailing.name = "Hover Railing"
            hoverRailing.position = [0, 0.1, 0]
            hoverRailing.scale = rim.scale(relativeTo: rootEntity) * 0.5
            hoverRailing.components[HoverComponent.self] = HoverComponent(from: hoverRailing.position, to: hoverRailing.position + [0, -0.03, 0])
            counter.addChild(hoverRailing)
        }
        
        // Add some bottles to the counter
        let bottles = stockBottles(placementRadius: 0.045)
        counter.addChild(bottles)
        
        // Hide any out of stock items
        for bottle in bottles.children {
            bottle.isEnabled = bottle.components[OutOfStockComponent.self] == nil
        }
        
        // Add a friendly host
        addHostToTheCounter(counter)
    }
    
    /// Adds 9 green bottles of the finest aged oil to the counter (assuming we have them in stock)
    private func stockBottles(placementRadius: Float) -> Entity {
        let bottleRadius: Float = 0.003
        let bottleHeight: Float = 0.022
        let angleIncrement: Float = -12
        let outOfStockBrands: Set = [3]
        
        // Make a wrapper entity
        let bottleGroup = Entity()
        bottleGroup.name = "Bottle Group"
        bottleGroup.position = [0, 0.04, 0]
        bottleGroup.orientation = .init(angle: 180 * (.pi / 180), axis: [0, 1, 0])
        
        // Make a nice green material
        var bottleMaterial = PhysicallyBasedMaterial()
        bottleMaterial.baseColor = .init(tint: .green)
        bottleMaterial.blending = .transparent(opacity: .init(floatLiteral: 0.5))
        
        // A simple cylinder mesh
        let bottleMesh = MeshResource.generateCylinder(height: bottleHeight, radius: bottleRadius)
        
        // Error 1: Content occluded
        let bottle1 = Entity()
        bottle1.name = "BT1"
        bottle1.position = pointOnCircumference(angle: .zero, radius: placementRadius, y: -0.03)
        bottle1.components[ModelComponent.self] = ModelComponent(mesh: bottleMesh, materials: [bottleMaterial])
        bottleGroup.addChild(bottle1)
        
        // Error 2: Content clipped
        let bottle2 = Entity()
        bottle2.name = "BT2"
        bottle2.position = pointOnCircumference(angle: Angle2D(degrees: angleIncrement), radius: 1.6, y: bottleHeight / 2)
        bottle2.components[ModelComponent.self] = ModelComponent(mesh: bottleMesh, materials: [bottleMaterial])
        bottleGroup.addChild(bottle2)
        
        // Error 3: Content inside out
        let bottle3 = Entity()
        bottle3.name = "BT3"
        bottle3.position = pointOnCircumference(angle: Angle2D(degrees: 2 * angleIncrement), radius: placementRadius, y: bottleHeight / 2)
        bottle3.scale = .init(repeating: 650)
        bottle3.components[ModelComponent.self] = ModelComponent(mesh: bottleMesh, materials: [bottleMaterial])
        bottleGroup.addChild(bottle3)
        
        // Error 4: Content not enabled
        let bottle4 = Entity()
        bottle4.name = "BT4"
        bottle4.position = pointOnCircumference(angle: Angle2D(degrees: 3 * angleIncrement), radius: placementRadius, y: bottleHeight / 2)
        bottle4.components[ModelComponent.self] = ModelComponent(mesh: bottleMesh, materials: [bottleMaterial])
        bottle4.components[OutOfStockComponent.self] = OutOfStockComponent()
        bottleGroup.addChild(bottle4)
        
        // Error 5: Content not anchored
        let bottle5 = Entity()
        bottle5.name = "BT5"
        bottle5.position = pointOnCircumference(angle: Angle2D(degrees: 4 * angleIncrement), radius: placementRadius, y: bottleHeight / 2)
        bottle5.components[AnchoringComponent.self] = AnchoringComponent(.plane(.horizontal, classification: .table, minimumBounds: .zero))
        bottle5.components[ModelComponent.self] = ModelComponent(mesh: bottleMesh, materials: [bottleMaterial])
        bottleGroup.addChild(bottle5)
        
        // Error 6: Content missing a mesh
        let bottle6 = Entity()
        bottle6.name = "BT6"
        bottle6.position = pointOnCircumference(angle: Angle2D(degrees: 5 * angleIncrement), radius: placementRadius, y: bottleHeight / 2)
        bottle5.components[ModelComponent.self] = ModelComponent(mesh: bottleMesh, materials: [bottleMaterial])
        bottleGroup.addChild(bottle6)
        
        // Error 7: Content's material misconfigured
        let bottle7 = Entity()
        bottle7.name = "BT7"
        bottle7.position = pointOnCircumference(angle: Angle2D(degrees: 6 * angleIncrement), radius: placementRadius, y: bottleHeight / 2)
        
        var simplifiedBottleMaterial = UnlitMaterial(color: .green.withAlphaComponent(0.5))
        simplifiedBottleMaterial.opacityThreshold = 1
        
        bottle7.components[ModelComponent.self] = ModelComponent(mesh: bottleMesh, materials: [simplifiedBottleMaterial])
        bottleGroup.addChild(bottle7)
        
        // Error 8: Content has a broken mesh
        let alternativeMesh = MeshResource.generateAbnormalCylinder(height: bottleHeight, radius: bottleRadius)
        let bottle8 = Entity()
        bottle8.name = "BT8"
        bottle8.position = pointOnCircumference(angle: Angle2D(degrees: 7 * angleIncrement), radius: placementRadius, y: bottleHeight / 2)
        bottle8.scale = [bottle8.scale.x, bottle8.scale.y, -bottle8.scale.z]
        bottleMaterial.opacityThreshold = 0
        bottle8.components[ModelComponent.self] = ModelComponent(mesh: alternativeMesh, materials: [bottleMaterial])
        bottleGroup.addChild(bottle8)
        
        // Error 9: Content not added to the scene hierarchy
        let bottle9 = Entity()
        bottle9.name = "BT9"
        bottle9.position = pointOnCircumference(angle: Angle2D(degrees: 8 * angleIncrement), radius: placementRadius, y: bottleHeight / 2)
        bottle9.components[ModelComponent.self] = ModelComponent(mesh: bottleMesh, materials: [bottleMaterial])
        bottleGroup.addChild(bottle8)
        
        // FIXME: Bottles are missing from the counter
        
        return bottleGroup
    }
    
    /// Add a host robot to the counter
    private func addHostToTheCounter(_ counter: Entity) {
        // Make a clone of our hero BOTanist
        let robotMaker = AppState()
        
        guard let skeleton = robotMaker.robotData.meshes[.body]?.findEntity(named: "rig_grp") as? ModelEntity else {
            fatalError()
        }
        
        // But use the hover body to best complement the counter
        robotMaker.setMesh(part: .body, name: "body3")
        
        guard let head = robotMaker.robotData.meshes[.head]?.clone(recursive: true),
              let body = robotMaker.robotData.meshes[.body]?.clone(recursive: true),
              let backpack = robotMaker.robotData.meshes[.backpack]?.clone(recursive: true) else {
            fatalError()
        }
        
        let robotCharacter = RobotCharacter(
            head: head,
            body: body,
            backpack: backpack,
            appState: robotMaker,
            headOffset: skeleton.pins["head"]?.position,
            backpackOffset: skeleton.pins["backpack"]?.position
        )
        
        // Remove the character controller and animation state, as we'll manually control these
        AnimationState.handlers.removeAll()
        robotCharacter.characterParent.components[CharacterControllerComponent.self] = nil
        
        // Take off that heavy backpack
        backpack.removeFromParent()
        
        // Setup our host using the character and add it to the counter
        let host = Entity()
        host.name = "Host"
        host.orientation = .init(angle: 300 * (.pi / 180), axis: [0, 1, 0])
        host.position = [0, 0.005, 0]
        host.components[AutomatonControl.self] = AutomatonControl(character: robotCharacter)
        host.addChild(robotCharacter.characterParent)
        counter.addChild(host)
        
        // Have them say Hi
        robotCharacter.transitionToAndPlayAnimation(.wave)
        
        // Save a reference so they can wave later when other bots enter
        self.host = host
    }
    
    /// Generates a disco ball looking entity, makes it revolve and hover, and adds it to the club
    private func addDiscoBallToTheClub() {
        // Add the top level revolving, hovering disco ball entity
        let discoBall = Entity()
        discoBall.name = "Disco Ball"
        discoBall.position = [-0.305, 0.17, 0.02]
        discoBall.components[RevolvingComponent.self] = RevolvingComponent(speed: -0.02, relativeTo: rootEntity)
        discoBall.components[HoverComponent.self] = HoverComponent(from: discoBall.position, to: discoBall.position + [0, 0.02, 0])
        
        rootEntity.addChild(discoBall)
        
        // Add a support beam to hold the disco ball
        var supportMaterial = PhysicallyBasedMaterial()
        supportMaterial.baseColor = .init(tint: .lightGray)
        supportMaterial.roughness = .init(floatLiteral: 0.8)
        supportMaterial.metallic = .init(floatLiteral: 0.8)
        
        let support = ModelEntity(mesh: .generateCylinder(height: 0.01, radius: 0.01), materials: [supportMaterial])
        support.scale = [0.2, 1.8, 0.2]
        support.position = [0, 0.05, 0]
        support.name = "Support"
        
        discoBall.addChild(support)
        
        // Add the shiny ball that is the base of our disco ball
        var backgroundMaterial = PhysicallyBasedMaterial()
        backgroundMaterial.baseColor = .init(tint: .lightGray)
        backgroundMaterial.roughness = .init(floatLiteral: 0)
        backgroundMaterial.metallic = .init(floatLiteral: 1)
        
        let background = ModelEntity(mesh: .generateSphere(radius: 0.05), materials: [backgroundMaterial])
        background.name = "Background"
        
        // FIXME: Unintentionally inheriting an ancestor's transformation
        support.addChild(background)
        
        // Add some detailed lines on top of the background
        var lineMaterial = PhysicallyBasedMaterial()
        lineMaterial.baseColor = .init(tint: .lightGray)
        lineMaterial.sheen = .init(tint: .lightGray)
        lineMaterial.emissiveColor = .init(color: .lightGray)
        lineMaterial.emissiveIntensity = 1
        lineMaterial.triangleFillMode = .lines
        
        let ballOutline = ModelEntity(mesh: .generateSphere(radius: 0.0505), materials: [lineMaterial])
        ballOutline.name = "Outline"
        
        background.addChild(ballOutline)
    }
    
    /// Marks the club as ready
    private func openDoors() {
        var management = self.doorSupervisor
        management.doorsOpen = true
        self.doorSupervisor = management
    }
    
    /// finds a point along the edge of a circle on an XZ-plane, given a radius and y value. Optionally applies some variance.
    private func pointOnCircumference(angle: Angle2D, radius: Float, variation: Float = 0, y: Float = 0) -> SIMD3<Float> {
        .init(
            x: (Float(cos(angle)) * radius) + .random(in: -variation...variation),
            y: y,
            z: (Float(sin(angle)) * radius) + .random(in: -variation...variation)
        )
    }
}

// MARK: Club Management

/// Manages club capacity and ready state
struct DoorSupervisor: Component {
    let capacity: Int
    var doorsOpen = false
    var visitorCount = 0
    
    var hasCapacity: Bool {
        visitorCount < capacity
    }
}

/// Tag to indicate if a retail item is in stock
struct OutOfStockComponent: Component {}

// MARK: Revolution Control

/// Works with the RevolvingSystem to apply a continuous rotation to an entity
struct RevolvingComponent: Component {
    var speed: Float
    var angle: Float
    var axis: SIMD3<Float>
    var relativeTo: Entity?
    
    init(speed: Float = 0.05, initialAngle: Float = 0, axis: SIMD3<Float> = [0, 1, 0], relativeTo: Entity? = nil) {
        self.speed = speed
        self.angle = initialAngle
        self.axis = axis
        self.relativeTo = relativeTo
    }
}

/// Works with the RevolvingComponent to apply a continuous rotation to an entity
@MainActor
class RevolvingSystem: System {
    private static let query = EntityQuery(where: .has(RevolvingComponent.self))
    
    required init(scene: RealityKit.Scene) {}
    
    func update(context: SceneUpdateContext) {
        for entity in context.entities(matching: Self.query, updatingSystemWhen: .rendering) {
            if var revolvingComponent = entity.components[RevolvingComponent.self] {
                let relativeTo = revolvingComponent.relativeTo
                
                revolvingComponent.angle += .pi * Float(context.deltaTime) * revolvingComponent.speed
                entity.setOrientation(.init(angle: revolvingComponent.angle, axis: revolvingComponent.axis), relativeTo: relativeTo)
                
                entity.components[RevolvingComponent.self] = revolvingComponent
            }
        }
    }
}

// MARK: Hover Control

/// Works with the HoverSystem to apply a continuous levitation like bounce to an entity
struct HoverComponent: Component {
    var speed: Float
    var angle: Float
    var from: SIMD3<Float>
    var to: SIMD3<Float>
    
    init(speed: Float = 0.06, angle: Float = 0, from: SIMD3<Float>, to: SIMD3<Float>) {
        self.speed = speed
        self.angle = angle
        self.from = from
        self.to = to
    }
}

/// Works with the HoverComponent to apply a continuous levitation like bounce to an entity
@MainActor
class HoverSystem: System {
    private static let query = EntityQuery(where: .has(HoverComponent.self))
    
    required init(scene: RealityKit.Scene) {}
    
    func update(context: SceneUpdateContext) {
        for entity in context.entities(matching: Self.query, updatingSystemWhen: .rendering) {
            if var hoverComponent = entity.components[HoverComponent.self] {
                
                hoverComponent.angle += .pi * Float(context.deltaTime) * hoverComponent.speed
                
                let range = hoverComponent.to - hoverComponent.from
                let proportion = (sin(hoverComponent.angle) + 1) / 2
                
                entity.position = hoverComponent.from + (proportion * range)
                
                entity.components[HoverComponent.self] = hoverComponent
            }
        }
    }
}

// MARK: Robot Parts

/// A wrapper around a Robot Character that is actually used as an Automaton
struct AutomatonControl: Component {
    var character: RobotCharacter
}

extension RobotCharacter {
    /// manually control the animation transition of a single robot instance
    func transitionToAndPlayAnimation(_ animationState: AnimationState) {
        if self.animationState.transition(to: animationState) {
            playAnimation(animationState)
        }
    }
}

/// A collection of shuffled robot names for our Automatons
@MainActor
enum RobotNames {
    static var count: Int = 0
    static var next: String {
        count += 1
        
        return "Robo-v\(count)"
    }
}

// MARK: Teleportation

/// Works with the TeleportationSystem to control spawning across all teleporters
struct ControlCenterComponent: Component {
    typealias SpawnHandler = (Entity) -> Void
    
    var initialValue: TimeInterval
    var interval: TimeInterval
    var countdown: TimeInterval
    var rootEntity: Entity
    var _spawnHandler: SpawnHandler
    
    init(initialValue: TimeInterval, interval: TimeInterval, rootEntity: Entity, spawnHandler: @escaping SpawnHandler) {
        self.initialValue = initialValue
        self.interval = interval
        self.countdown = initialValue
        self.rootEntity = rootEntity
        self._spawnHandler = spawnHandler
    }
}

/// Represents a single Teleporter in the TeleportationSystem
struct TeleporterComponent: Component {}

/// Works with the ControlCenterComponent to control spawning across all teleporters
@MainActor
class TeleportationSystem: System {
    private static let controlCenterQuery = EntityQuery(where: .has(ControlCenterComponent.self))
    private static let teleporterQuery = EntityQuery(where: .has(TeleporterComponent.self))
    private static let robotQuery = EntityQuery(where: .has(AutomatonControl.self))
    
    required init(scene: RealityKit.Scene) {}
    
    func update(context: SceneUpdateContext) {
        for entity in context.entities(matching: Self.controlCenterQuery, updatingSystemWhen: .rendering) {
            update(controlCenter: entity, context: context)
        }
    }
    
    private func safeToUse(teleporter: Entity, context: SceneUpdateContext) -> Bool {
        let someBotIsStandingToClose = context.entities(matching: Self.robotQuery, updatingSystemWhen: .rendering)
            .contains { entity in
                distance(entity.position(relativeTo: nil), teleporter.position(relativeTo: nil)) < 0.02
            }
        
        return  !someBotIsStandingToClose
    }
    
    private func update(controlCenter controlCenterEntity: Entity, context: SceneUpdateContext) {
        guard var controlCenter = controlCenterEntity.components[ControlCenterComponent.self],
              let clubManager = controlCenter.rootEntity.components[DoorSupervisor.self],
              clubManager.hasCapacity else {
            return
        }
        
        // 1. Decrease countdown, and activate if it reaches zero
        controlCenter.countdown -= context.deltaTime
        if controlCenter.countdown <= 0 {
            
            // 2. Find all the active teleporters and pick a random one
            if let teleporter = context.entities(matching: Self.teleporterQuery, updatingSystemWhen: .rendering).shuffled().first {
                
                // 3. If no other robots are in the way, pass it to the designated spawn method
                if safeToUse(teleporter: teleporter, context: context) {
                    controlCenter._spawnHandler(teleporter)
                }
            }
            
            // 4. Set the delay till the next spawn event
            controlCenter.countdown = controlCenter.interval
        }
        
        // FIXME: Control Center is not being updated
    }
}

extension ParticleEmitterComponent.Presets {
    /// Makes a particle emitter component that looks like a teleporter
    fileprivate static var teleporter: ParticleEmitterComponent {
        var particleEmitter = ParticleEmitterComponent.Presets.rain
        
        particleEmitter.birthLocation = .surface
        particleEmitter.emitterShape = .torus
        particleEmitter.particlesInheritTransform = false
        particleEmitter.fieldSimulationSpace = .global
        particleEmitter.speed = 0.07
        particleEmitter.speedVariation = 0.03
        particleEmitter.radialAmount = 360
        particleEmitter.torusInnerRadius = 0.001
        particleEmitter.emissionDirection = [0, 1, 0]
        particleEmitter.spawnedEmitter = nil
        particleEmitter.burstCount = 5000
        particleEmitter.mainEmitter.opacityCurve = .linearFadeOut
        particleEmitter.mainEmitter.birthRate = 50
        particleEmitter.mainEmitter.birthRateVariation = 10
        particleEmitter.mainEmitter.lifeSpan = 0.5
        particleEmitter.mainEmitter.lifeSpanVariation = 0.01
        particleEmitter.mainEmitter.size = 0.001
        particleEmitter.mainEmitter.sizeVariation = 0.0005
        particleEmitter.mainEmitter.sizeMultiplierAtEndOfLifespan = 0.01
        particleEmitter.mainEmitter.stretchFactor = 10
        particleEmitter.mainEmitter.noiseStrength = 0
        particleEmitter.mainEmitter.spreadingAngle = 0
        particleEmitter.mainEmitter.angle = 0
        
        particleEmitter.spawnedEmitter = nil
        
        return particleEmitter
    }
}

// MARK: Dancing

/// Represents a single Attractor in the DanceMotivationSystem
struct AttractorComponent: Component {
    enum State {
        case vacant
        case attracting
        case motivating
    }
    
    private(set) var state: State = .vacant
    
    var target: Entity?
    var walkSpeed: Float = 0.1
    var interval: TimeInterval = 5
    var countdown: TimeInterval = 5
    var club: Entity?
    
    var isVacant: Bool {
        if case .vacant = state {
            return true
        }
        return false
    }
    
    mutating func setTarget(_ target: Entity) {
        self.target = target
        self.state = .attracting
    }
    
    mutating func targetReached() {
        self.state = .motivating
    }
}

/// Represents a single Robot in the DanceMotivationSystem
struct Newcomer: Component {}

/// Works with the DanceMotivationSystem to provide additional Debug information to the RealityKit Debugger
struct DanceSystemDebugComponent: Component {
    var states: UIImage? = nil
    var vacant: Int = 0
    var attracting: Int = 0
    var motivating: Int = 0
}

/// Provides additional Debug information about a single Attractor in the DanceMotivationSystem to the RealityKit Debugger
struct AttractorDebugComponent: Component {
    var state: AttractorComponent.State
    var attractor: Entity
    var robot: Entity?
}

/// Manages the states of dance floor attractors, the movement of robots and the relationships between them
@MainActor
class DanceMotivationSystem: System {
    private static let attractorQuery = EntityQuery(where: .has(AttractorComponent.self))
    private static let targetQuery = EntityQuery(where: .has(Newcomer.self))
    private static let clubbersQuery = EntityQuery(where: .has(AutomatonControl.self))
    private static let debugRootQuery = EntityQuery(where: .has(DanceSystemDebugComponent.self))
    private static let debugVisualizationsQuery = EntityQuery(where: .has(AttractorDebugComponent.self))
    
    required init(scene: RealityKit.Scene) {}
    
    func update(context: SceneUpdateContext) {
        
        // 1. Check for newcomers at the club who could be enticed to come and dance
        for visitor in context.entities(matching: Self.targetQuery, updatingSystemWhen: .rendering) {
            
            // 2. Randomly pick an attractor
            guard let attractor = context.entities(matching: Self.attractorQuery, updatingSystemWhen: .rendering)
                .filter({ $0.components[AttractorComponent.self]?.isVacant ?? false })
                .randomElement() else {
                return
            }
            
            // 3. Start attracting the visitor
            var attractorComponent = attractor.components[AttractorComponent.self]!
            attractorComponent.setTarget(visitor)
            attractor.components[AttractorComponent.self] = attractorComponent
            
            // FIXME: Stop attractors competing over the same bot
        }
        
        // Let the attractors do their thing and attract visitors to come and dance
        for attractor in context.entities(matching: Self.attractorQuery, updatingSystemWhen: .rendering) {
            guard var attractorComponent = attractor.components[AttractorComponent.self] else {
                continue
            }
            
            switch attractorComponent.state {
            case .attracting:
                if let updatedAttractorComponent = attractRobot(attractor: attractor, deltaTime: Float(context.deltaTime)) {
                    attractorComponent = updatedAttractorComponent
                }
                
            case .motivating:
                if let updatedAttractorComponent = motivateRobot(attractor: attractor, context: context) {
                    attractorComponent = updatedAttractorComponent
                }
                
            default:
                break
            }
            
            // save changes
            attractor.components[AttractorComponent.self] = attractorComponent
        }
        
#if DEBUG
        updateDebugInfo(context: context)
#endif
    }
    
    private func attractRobot(attractor: Entity, deltaTime: Float) -> AttractorComponent? {
        guard var attractorComponent = attractor.components[AttractorComponent.self],
              case .attracting = attractorComponent.state,
              let target = attractorComponent.target,
              let robotCharacter = target.components[AutomatonControl.self]?.character else {
            return nil
        }
        
        // robots wave when they first arrive, make sure that is completed first before moving
        var transitionAnimationTo: AnimationState?
        switch robotCharacter.animationState {
        case .wave: transitionAnimationTo = .idle
        case .idle: transitionAnimationTo = .walkLoop
        case .walkLoop: transitionAnimationTo = nil
        default: return attractorComponent
        }
        
        if let transitionAnimationTo {
            if robotCharacter.animationState.transition(to: transitionAnimationTo) {
                robotCharacter.playAnimation(robotCharacter.animationState)
            }
        }
        
        // Convert the robot and target positions into the same coordinate system
        let targetPosition = target.position(relativeTo: attractorComponent.club)
        var danceSpotPosition = attractor.position(relativeTo: attractorComponent.club)
        danceSpotPosition.y = targetPosition.y
        
        let movementVector = danceSpotPosition - targetPosition
        let normalizedMovement = movementVector / length(movementVector)
        let move = normalizedMovement * deltaTime * attractorComponent.walkSpeed
        
        target.setPosition(targetPosition + move, relativeTo: attractorComponent.club)
        
        robotCharacter.characterModel.look(at: robotCharacter.characterModel.position - normalizedMovement,
                                           from: robotCharacter.characterModel.position, relativeTo: robotCharacter.characterParent)
        
        // If the target is more or less in position then attach to the dance spot and change state to motivating
        if distance(danceSpotPosition, target.position(relativeTo: attractorComponent.club)) < 0.005 {
            attractor.addChild(target, preservingWorldTransform: true)
            
            // Start Dancing
            robotCharacter.transitionToAndPlayAnimation(.celebrate)
            
            // Update attractor state
            attractorComponent.targetReached()
        }
        
        return attractorComponent
    }
    
    private func motivateRobot(attractor: Entity, context: SceneUpdateContext) -> AttractorComponent? {
        guard var attractorComponent = attractor.components[AttractorComponent.self],
              case .motivating = attractorComponent.state,
              let target = attractorComponent.target,
              let robotCharacter = target.components[AutomatonControl.self]?.character else {
            return nil
        }
        
        attractorComponent.countdown -= context.deltaTime
        
        if attractorComponent.countdown <= 0 {
            // Turn to face a random fellow clubber
            if let friend = Array(context.entities(matching: Self.clubbersQuery, updatingSystemWhen: .rendering)).randomElement() {
                let friendsPosition = friend.position(relativeTo: robotCharacter.characterParent)
                
                robotCharacter.characterModel.look(at: friendsPosition,
                                                   from: robotCharacter.characterModel.position, relativeTo: robotCharacter.characterParent)
                
                // TODO: remove me
                print("🔥 friendsPosition \(friendsPosition) targetPosition \(robotCharacter.characterModel.position)")
            }
            
            attractorComponent.countdown = attractorComponent.interval
        }
        
        return attractorComponent
    }
    
#if DEBUG
    let vacantColor = UnlitMaterial.BaseColor(tint: .yellow.withAlphaComponent(0.5))
    let attractingColor = UnlitMaterial.BaseColor(tint: .orange.withAlphaComponent(0.5))
    let motivatingColor = UnlitMaterial.BaseColor(tint: .red.withAlphaComponent(0.5))
    
    private func updateDebugInfo(context: SceneUpdateContext) {
        var vacantCount: Int = 0
        var attractingCount: Int = 0
        var motivatingCount: Int = 0
        
        context.entities(matching: Self.debugVisualizationsQuery, updatingSystemWhen: .rendering).forEach { visualization in
            guard let visualizationComponent = visualization.components[AttractorDebugComponent.self],
                  let attractorComponent = visualizationComponent.attractor.components[AttractorComponent.self] else {
                return
            }
            
            updateVisualizationEntity(visualization, relativeTo: attractorComponent.club)
            
            switch attractorComponent.state {
            case .vacant: vacantCount += 1
            case .attracting: attractingCount += 1
            case .motivating: motivatingCount += 1
            }
        }
        
        context.entities(matching: Self.debugRootQuery, updatingSystemWhen: .rendering).forEach { debugRoot in
            if var debugComponent = debugRoot.components[DanceSystemDebugComponent.self] {
                debugComponent.vacant = vacantCount
                debugComponent.attracting = attractingCount
                debugComponent.motivating = motivatingCount
                debugComponent.states = makeChart(vacantCount: vacantCount, attractingCount: attractingCount, motivatingCount: motivatingCount)
                debugRoot.components[DanceSystemDebugComponent.self] = debugComponent
            }
        }
    }
    
    private func updateVisualizationEntity(_ visualization: Entity, relativeTo root: Entity?) {
        guard var visualizationComponent = visualization.components[AttractorDebugComponent.self],
              let attractorComponent = visualizationComponent.attractor.components[AttractorComponent.self] else {
            return
        }
        
        // Update the position
        var position = visualizationComponent.attractor.position(relativeTo: root)
        position.y = visualization.position.y
        visualization.setPosition(position, relativeTo: root)
        
        // Update the state
        visualizationComponent.state = attractorComponent.state
        visualization.name = "[Debug] \(visualizationComponent.attractor.name) (\(attractorComponent.state))"
        
        // Update the base material color to signify the attractor state
        if var modelComponent = visualization.components[ModelComponent.self],
           var material = modelComponent.materials.first as? UnlitMaterial {
            
            switch attractorComponent.state {
            case .vacant: material.color = vacantColor
            case .attracting: material.color = attractingColor
            case .motivating: material.color = motivatingColor
            }
            
            modelComponent.materials = [material]
            visualization.components[ModelComponent.self] = modelComponent
        }
        
        // Update the target
        visualizationComponent.robot = attractorComponent.target
        visualization.components[AttractorDebugComponent.self] = visualizationComponent
    }
    
    private func makeChart(vacantCount: Int, attractingCount: Int, motivatingCount: Int) -> UIImage? {
        ImageRenderer(content: chartView(vacantCount: vacantCount, attractingCount: attractingCount, motivatingCount: motivatingCount)).uiImage
    }
    
    private func chartView(vacantCount: Int, attractingCount: Int, motivatingCount: Int) -> some View {
        Chart(
            [
                (name: "Vacant", count: vacantCount),
                (name: "Attracting", count: attractingCount),
                (name: "Motivating", count: motivatingCount)
            ], id: \.name) { name, count in
                SectorMark(
                    angle: .value("Value", count),
                    angularInset: 1.5
                )
                .cornerRadius(5)
                .foregroundStyle(by: .value("Name", name))
        }
        .chartLegend(.hidden)
        .chartForegroundStyleScale(["Vacant": .yellow, "Attracting": .orange, "Motivating": .red])
        .frame(width: 1024, height: 1024)
    }
    
#endif
}

// MARK: Debug Helpers

extension Entity {
    /// creates an semi-transparent entity that can be useful in debug invisible entities in the RealityKit Debugger
    static func makeDebugMarker(name: String? = nil, height: Float, radius: Float, color: UIColor = .white, enabled: Bool = false) -> Entity? {
#if DEBUG
        var debugMaterial = UnlitMaterial()
        debugMaterial.color = .init(tint: color)
        debugMaterial.blending = .transparent(opacity: 0.7)
        
        let marker = ModelEntity(mesh: .generateCylinder(height: height, radius: radius), materials: [debugMaterial])
        if let name {
            marker.name = name
        }
        marker.isEnabled = enabled
        
        return marker
#else
        return nil
#endif
    }
    
    /// adds an semi-transparent child entity that can be useful in debug invisible entities in the RealityKit Debugger
    @discardableResult
    func addDebugMarker(name: String? = nil, height: Float? = nil, radius: Float? = nil, color: UIColor = .white, enabled: Bool = false) -> Entity? {
#if DEBUG
        var markerRadius: Float
        if radius != nil {
            markerRadius = radius!
        } else {
            // If no provided radius then calculate from the visual bounds
            let extents = visualBounds(relativeTo: nil).extents
            let boundingXZRadius = max(extents.x, extents.z) / 2
            
            if boundingXZRadius.isNormal {
                markerRadius = boundingXZRadius
            } else {
                // If no visual bounds then use a default radius of 1cm
                markerRadius = 0.01 * scale(relativeTo: nil).max()
            }
        }
        
        // If no provided height then use a default value of 10cm
        let markerHeight = height ?? 0.1 * scale(relativeTo: nil).max()
        
        let name = name ?? "[Debug] \(self.name)"
        if let marker = Entity.makeDebugMarker(name: name, height: markerHeight, radius: markerRadius, color: color, enabled: enabled) {
            marker.position = [0, markerHeight / 2, 0]
            addChild(marker)
            
            return marker
        }
#endif
        return nil
    }
}

// MARK: Demo Helpers

extension MeshResource {
    /// Generates an cylinder with all the normals facing downwards. Probably has no uses other than demo'ing a broken mesh.
    static func generateAbnormalCylinder(height: Float, radius: Float) -> MeshResource {
        let meshResource = MeshResource.generateCylinder(height: height, radius: radius)
        var contents = meshResource.contents
        let models = contents.models.map { model in
            var model = model
            let parts = model.parts.map { part in
                var part = part
                part.normals = part.normals.map { normals in
                    let transformedNormals: [SIMD3<Float>] = normals.map { _ in
                        [0, -1, 0]
                    }
                    
                    return MeshBuffer(transformedNormals)
                }
                
                return part
            }
            model.parts = MeshPartCollection(parts)
            
            return model
        }
        contents.models = MeshModelCollection(models)
        try? meshResource.replace(with: contents)
        
        return meshResource
    }
}
```

### 3:02 - Add a volumetric club scene

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10172/?time=182)

```swift
WindowGroup(id: "RobotClub") {
    GeometryReader3D { geometry in
        ClubView()
            .volumeBaseplateVisibility(.visible)
            .environment(appState)
            .scaleEffect(geometry.size.width / initialVolumeSize.width)
    }
    .onAppear {
        dismissWindow(id: "RobotCreation")
    }
}
.windowStyle(.volumetric)
.defaultWorldScaling(.dynamic)
.defaultSize(initialVolumeSize)
```

### 3:09 - Add a button to open the club

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10172/?time=189)

```swift
VStack {
    Button("🪩") {
        openWindow(id: "RobotClub")
    }
    .padding()

    Spacer()
}
.padding([.trailing, .top])
```

### 6:50 - FIX: Unintentionally inheriting an ancestor's transformation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10172/?time=410)

```swift
discoBall.addChild(background)
```

### 10:18 - FIX: Control Center is not being updated

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10172/?time=618)

```swift
// 5. Save updated component back to the entity
controlCenterEntity.components[ControlCenterComponent.self] = controlCenter
```

### 18:15 - FIX: Stocking bottles

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10172/?time=1095)

```swift
private func stockBottles(placementRadius: Float) -> Entity {
    let bottleRadius: Float = 0.003
    let bottleHeight: Float = 0.022
    let angleIncrement: Float = -12
    let outOfStockBrands: Set = [3]
    
    // Make a wrapper entity
    let bottleGroup = Entity()
    bottleGroup.name = "Bottle Group"
    bottleGroup.position = [0, 0.04, 0]
    bottleGroup.orientation = .init(angle: 180 * (.pi / 180), axis: [0, 1, 0])
    
    // Make a nice green material
    var bottleMaterial = PhysicallyBasedMaterial()
    bottleMaterial.baseColor = .init(tint: .green)
    bottleMaterial.blending = .transparent(opacity: .init(floatLiteral: 0.5))
    
    for i in 0..<9 {
        let angle = Angle2D(degrees: angleIncrement * Float(i))
        let bottleMesh = MeshResource.generateCylinder(height: bottleHeight, radius: bottleRadius)
        let bottle = ModelEntity(mesh: bottleMesh, materials: [bottleMaterial])
        bottle.name = "BT\(i)"
        bottle.position = pointOnCircumference(angle: angle, radius: placementRadius, y: bottleHeight / 2)
        if outOfStockBrands.contains(i) {
            bottle.components[OutOfStockComponent.self] = OutOfStockComponent()
        }
        
        bottleGroup.addChild(bottle)
    }
    
    return bottleGroup
}
```

### 22:48 - FIX: Attractors

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10172/?time=1368)

```swift
// 4. Untag them as a Newcomer
visitor.components[Newcomer.self] = nil
```
