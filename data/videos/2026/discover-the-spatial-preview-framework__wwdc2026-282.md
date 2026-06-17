---
source_url: "https://developer.apple.com/videos/play/wwdc2026/282/"
video_id: "wwdc2026-282"
title: "Discover the Spatial Preview framework"
year: 2026
fetched_at: "2026-06-17T14:34:02+00:00"
---

# Discover the Spatial Preview framework

## Title

Discover the Spatial Preview framework

## Description

Check out how the new Spatial Preview framework brings content from your Mac directly into visionOS. Discover how to build dynamic workflows with live-syncing and bidirectional editing across both platforms. Learn about the SpatialPreview API, device discovery, 2D and 3D session integration, and new Quick Look capabilities to elevate your Mac apps spatially.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/282/5/958c34c9-f20e-4c6d-826a-eeed7ce7ba9e/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 157 | [Open](https://developer.apple.com/videos/play/wwdc2026/282/?time=0) |
| 2:37 | Learn about Spatial Preview | 157 | 210 | [Open](https://developer.apple.com/videos/play/wwdc2026/282/?time=157) |
| 3:30 | Document Preview | 210 | 396 | [Open](https://developer.apple.com/videos/play/wwdc2026/282/?time=210) |
| 6:36 | USD Preview | 396 | 556 | [Open](https://developer.apple.com/videos/play/wwdc2026/282/?time=396) |
| 9:16 | Editing Features | 556 | 808 | [Open](https://developer.apple.com/videos/play/wwdc2026/282/?time=556) |
| 13:28 | Next steps | 808 | 885 | [Open](https://developer.apple.com/videos/play/wwdc2026/282/?time=808) |

## Resources

- [Bridging an application’s custom USD runtime to Spatial Preview](https://developer.apple.com/documentation/SpatialPreview/bridging-an-external-usd-runtime-to-spatial-preview)
- [Working with content from your Mac app using Spatial Preview](https://developer.apple.com/documentation/SpatialPreview/working-with-content-from-your-mac-app-using-spatial-preview)
- [Reducing the rendering cost of RealityKit content on visionOS](https://developer.apple.com/documentation/visionOS/reducing-the-rendering-cost-of-RealityKit-content-on-visionOS)
- [Spatial Preview](https://developer.apple.com/documentation/SpatialPreview)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/282/5/958c34c9-f20e-4c6d-826a-eeed7ce7ba9e/downloads/wwdc2026-282_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/282/5/958c34c9-f20e-4c6d-826a-eeed7ce7ba9e/downloads/wwdc2026-282_sd.mp4?dl=1)

## Related Video Links

- **WWDC26**: [Collaborate on structured 3D models in visionOS](https://developer.apple.com/videos/play/wwdc2026/284)
- **WWDC26**: [Discover USDKit and what’s new in OpenUSD](https://developer.apple.com/videos/play/wwdc2026/285)
- **WWDC22**: [Understand USD fundamentals](https://developer.apple.com/videos/play/wwdc2022/10129)

## Summary

### 0:00 - Introduction

The Spatial Preview framework, which lets developers extend content from Mac into visionOS using Mac Virtual Display. Previews what the session covers: an overview of the framework, document preview, and USD preview for live 3D workflows.

### 2:37 - Learn about Spatial Preview

Explores the core components of the Spatial Preview framework: selecting a spatial endpoint, creating a preview session, and launching Quick Look on visionOS. Covers the two session types—Document Preview Session and USD Preview Session—and explains that no visionOS code is required.

### 3:30 - Document Preview

Walks through using DocumentPreviewSession to send files like Apple Immersive Video frames from a Mac app to visionOS. Covers obtaining a Mac Virtual Display endpoint with ConnectedSpatialEndpointObserver, starting a session, providing content URLs, integrating SpatialPreviewDevicePicker in SwiftUI, and using updateContents to build a gallery experience that reuses the same scene.

### 6:36 - USD Preview

Shows how to share and live-edit USD content from a Mac app on visionOS using USDPreviewSession with a USDKit stage. Covers selecting a device, opening a USD stage, starting the session, and handling unshareable assets via the optimization parameter.

### 9:16 - Editing Features

Covers the rich set of Quick Look editing features available through USD Preview: USD layout variants, annotation authoring with AppleTextAnnotation, object manipulation with spatialEditable metadata, and session options including playback events and progress monitoring via ProgressReporter.

### 13:28 - Next steps

Summarizes how to get started with Spatial Preview using USDKit Swift APIs and bridging for existing USD apps. Encourages developers to explore Document Preview Session, USD Preview Session, live editing, SharePlay collaboration, and the full suite of asset review tools.

## Transcript

[00:07] Hi, my name is Quincy German, and I'm a software engineer on the Vision OS team.
[00:12] One of the features I use the most on Apple Vision Pro is Mac Virtual Display, which lets me work on my Mac through a virtual screen provided by Vision Pro.
[00:21] In Mac OS and Vision OS 27, it's even easier to preview content from Mac to Vision Pro.
[00:27] I'm excited to present Spatial Preview.
[00:30] A framework that lets people leverage the spatial computing capabilities of Vision OS when working with content on their Mac.
[00:37] You can check out the Spatial Preview Framework in Action with the Preview app for Mac OS.
[00:42] alongside other features to help people work with spatial content, including 3D content editing, photorealistic rendering, camera viewpoints, and spatial media output like Apple immersive video frames and spatial photos
[00:56] Using Mac Virtual Display, people can share content seamlessly to Vision Pro.
[01:01] On Vision OS, the QuickLook app receives this content and now allows them to work immersively, like moving around to the different cameras setup for this living room scene.
[01:11] These are tools that are very useful to get a sense of scale and layout of a 3D design, like this one.
[01:18] With Spatial Preview, people can now extend content from their Mac into the world around them.
[01:23] And these features aren't just available in the preview app.
[01:26] They're also exposed as an API for you.
[01:29] So you can augment new or existing macOS applications to take advantage of the power of Vision Pro.
[01:35] These tools enable dynamic workflows with spatial content, including live synchronization and editing across devices
[01:43] With real-time synchronization, apps like Cinema 4D and SketchUp are transforming the creative process, unlocking real-time, collaborative 3D workflows, like iterating on material changes live.
[01:56] And in this session, I'm going to cover how you can too.
[02:00] I'll start with an overview of the framework, designed for developers building content creation tools or any app that works with spatial content.
[02:08] Next, I'll walk through an example workflow showing how to share and update documents like Apple Immersive Video Frames in place.
[02:16] Lastly, I'll show how you can create apps that fully immerse people in the 3D content they're working on, live, by using Universal Scene Description, which is a format used to describe 3D scenes.
[02:27] By the end of this session, you'll have everything you need to leverage the spatial preview framework and enable people to work with content from their Mac on Vision OS.
[02:37] Now, let's take a look at the components provided by the framework in order to get a sense of just how easy it is to set up
[02:45] The first step is selecting an endpoint that points to a device to share to.
[02:49] If someone's actively using Mac Virtual Display, it's easy to use the device that's already connected.
[02:55] Alternatively, you can add the device picker UI to your app so people can pick from any nearby Vision Pro on the same iCloud account.
[03:03] Next, create a spatial preview session for the content.
[03:07] There are two types of preview sessions.
[03:09] Document preview sessions, cover types like spatial photos, videos, and document types like PDF.
[03:15] USD preview sessions handle 3D content.
[03:20] Once the session starts, Quick Look is launched on Vision Pro and the content your app provides to the session appears.
[03:26] No code is required on Vision OS to set this up.
[03:30] Now that you have an overview of how a spatial preview session works, let's look at an example of how to send and update documents with document preview.
[03:39] In this example, I'll take a still from an Apple immersive video, which is generated out of the preview app on Mac.
[03:46] Then I'll use the Mac Virtual Display Endpoint to start a document preview session
[03:51] I'll then provide the image to the session so it appears in QuickLook.
[03:55] Let's look at the code to set this up.
[03:58] First, create a connected spatial endpoint observer to obtain the spatial preview endpoint from Mac Virtual Display.
[04:06] Then, create a document preview session, specifying the document type and a name for the session.
[04:13] With the returned endpoint, start the session on the selected device and provide the content URL.
[04:20] Remember, Mac Virtual Display may not always be active, so consider integrating the Spatial Preview device picker as a view in your UI to select a different device.
[04:30] Use a sheet in Swift UI to control when it appears.
[04:34] Then proceed to create the document preview session, just as you saw previously, with the device endpoint selected in the UI.
[04:41] It's this easy to get started with spatial preview.
[04:44] Let's see the result.
[04:46] Putting the code I wrote into a button in the UI launches the content on Vision OS when pressed, and I can view it in immersive mode.
[04:54] This is pretty cool.
[04:55] Let's take this one step further and build a gallery of immersive architectural renderings.
[05:03] When you call update contents, you're reusing the same scene that was launched when you started the session.
[05:09] If you make a new document preview session and call start, that will launch a new scene.
[05:14] So for the gallery view, I'm going to want to leverage update contents to ensure I reuse the same scene.
[05:20] In this view, I'll create a row of buttons for all the video frames in the gallery and make the buttons call update contents on the session to swap to a different file when selected.
[05:31] I also set up a task that observes the session state.
[05:35] If the scene is closed on Vision OS, I'll receive a state change here that the session has been invalidated.
[05:41] When you're done with a session, call close to end it.
[05:44] Visual S will automatically dismiss that scene.
[05:47] Now, the gallery switches between immersive renderings live within the same scene using Document Preview Session's Update Contents function.
[05:56] This is a great way for people to review design renders and get a better sense of the content they're working on at scale.
[06:01] Beyond Apple immersive video, many other content types work well with spatial preview, including spatial photos.
[06:08] PDFs, standard images and files, and also 3D content.
[06:13] Now that you've seen how easy it is to send and update documents, let's look at how to work with 3D content using USD kit with Spatial Preview
[06:22] If you're new to USD, I recommend starting with the video Understand USD Fundamentals.
[06:27] And to learn how to use the new Swift USD Kit framework, I recommend watching Discover USD Kit and What's New in OpenUSD.
[06:36] In this section, I'm going to cover how to use USD Kit to work with 3D content from your macOS app on Vision OS.
[06:43] I'll go over how easy it is to set up a USD preview session and start navigating a 3D scene
[06:49] looking through cameras and applying material overrides.
[06:53] I'll then cover how to edit content and how people can interact and make changes to USD on Vision OS, including adding annotations and moving objects around.
[07:03] Last, I'll go over the events and observable properties of a spatial preview session, including events for animation playback and session synchronization progress, and how to customize the features available in a session
[07:16] Creating a USD preview session is similar to a document preview session, except that the content is a USD kit stage.
[07:23] When you call session start, a scene opens on Vision OS and the USD content appears in a volumetric view.
[07:29] People can then choose to go into an immersive view to see it at full scale.
[07:33] Let's see what the code looks like to set this up.
[07:37] Just like with document sharing, begin by choosing a target device endpoint.
[07:42] Then use USD kit to load USD content into a stage.
[07:46] Provide that stage to a USD preview session, and then start the session on the selected device endpoint.
[07:54] The content appears in 3D on Vision OS in this bounded view.
[07:59] I can rotate the scene around to inspect it, and then go immersive to see it at full scale.
[08:05] There are some cameras set up in this scene, as you saw before.
[08:08] So selecting one here will move me to that viewpoint.
[08:12] I can also look more closely at the geometry by overriding the materials to be in wireframe mode
[08:18] This is all functionality built into Vision OS when using Spatial Preview.
[08:23] No additional setup is required from your Mac app.
[08:26] USD scenes can contain incredibly high fidelity content, which might be too complex to render on Vision Pro.
[08:32] By default, Spatial Preview automatically optimizes the USD content before sharing, including mesh decimation, texture downsampling, and potential full scene reconstruction if necessary.
[08:46] all to ensure that it performs well on Vision Pro.
[08:49] If the scene needs to be reconstructed, it won't be editable, but people can still view it and add annotations.
[08:56] To opt out of this optimization, pass the unmodified parameter when creating the session.
[09:02] However, if optimization is disabled, complex scenes may not be shareable to Vision Pro and an error will be thrown from the start function.
[09:10] For guidance on how to reduce the rendering cost of your content, check out the developer documentation.
[09:16] Now, let's see how editing USD content works on Mac OS and Vision OS.
[09:21] In a USD preview session, people can make changes from either device.
[09:26] A live USD stage is used to replicate content between Mac OS and Vision OS when calling regular USD kit APIs.
[09:34] This is very useful if someone wants to make changes to the content on their Mac and see them spatially on Vision OS, or capture the edits during a review session on Vision OS.
[09:46] Before jumping into code, let's go over some details of what a USD stage is and some USD terminology.
[09:53] A stage is composed of one or many layers, and layers contain USD prims.
[09:59] A USD Prim is an object that can represent many different features like a 3D transformation or a mesh.
[10:05] Invariant sets can swap in alternative data on a prim.
[10:09] I've set up some USD variants in this living room scene that change the position and rotation of the furniture using variance sets
[10:17] When I select one of these variants in USD kit, the stage is changed and the edits that move the furniture to different locations are applied and synchronized between Mac OS and Vision OS.
[10:27] The buttons along the toolbar here switch between variants on macOS, and the resulting furniture layout is reflected on Vision OS.
[10:35] I can also select a variant in the QuickLook menu and see this change on Mac.
[10:40] This is a great way to quickly iterate on content from Mac on Vision OS.
[10:45] Now, let's see how to listen for changes coming from Vision OS.
[10:49] Changes to the USD stage are automatically synchronized, and you can observe the updates happening in a session, like when someone adds an annotation, using standard USD notices
[10:59] Here I subscribe to objects did change notices that give information about which USD Prim paths have changed.
[11:06] I can iterate through those paths and find annotations to update them in the UI.
[11:13] For a text annotation, you'll want information like author and a unique identifier for the annotation in addition to the actual text note.
[11:21] Setting up annotation data in this way allows annotations to show up on Vision OS, as long as they are children of a USD Prim specified as a document annotation group.
[11:33] In order to have USD prims be editable on Vision OS, using gestures, they need to have the spatial editable metadata set on them.
[11:42] People can also easily set this up on their USD asset using preview on macOS.
[11:48] Let's see this in action.
[11:50] When I apply an annotation on Mac OS, it appears on Vision OS.
[11:53] And if I comment here, I like layout A.
[11:56] That is reflected back in the app on Mac OS.
[11:59] And since this furniture has spatial editable metadata, I can move it
[12:03] Say I want to move this chair out the window.
[12:06] That would show up on macOS as well.
[12:09] Let's go over the events you can listen for and the options you can configure within a USD preview session.
[12:16] You can control what features are available in QuickLook on Vision OS using the options set on USD Preview Session Start.
[12:23] By default, annotations, object manipulation, and USD export are all enabled.
[12:30] You can also subscribe to non-USD events like animation playback time via spatial preview API events.
[12:38] You can monitor the sharing progress of a session using Progress Reporter.
[12:42] This is useful if you'd like to display a loading bar on Mac OS while large data is synchronized over Division Pro.
[12:49] For example, here, I've hooked up the time and playback events provided by USD preview session.
[12:54] Now I can hit the play button and see this hummingbird animate outside the window in both apps.
[13:00] When you adopt spatial preview in your app, you unlock so many new workflows for creators.
[13:05] And SharePlay support is built in on Vision OS, so collaborators can join the same live session to review and edit spatial content simultaneously.
[13:14] Here, my friend Joy flagged an issue with my room layout, so I'll adjust it in real time.
[13:20] Every participant's view updates immediately, eliminating the back and forth of traditional asset review.
[13:28] So how can you get started with Spatial Preview today?
[13:31] We recommend using the USD kit Swift APIs, as Spatial Preview works seamlessly with it.
[13:36] If you already have USD in your Mac app.
[13:39] You can set up bridging to transfer edits between your USD installation and USD kit.
[13:44] For more information, check out the Spatial Preview Developer Documentation.
[13:49] Next, explore how you can leverage each type of preview session, document preview session and USD preview session.
[13:56] They integrate easily into your Mac app, whether you're looking to preview and update documents, or work with 3D content immersively.
[14:03] It's only a few lines of code to get started.
[14:06] You can go even deeper with 3D using USD kit and spatial preview to support live editing of a USD stage.
[14:13] Enabling real-time collaboration across devices, including over SharePlay.
[14:18] And finally, take advantage of asset review tools like material overrides, camera viewpoints, object manipulation, variants, and annotations.
[14:27] The team and I can't wait to see how your apps will take advantage of Spatial Preview, whether you're making a creative app, content review tool, or something entirely new.
[14:36] Thanks for watching.

## Code

### 3:58 - Document Preview Session with Device Picker

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/282/?time=238)

```swift
// Send and update documents using the Spatial Preview framework

import SwiftUI
import SpatialPreview
let deviceObserver = ConnectedSpatialEndpointObserver()

let previewSession = DocumentPreviewSession(name: "Immersive.aivu", contentType: .aivu)

func startPreview(contentURL: URL, endpoint: SpatialPreviewEndpoint) async throws {
    let endpoint = try await deviceObserver.endpoint
    try await previewSession.start(endpoint: endpoint)
    try await previewSession.updateContents(url: contentURL)
}

@State var showDevicePicker: Bool = false

var body: some View {
    ...
    .sheet(isPresented: $showDevicePicker) {
        SpatialPreviewDevicePicker(isPresented: $showDevicePicker) { endpoint in
            showDevicePicker = false
            Task {
                try await startPreview(filename: filename, endpoint: endpoint)
            }
        }
    }
}
```

### 5:20 - Update Document Contents

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/282/?time=320)

```swift
// Send and update documents using the Spatial Preview framework

import SwiftUI
import SpatialPreview

ForEach(contentURLs, id: \.self) { url in
    Button {
        Task { try await previewSession?.updateContents(url: url) }
    }
}
.task(id: previewSession.map { ObjectIdentifier($0) }) {
    for await state in Observations({ session.state }) {
        if state.isInvalidated {
            previewSession = nil
            break
        }
    }
}

try await previewSession?.close()
```

### 7:36 - Edit USD Live

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/282/?time=456)

```swift
// Edit USD live using USDKit and Spatial Preview

import SpatialPreview
import USDKit

let deviceObserver = ConnectedSpatialEndpointObserver()

var usdSession: USDPreviewSession?

func shareStage(to endpoint: SpatialPreviewEndpoint) async throws -> USDPreviewSession {
    let endpoint = try await deviceObserver.endpoint

    let stageURL = Bundle.main.url(forResource: "sampleScene", withExtension: "usdz")
    let stage = try USDStage.open(stageURL)
    usdSession = USDPreviewSession(stage: stage)

    try await usdSession?.start(endpoint: endpoint)
}
```

### 8:56 - Opt out of optimization

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/282/?time=536)

```swift
// Optimization

import SpatialPreview




let endpoint = try await deviceObserver.endpoint
do {
    try await usdSession.start(endpoint: endpoint, parameters: .unmodified)
} catch USDPreviewSession.Error.assetUnshareable {
    // Handle Asset Unshareable error
}
```

### 10:10 - USD Layout Variants

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/282/?time=610)

```swift
// LayoutVariants.usda
#usda 1.0
over "furniture" (
    variantSets = "Layout"
    variants = { string Layout = "LayoutA" }
)
{
    variantSet "Layout" = {
        "LayoutA" {
            // Default furniture position and rotation
        }
        "LayoutB" {
            // Moves furniture prims to a different position and rotation
        }
        ...
    }
}
```

### 10:17 - Edit USD live using USDKit and Spatial Preview

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/282/?time=617)

```swift
// Edit USD live using USDKit and Spatial Preview

import SpatialPreview
import USDKit

func applyLayoutVariant(named layoutVariantName: String) throws {
    let prim = stage.prim(at: SdfPath("/root/furniture"))
    try prim.variantSets?.setSelection("Layout", variantName: layoutVariantName)
}
```

### 10:49 - USD Stage Observations

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/282/?time=649)

```swift
// Edit USD live using Spatial Preview

import SpatialPreview
import USDKit

let observerToken: ObservationToken

observerToken = stage.addObserver(for: UsdStage.ObjectsDidChange.self) { notice in
    for path in notice.resyncedPaths {
        let prim = notice.stage.prim(at: path)
        guard prim.isValid else { continue }
        if prim.isAnnotation {
            // Handle annotation change
            break
        }
    }
}
```

### 11:13 - Annotation Spec

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/282/?time=673)

```swift
// Annotation spec example

AppleTextAnnotation {
    // The textual representation of this annotation
    string text

    // The identifier for this specific author
    uniform string author

    // An identifier that is unique to your data tracking system
    uniform string identifier
}

/__documentAnnotationGroup__
```

### 11:33 - Metadata for Object Manipulation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/282/?time=693)

```swift
// Metadata required for object manipulation in Quick Look

customData = {
    dictionary apple = {
        bool spatialEditable = 1
    }
}
```

### 12:16 - Session Options and Events

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/282/?time=736)

```swift
// Spatial Preview session options and events

import SpatialPreview
import USDKit

session.start(endpoint: endpoint, options: [.annotations, .perObjectManipulation, .export])

func listenForEvents(session: USDPreviewSession) async {
    for await event in session.events {
        if case .timeChanged(let time) = event {
            playbackModel.timeCode = time
        } else if case .playbackStateChanged(let isPlaying) = event {
            playbackModel.playbackStateChanged(isPlaying)
        }
    }
}
```

### 12:38 - Observe Session Progress

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/282/?time=758)

```swift
// Observe Spatial Preview session progress

import SpatialPreview
import USDKit

@State private var sessionProgress: Double = 0

var body: some View {
    ...
    .task(id: usdSession.map { ObjectIdentifier($0) }) {
        guard let session = usdSession else { return }
        for await fraction in Observations({ session.progress.fractionCompleted }) {
            sessionProgress = fraction
        }
    }
    .overlay(alignment: .bottom) {
        ProgressView(value: sessionProgress)
            .padding()
    }
}
```
