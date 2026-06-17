---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/220/"
video_id: "meet-with-apple-220"
title: "Build spatial experiences with RealityKit"
year: 2025
fetched_at: "2026-06-17T14:41:14+00:00"
---

# Build spatial experiences with RealityKit

## Title

Build spatial experiences with RealityKit

## Description

Learn how you can build experiences for visionOS. Explore how native Apple frameworks like SwiftUI and RealityKit can help you build compelling stories and games. Find out how Reality Composer Pro can help you bring in 3D assets, create compelling environments, and build fluid animations. This session was originally presented as part of the Meet with Apple activity “Create immersive media experiences for visionOS - Day 1.” Watch the full video for more insights and related sessions.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/220/2/f4ea117d-9b87-4bb5-897e-98ff99b47117/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/220/2/f4ea117d-9b87-4bb5-897e-98ff99b47117/downloads/meet-with-apple-220_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/220/2/f4ea117d-9b87-4bb5-897e-98ff99b47117/downloads/meet-with-apple-220_sd.mp4?dl=1)

## Related Video Links

- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 1](https://developer.apple.com/videos/play/meet-with-apple/209)
- **Meet with Apple**: [Create immersive media experiences for visionOS - Day 2](https://developer.apple.com/videos/play/meet-with-apple/210)

## Summary

Not available on page

## Transcript

[00:09] Hello, my name is Nathaniel and I'm an engineer here at Apple.
[00:14] So you've dreamed up the perfect experience you want to bring to life
[00:17] on visionOS.
[00:19] Apple Vision Pro is the most capable platform
[00:22] for bringing spatial experiences to your audience.
[00:24] But how do you actually start building?
[00:27] Today we'll explore how you can bring 3D immersion
[00:30] to your storytelling experience with Vision Pro with RealityKit.
[00:35] During this presentation,
[00:37] I'll be using assets and examples from a sample project Petite Asteroids,
[00:40] that we released earlier this year.
[00:43] This is a vertical slice of a complete spatial experience on Vision Pro.
[00:48] The full Xcode project, including the assets you'll see today,
[00:51] is available for download on the Apple Developer website.
[00:54] You can build a project for yourself and experience it in Xcode,
[00:57] simulator or on device.
[01:00] There's a lot more to this project that I won't be able to get
[01:03] into today. So I hope you're able to download this project
[01:05] after the presentation and try it for yourself.
[01:09] We know many of you are eager to see your content on visionOS.
[01:14] We want you to know that you don't have to start your project
[01:16] from scratch. You can bring your existing experiences to visionOS.
[01:21] There are several different pathways to getting your content
[01:23] on device, so let's go over a couple of them
[01:27] first.
[01:28] Existing projects built
[01:29] with native Apple frameworks like RealityKit will have the easiest
[01:33] time bringing their experience to visionOS, because RealityKit
[01:36] works great across Apple platforms.
[01:41] You can also build new experiences,
[01:43] new experiences from the ground up with Apple frameworks.
[01:46] The Encounter Dinosaurs Experiences was built with RealityKit.
[01:51] Alternatively, if you have a project built with unity, Unreal or Godot,
[01:57] you can configure your project to target visionOS.
[02:02] These game engines all have a well-established track record
[02:05] for building Triple-A games
[02:06] and fully immersive experiences using workflows
[02:09] many people are already familiar with.
[02:13] And you can also take advantage
[02:14] of your existing skills in these game engines to create
[02:16] groundbreaking experiences for Vision Pro like Tiago did
[02:20] with D-Day The Camera Soldier.
[02:22] The studio uses Unity Poly Spatial to design a custom immersive player
[02:26] for their experience.
[02:29] Let's talk about why you might want to go with native RealityKit
[02:32] over other options, like third party game engines.
[02:36] First, Apple frameworks naturally work great across Apple platforms.
[02:42] If you've already built an AR app with RealityKit for iOS and iPadOS,
[02:47] you can bring that same code to visionOS.
[02:50] And new this year, RealityKit is now available on tvOS.
[02:58] RealityKit is built to work together with other Apple frameworks
[03:02] to create unique experiences.
[03:04] This means you can use tools like AVKit
[03:07] and SwiftUI to bring additional functionality to your app.
[03:10] Let me give you some examples.
[03:14] AVKit gives you tools for playing back audio and video on visionOS.
[03:19] To the right is a recording of an app you can make to playback spatial videos.
[03:24] If you bring RealityKit into your app,
[03:27] you can elevate the immersion with rendering effects
[03:29] and immersive environments.
[03:33] Another powerful framework is SwiftUI.
[03:37] SwiftUI gives you everything you need to define your apps, windows, volumes,
[03:41] and spaces, as well as the content that exists inside them.
[03:47] And when you combine SwiftUI with RealityKit,
[03:50] you can build UI controls that directly interact with 3D models in your scene.
[03:58] Of course, going with Apple's first party APIs means you'll always have access
[04:02] to the latest technologies as we make them available, like Nearby Sharing,
[04:07] which you'll hear more about from Ethan and Alex later this afternoon.
[04:12] Today, I'm going to introduce you to one of my favorite frameworks,
[04:18] RealityKit.
[04:20] We announced RealityKit in 2019. Since then,
[04:23] we've continued to improve RealityKit, and today it is more capable than ever,
[04:27] works across Apple devices,
[04:29] and is part of a complete suite of frameworks for building interactive apps.
[04:35] So what kind of experiences can you create with these technologies?
[04:41] You can make robots shoot sparks
[04:43] and fall in love without ever leaving a window.
[04:50] You can explore the Grand Canyon from your tabletop.
[05:01] You can build an amazing theater environment for your audience
[05:05] to enjoy your movies.
[05:10] You can help a little chondrite get back to her friends from
[05:13] the comfort of your living room.
[05:17] Or fully immerse someone in the beauty of the Wild West.
[05:27] We built all of these experiences with RealityKit,
[05:30] and today I'm going to show you how you can get started.
[05:34] For this presentation, I'll first go over how to work with 3D assets.
[05:40] Then after a quick demo, I'll move on to talk about designing immersive scenes.
[05:47] Next, I'll talk about bringing interactivity to our experiences,
[05:52] and then we'll take what we've learned and apply it in another
[05:54] demonstration. So let's get started.
[06:00] In order to build apps that take advantage of a 3D space,
[06:03] you'll need to understand how to work with 3D assets.
[06:06] 3D assets can come in many different file formats,
[06:09] so let's take a high level look at some of the other formats out there today.
[06:15] The most basic format is obj,
[06:17] which often essentially contains just a single 3D model.
[06:21] It has limited support for materials and no support for animations.
[06:27] Then there's a large group of more modern formats, including FBX and Gltf.
[06:33] These usually support multiple models that can be laid out in a scene
[06:36] graph, and have varying levels of support for materials and definitions.
[06:40] Many are tied to proprietary tools.
[06:44] USD supports all of this and is additionally designed to be highly scalable.
[06:50] Pixar developed USD for its use in films,
[06:53] so representing millions of objects is the typical case.
[07:00] And USD is built with collaboration as a core feature,
[07:04] allowing for many artists
[07:05] to work on a single scene without getting in each other's way.
[07:11] USD stands for Universal Scene.
[07:14] Description.
[07:17] It was originally created by Pixar for movies or as we like to call it,
[07:21] linear media.
[07:23] Today, USD is quickly becoming an industry standard for 3D content thanks
[07:28] to widespread adoption by companies like Apple and Nvidia.
[07:34] Usdc, Usdc, and USDA are types of USD files, each for different purposes.
[07:45] To create USD files, you'll need to use a digital content creation
[07:49] or DCC app like blender, Maya, Houdini or ZBrush.
[07:58] These are professional grade tools with complex workflows
[08:01] and are used to create assets for film and Triple-A video games.
[08:06] With the DCC, artists can manipulate the vertices of an object directly
[08:11] or sculpt the shape out of virtual clay.
[08:15] When the asset is ready, these apps can export 3D content to USD.
[08:22] But what do you do with the USD file?
[08:25] That's where Reality Composer Pro comes in.
[08:29] Reality Composer Pro is Apple's scene authoring tool
[08:32] for building spatial content with USD for RealityKit without code.
[08:39] Reality Composer Pro is included with Xcode.
[08:43] When you create a new project targeting visionOS,
[08:46] Xcode will create a Reality Composer Pro package inside your project,
[08:50] and this is where you'll organize your spatial assets.
[08:56] Here's a screen capture of Xcode.
[08:57] Just after I created a new project.
[09:00] On the left side under packages is the RealityKit Content package,
[09:05] so let's click to expand it.
[09:10] Inside you can see the source assets in my project.
[09:13] There isn't much here yet because this project is new,
[09:17] but as I import assets into Reality Composer Pro,
[09:20] they will begin to show up here.
[09:24] And I can open this in Reality Composer Pro by clicking this button.
[09:31] Reality Composer Pro lets you design scenes for spatial apps
[09:34] and experiences without code.
[09:37] So let's jump to the first live demo of this presentation
[09:40] and see what Reality Composer Pro looks like
[09:42] and how you can use it to build scenes from 3D assets.
[09:46] For this demonstration,
[09:48] I'll be using assets from a larger sample project Petite Asteroids.
[09:52] There's a lot to this project.
[09:54] It's a vertical slice of a complete volumetric experience on Vision Pro.
[10:01] The full project, including all the assets you'll see today and more,
[10:05] are available to download on Apple's developer website.
[10:09] So let's go over to the podium and I'll start the demonstration.
[10:15] So I'm going to go ahead and open up this project that I
[10:17] prepared ahead of time.
[10:20] So what you see on screen now is Xcode.
[10:22] And this is very early on in the development of petite asteroids.
[10:26] So we've started with one of the default Xcode visionOS
[10:29] templates that Xcode provides.
[10:32] And on the left here, all we've done so far is really we've added we've brought
[10:36] in some some assets into our RealityKit content package.
[10:39] And to show you that, I'll just go down here to click on this package button
[10:43] and let's open up Reality Composer Pro.
[10:47] I'm just going to quickly close this tab so we can start from a fresh canvas.
[10:52] So here we have Reality Composer Pro open in front of us. We don't
[10:56] have any scenes open yet so we can change that.
[10:59] I'm going to go to the models folder
[11:02] here.
[11:03] We have our source assets in our project.
[11:05] And you'll notice they're all pink. They're pink and that means
[11:09] they're missing textures. This pink striped color means they don't
[11:12] have a text or don't have a material yet applied. So in order
[11:15] to apply a material, we'll create a new scene in Reality Composer Pro.
[11:20] So in the project browser I'll click this button here.
[11:24] And what I want to do is bring in a USD reference to one of my source assets.
[11:29] And so I can do that using the plus button here on the left side
[11:33] in the Scene hierarchy window.
[11:35] I'll go down to reference.
[11:38] I'm going to look for the model that I want to edit. I'm going
[11:42] to select this five container.
[11:45] You'll notice that it comes in offset from the origin.
[11:48] That's just how the artist had prepared it ahead of time.
[11:51] You'll see with the other pieces in this butte that I'm going to create later,
[11:54] that they'll kind of fit together like a puzzle piece.
[11:56] And that's thanks to the way the artist was able
[11:59] to offset the mesh ahead of time.
[12:01] But what we want to do for this demonstration is apply a material
[12:04] to this pink striped rock.
[12:06] And so we can do that
[12:08] with another USD reference.
[12:11] So I'm going to reference a material that I've already prepared ahead of time.
[12:15] And later on I'll show you how to create materials.
[12:18] But for now let's use a reference to an existing material.
[12:22] And I'll go here to my scene.
[12:24] I'm going to click this material I've created.
[12:29] So now in Reality Composer Pro we've created a new scene.
[12:32] We're using USD. References to a source asset in a prepared material.
[12:37] And in order to apply the material, I'll click the entity.
[12:41] The entity. I'll go over here to the right side
[12:45] in the materials binding section I can now select route material
[12:51] and there we go.
[12:53] So that's one way we can start to modify our source assets.
[12:57] But we don't want to stop here.
[12:59] We can continue to use USD
[13:01] and USD references to build up layers of complexity in our scene.
[13:05] So for this demonstration,
[13:06] I'm going to show you how we can build a fully immersive
[13:08] environment in Reality Composer Pro.
[13:10] And I'll start with a new scene.
[13:15] A great place to start
[13:17] when you're building fully immersive environments is with a SkyDome
[13:20] asset, and Reality Composer Pro does provide a default one out of the box,
[13:24] and you can add it to your scene.
[13:25] With this plus button, you can go down to environment, click SkyDome.
[13:32] You'll notice that our viewport just changed. That's because
[13:34] we've added a new entity to our scene.
[13:38] And if I zoom out a little bit, we can see what that looks like.
[13:45] So really all this SkyDome is,
[13:46] is just a very large asset that completely surrounds the user
[13:50] and all its faces are facing inward.
[13:53] But this is kind of a gray void.
[13:55] It's not very interesting yet.
[13:56] And of course I've prepared a more interesting asset ahead of time.
[13:59] So I'm going to delete this default skydome.
[14:05] And now I'm going to bring in a USD reference to an asset
[14:07] I've prepared ahead of time. So reference
[14:12] scenes,
[14:14] find my SkyDome scene here and I'll select that.
[14:19] Now if I zoom in to the center.
[14:24] I can use the controls in the bottom left to sort of look around the scene
[14:29] as if I was on device in the headset.
[14:31] And you can see that this skydome now fully immerses me
[14:34] in this environment on all angles.
[14:37] I can look up and I can see the sun, and I can see this kind
[14:39] of dry desert landscape in all directions.
[14:43] But I'm going to show you how we can continue to bring in our other
[14:45] prepared assets that we like.
[14:47] The piece that I just prepared earlier.
[14:49] So we're going to skip ahead a bit.
[14:52] I've prepared these other scenes for us.
[14:56] I'm going to show you a quicker way we can bring in a USD
[14:59] reference to our scene, and that's just dragging
[15:02] and dropping into the scene hierarchy.
[15:05] Let me zoom out a bit.
[15:09] So that's a distant terrain piece that kind of blends in the color
[15:12] of the background. I'm going to bring in another piece a ground piece.
[15:17] And now you can see how I mentioned these are kind of starting
[15:19] to fit together like puzzle pieces.
[15:21] And that's just because of the way the artist had prepared
[15:23] these assets ahead of time. So I'm going to select shift select
[15:27] to select multiple assets.
[15:30] I'll select the platforms as well.
[15:33] I'll drag all of those into my scene.
[15:38] And there we go. So now we've assembled an entire immersive
[15:43] scene using these prepared assets
[15:46] in Reality Composer Pro without using any code.
[15:49] But of course, we want to see what this looks like
[15:50] on device or in the simulator.
[15:52] So I'm going to switch back to Xcode.
[15:59] And open up this project that I've built ahead of time.
[16:04] And if I click play.
[16:08] It should build very quickly and launch inside the simulator.
[16:13] If I show the immersive space,
[16:16] there we go.
[16:18] And so if you were on device, you can imagine yourself standing
[16:21] here at the at the base of this enormous butte.
[16:23] You could look around in every direction.
[16:27] And that's one way you can really quickly build a fully immersive environment
[16:31] in Reality Composer Pro without using any code.
[16:35] So that's the end of the first demo. I'm going to jump back
[16:38] to the presentation, and we'll learn more about how we can use
[16:42] Reality Composer Pro to add more interest to this scene.
[16:47] So now that we know how to how we can bring our content
[16:49] into Reality Composer Pro, we've even built our first spatial scene.
[16:54] Let's dive deeper into the powerful scene design tools
[16:56] available in Reality Composer Pro.
[17:00] To the right is a screen capture of the project browser and petite asteroids.
[17:04] It shows all the USD assets I've already imported into this project.
[17:10] From the previous demo.
[17:11] You know, I like to call these source assets because I haven't
[17:14] yet been further refined with added materials or custom behavior.
[17:19] To build with source assets.
[17:21] Create a new scene and use USD references to bring in other USD files.
[17:26] Here's our five piece open in a new scene.
[17:31] You can tell that we're working with a USD reference to our entity
[17:35] by the blue arrow and italicized entity names.
[17:40] Let's explore how we can apply a material to this USD.
[17:43] These usds
[17:46] the pink stripes on our model mean no material is applied
[17:51] to apply material. Select the entity and if there are materials in your scene,
[17:56] you can select them in the dropdown inside the Materials
[17:58] binding section of the Inspector.
[18:00] This will apply to all descendant entities as well.
[18:05] That looks great.
[18:08] You can use different types of materials depending on what
[18:11] you want your model to look like. So let's dive deeper
[18:14] into how you can create materials inside Reality Composer Pro.
[18:20] We built these materials with Shader graph.
[18:24] Shader graph lets you work visually with material properties, inputs,
[18:28] and outputs to design the logic that renders your spatial content.
[18:33] In petite asteroids, we use Shader Graph to optimize the look
[18:37] and feel of the characters on the butte.
[18:40] The shadows below the characters you see on screen are actually being drawn
[18:44] by a custom shader graph material.
[18:46] They aren't real shadows like what you'd expect from a stage light.
[18:51] And for the character, when she jumps,
[18:54] we apply a subtle squash
[18:56] and stretch effect using a shader graph material as well.
[18:59] There's a lot to cover,
[19:00] but let's look at some of the basics so you can get started.
[19:06] Here's one of the scenes from the earlier demo. This is the Butte three piece,
[19:11] and it's somewhere in the middle of the structure.
[19:15] In the bottom of the window. You can see the shader graph
[19:18] editor. Open the panels inside represent the rendering logic for my material.
[19:25] Let's take a moment to walk through what this material is doing
[19:28] because it isn't very complex.
[19:32] You can start to understand the shader graph by reading from right to left,
[19:36] starting from the outputs node.
[19:40] The outputs node has a single input for the surface, an unlit surface.
[19:45] These are simple, highly performant shader graph nodes
[19:48] because they don't interact with lighting in our scene.
[19:53] The unlit surface has a single input for color an image node.
[19:58] This is where you can input the textures for your model.
[20:03] This is the texture of one of the butte pieces from petite asteroids.
[20:08] You might be able to imagine wrapping this image around the surface
[20:11] of an object, kind of like papier maché,
[20:13] so that the cracks and shadows
[20:15] in the texture perfectly match the geometry of the model.
[20:19] And that's exactly what we're doing. This source asset was prepared
[20:23] by an artist who also provided the texture.
[20:26] So the faces on the model will line up exactly
[20:28] with the pixels inside the image.
[20:32] This process is called UV mapping.
[20:36] When you configure a simple unlit shader like this
[20:39] and apply it to the source asset,
[20:41] the model instantly appears beautifully rendered in our scene,
[20:45] just as the artist intended.
[20:50] The materials and petite asteroid were created in Reality Composer Pro
[20:54] with shader Graph, in combination
[20:56] with other advanced shader techniques made possible by RealityKit
[21:00] to create these beautiful scenes in your living room.
[21:07] Next, I want to talk about the timeline feature in Reality Composer Pro
[21:13] timeline is a no code solution for sequencing actions
[21:16] and behaviors in your scene.
[21:21] For petite asteroids,
[21:22] we wanted to tell the story of of a chondrite after she crash lands on Earth
[21:26] and is separated from her rocky friends.
[21:29] When a person opens petite asteroids for the first time,
[21:32] they're presented with this intro sequence, which was made
[21:35] possible by timeline feature in Reality Composer Pro.
[21:41] Here's what the timeline editor looks like.
[21:44] Timeline lets you sequence actions to be executed in a particular order
[21:48] at a particular time.
[21:51] On the left panel is a list of all the timelines.
[21:57] The center is the main timeline editor,
[22:01] and the right panel is a list of all the available built in actions.
[22:08] And the play button will let you preview your timeline in the viewport.
[22:12] You can go further with timeline by sending notifications
[22:14] that you respond to in code.
[22:18] In Petite asteroids. We use timeline notifications
[22:21] to trigger procedural animations like the ramping fire
[22:24] particles trailing behind this meteorite. And
[22:27] to show you, I like the speech bubbles above characters.
[22:32] Now let's talk about how RealityKit enables you to add interactivity
[22:37] to the entities and scenes you design inside Reality Composer Pro.
[22:44] We've been working with entities in the previous demo and throughout
[22:46] this presentation.
[22:49] For example, when you load a USD asset into your scene using RealityKit APIs,
[22:56] an entity gets created with components like model, component, and transform.
[23:10] Let's fast forward a bit in the development of petite asteroids,
[23:13] and take a look at how you can attach components to your entities
[23:15] to give them additional functionality. Here's a new scene we've created
[23:19] for our main character.
[23:24] With the entity selected,
[23:26] the inspector now shows information about the components
[23:28] attached to the entity.
[23:33] The transform contains data for the entity's position, rotation,
[23:37] and scale in 3D space.
[23:40] If I were to move or scale this entity, that change would be reflected here.
[23:47] I further customize this entity by giving it a Charactercontroller component.
[23:51] Charactercontroller component works great for entities that move
[23:55] and slide around on surfaces in response to input.
[24:00] To learn more about the different components available to you,
[24:03] visit the developer website.
[24:07] Let's build a mental model of how to design entities in RealityKit.
[24:11] Here's a simplified view of our character entity.
[24:16] RealityKit lets you build up functionality
[24:19] and behavior by composing entities from sets of components.
[24:25] All entities in RealityKit have at least a transform component.
[24:30] This makes it possible for the entity to have a position, orientation,
[24:34] and scale in the scene.
[24:38] To create a ball entity,
[24:40] you can give an entity a model component for the mesh and materials.
[24:44] A collision component to register collision events, and a physics
[24:47] body component so that it can move in response to forces.
[24:55] For a character entity, you can also use a model component,
[24:59] but instead of using a collision or physics body component,
[25:02] use a Charactercontroller component to interact with the physics simulation.
[25:10] And then for a portal entity.
[25:12] The key is to use a portal component in in combination with a model component.
[25:20] As an exercise, let's investigate how we can create portals using entities
[25:25] and components.
[25:28] Petite asteroids uses an L-shaped portal
[25:30] to frame the content inside a volumetric window,
[25:33] and this looks amazing on device.
[25:37] To create a portal setup,
[25:39] start with an entity with a mesh with the portal shape you want.
[25:43] I created this L shape inside blender.
[25:47] Then add a portal component to this entity.
[25:53] Next, add a portal material to your model component.
[25:58] But without a world to render, portal material doesn't do much on its own.
[26:04] Choose a second entity as your world entity and give it a world component.
[26:09] For petite asteroids, our world entity is the container entity for our SkyDome,
[26:14] the Butte assets and everything in our scene.
[26:20] You then specify this root entity as the target entity for your portal.
[26:27] So when you start with a portal entity
[26:31] and your world entity.
[26:35] You'll get something like this.
[26:37] Hold on.
[26:41] The butte is getting clipped when we look at it from certain angles.
[26:46] At a portal crossing component
[26:47] to the entities that should be rendered outside the portal.
[26:54] Perfect.
[26:58] Additionally, we've set the crossing mode
[27:00] on this portal component to be positive Y. This ensures the entities
[27:03] across the portal in the way that we expect.
[27:11] You may have heard of entities and components in the context of X
[27:16] or entity component systems.
[27:19] Systems contain logic for working with entities and components,
[27:23] and are the third piece of the way RealityKit enables you
[27:26] to create interactive spatial experiences.
[27:32] Custom systems are written in Swift inside your Xcode project.
[27:37] Systems allow you to provide custom logic to your spatial experience.
[27:43] Create a system by defining a new Swift class that implements
[27:47] the system protocol.
[27:51] Systems have an update function that is called each frame.
[27:55] This is where you can modify your entities over time.
[28:00] Create queries to search for specific entities,
[28:02] such as all entities that share a specific component.
[28:06] Then each frame you can use the query
[28:08] to iterate over your desired set of entities.
[28:14] Let's move on from looking at code and talk about how you
[28:17] can bring interactivity to your RealityKit entities with SwiftUI gestures.
[28:25] With gestures, people can pick up virtual content naturally
[28:30] using the advanced hand tracking capabilities of Vision Pro.
[28:36] You can use gestures to allow people to interact with your content
[28:40] in ways that they expect,
[28:42] like pinching and dragging to move items around to space.
[28:50] In petite asteroids. We use a spatial tap gesture to tell our character to jump
[28:56] when the person holds
[28:57] and drags the character roles in the direction of the drag.
[29:05] When using the simulator,
[29:07] you can simulate gestures with the mouse and keyboard.
[29:09] In the next demo, I'll show you how you can wire up the gesture to reality view
[29:13] in code so you can bring gestures to your own experience.
[29:19] We just went over a lot.
[29:21] Shader graph and timeline let you design your scenes
[29:24] in Reality Composer Pro without code.
[29:27] You can build entities through composition by mixing
[29:30] and matching different components.
[29:36] We just saw how SwiftUI gestures can add interactivity to our entities.
[29:41] So let's revisit the Petite Asteroids project
[29:43] to see what has changed during development,
[29:45] and see how we can use all that we've learned to enhance
[29:47] the experience we've created so far.
[29:50] So on to the demo.
[29:56] So let me go over to the next project that I prepared for this demonstration.
[30:04] So we have been hard at work on petite asteroids.
[30:09] We've added some code to our project.
[30:11] We've added some more USD files to the project,
[30:13] but first I want to show you exactly what's changed since we last left off.
[30:18] So I'll just go ahead and click play.
[30:24] Let me move our view up a little bit.
[30:27] Look down.
[30:30] So there we go. So right off the bat,
[30:33] you'll notice we're no longer in a fully immersive scene.
[30:36] We're now inside a volumetric window.
[30:38] And you can see at the bottom of this window there's a menu
[30:41] bar that the person can use to move the the volume around their window
[30:45] so they can place it on the floor or their table.
[30:49] Additionally, we framed our scene inside that portal I just
[30:52] talked about earlier.
[30:54] So we're using this L-shaped portal that I recreated in blender.
[30:58] And inside the simulator, I can use these controls to the right to kind
[31:01] of swivel my head around.
[31:04] And you can see what that that effect looks like in the simulator.
[31:07] And it'll look amazing on device as well.
[31:11] Let me zoom in a bit so you can see our character.
[31:20] There she is.
[31:22] But if we click around, nothing's really happening. That's
[31:25] because we haven't hooked up our SwiftUI gestures yet.
[31:28] So let me show you how we can do that in code very quickly.
[31:36] So.
[31:39] I'll go over to contentview.
[31:41] So if you've used SwiftUI gestures before,
[31:43] this will look very familiar to you because it's just like
[31:46] any SwiftUI gesture you might create using SwiftUI.
[31:50] So we're creating a tap gesture here.
[31:53] It is a spatial tap gesture,
[31:56] and it's targeted to any entity.
[31:58] So we can tap anywhere in our scene
[32:00] and we'll be able to execute the code that we want. And that code is
[32:03] when this gesture ends,
[32:06] we call a function called handle spatial tap that we wrote.
[32:09] And this is where we'll tell our character to jump.
[32:13] Because this is a SwiftUI gesture,
[32:14] we'll need to install it in our Swift and our Swift view. And we can do that
[32:18] with the SwiftUI modifier,
[32:21] the gesture modifier.
[32:23] And that's all you'll need to do to install a gesture onto your reality view.
[32:28] But of course we we don't want to do this much in code. We want to go over
[32:32] to Reality Composer Pro and see what we can add to the scene.
[32:36] So let's just go ahead and open up our project.
[32:42] One second. There we go.
[32:45] I'm going to close out this tab.
[32:48] So what I want to do for this demonstration is create an intro
[32:51] sequence using timeline in Reality Composer Pro.
[32:55] So I'm going to find the scene that we were working on earlier.
[32:58] It's going to be in our scenes folder.
[33:01] It's the static scene object.
[33:04] And once it's finished loading there we go. So it looks just like we left off.
[33:09] However, I've been organizing our scene a bit.
[33:12] I've got these container entities here.
[33:15] I've got a container entity here.
[33:17] I've got it. We can see we have a USD reference to our character.
[33:22] And so like I mentioned, I want to create an intro sequence using timeline.
[33:26] And what I'm imagining is going to happen is maybe this butte, this sorry,
[33:31] this Butte container entity here,
[33:36] we can have it sort of slowly animate up out of our portal
[33:40] when the user loads the scene for the first time.
[33:43] So to set this up, I'm going to give this butte an offset so of two meters.
[33:49] So because we're working in centimeters I'll do 200.
[33:52] And you can see in the transform component here I'm using CM for centimeters.
[33:56] So that's two meters below our scene.
[34:00] And now we can create a timeline by going over to the timelines tab.
[34:05] I'll click this plus button to create a brand new timeline.
[34:10] And in order to move our entity around the scene,
[34:13] we can use the timeline action that we can find over here on the right panel.
[34:18] So let me drag this transform.
[34:20] This transform to timeline action.
[34:24] I'll slide it all the way over to the left so that it starts
[34:26] immediately. When this timeline plays,
[34:29] this yellow icon means we haven't set our target yet.
[34:33] So of course we want that to be this container entity
[34:36] that I was just sliding around.
[34:39] I'm going to click done.
[34:42] It took that default -200 position when I added this transform two action.
[34:47] So I'm just going to reset that to zero because I want to transform
[34:50] it back to zero from that offset.
[34:54] And if I click play now if I go over here and I should be able to click play.
[35:00] There we go.
[35:02] It's a little fast, so I can speed this up by stopping the timeline.
[35:07] Going back over to the inspector,
[35:09] setting this duration to seven seconds instead of one second.
[35:12] Enter. Let me zoom out the timeline. Let me.
[35:17] Let's play that and see what that looks like.
[35:22] There we go.
[35:25] One thing I'm noticing right away that looks a little bit
[35:28] awkward is our character entity is sort of floating around in space while this,
[35:34] this butte is rising up around her.
[35:36] So to quickly fix that, I'm going to use another timeline action.
[35:40] I'm going to go over to this actions panel.
[35:44] I'm going to find the disable entity action.
[35:46] I'll drag that into my timeline.
[35:49] I'll slide that over to the left because I want to disable
[35:51] this entity immediately.
[35:52] When the timeline starts again, there's this yellow icon,
[35:56] which means I need to select a target.
[35:59] I'm going to choose this character. Entity. Done.
[36:04] Now, if I click play.
[36:08] She's disappeared.
[36:10] Of course we want to bring her back.
[36:13] With an enable entity action.
[36:18] Again, I need to choose a target.
[36:24] And I want to bring her back. About six seconds into our our intro sequence.
[36:28] So I'll set the start time to six.
[36:31] So now if I press play,
[36:34] I scroll over here, press play.
[36:37] Let me stop that.
[36:39] Try one more time. She's vanished.
[36:42] Our buttes rising up.
[36:45] And then right around six seconds. There she goes.
[36:51] One more thing I want to show you that you can do in timeline,
[36:54] which is very powerful,
[36:55] is to use notification actions to communicate with your code base.
[37:00] So for this demo, I've prepared a procedural animation to fade from black.
[37:04] The whole scene when the the intro sequence starts.
[37:08] But in order to trigger that animation to start, I need to send
[37:10] a notification to my code base.
[37:12] So I'll go over to the right under actions
[37:14] and I'll bring in a notification action.
[37:19] Again, I need to choose a target, but for this notification
[37:21] the target doesn't really matter and I'll just choose the route of the scene.
[37:26] Done.
[37:27] And I'll set the start time at about two seconds
[37:31] so that the fade from black happens two seconds
[37:33] after the timeline animation starts.
[37:37] But of course, if I press play now, we're not going
[37:40] to see that fade from black effect yet because our code isn't running.
[37:43] So we'll need to jump back into Xcode and press play.
[37:46] And we can see this running in the simulator.
[37:51] So I'll jump back over to a project,
[37:55] the Xcode project.
[37:58] So just to reiterate what we've done, we've added we've installed
[38:01] a tap gesture to our reality view.
[38:04] And we've also created a timeline sequence in Reality Composer Pro
[38:08] without any code.
[38:10] So now if I press play
[38:14] project should build.
[38:19] One moment. Let me close the the previous demo that's running.
[38:27] Just so we aren't confused about what we're looking at.
[38:40] Let me go back here. Press play.
[38:47] There we go. Our scenes black.
[38:50] We're playing that intro sequence we just created inside
[38:52] Reality Composer Pro.
[38:54] Our characters Disappeared and.
[38:56] But she came back. And if we zoom in, in our character,
[39:01] let's test to see if we've installed our SwiftUI gestures correctly.
[39:05] And if I click around, there we go.
[39:08] So of course we can continue to refine and tune this this game mechanic
[39:11] to make it feel the way we want.
[39:14] But that's all I have for this demo today. Let's go back to the presentation
[39:18] and finish up from there.
[39:22] So there's a lot more to petite asteroids.
[39:24] And you can find the complete project in all of these assets
[39:28] on the Apple Developer website.
[39:31] You can build petite asteroids in Xcode
[39:33] and experience it for yourself on Vision Pro.
[39:39] We've gone over a lot.
[39:41] So let's take a moment to recap.
[39:46] We walk through how you can work with 3D assets to build spatial experiences.
[39:52] USD enables collaboration across large teams when working on your scenes,
[39:58] and lets you build up complex scenes from smaller pieces.
[40:03] Reality Composer Pro is Apple's scene authoring tool for spatial content.
[40:09] Shader Graph and Timeline enable you to design your scenes without code.
[40:18] Finally, we talked about how RealityKit's X framework makes all
[40:22] of this possible and how you can bring interactivity
[40:25] to your entities by taking advantage of SwiftUI gestures.
[40:32] I want to leave you with one more piece of advice. Find us
[40:35] on the developer forums.
[40:37] Apple engineers, including myself,
[40:39] hang out on the forums answering questions about APIs and bugs.
[40:42] So please reach out to us during development with any questions
[40:45] you might have. Thank you.

## Code

Not available on page
