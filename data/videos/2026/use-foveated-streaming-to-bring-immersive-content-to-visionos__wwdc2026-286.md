---
source_url: "https://developer.apple.com/videos/play/wwdc2026/286/"
video_id: "wwdc2026-286"
title: "Use foveated streaming to bring immersive content to visionOS"
year: 2026
fetched_at: "2026-06-17T14:34:33+00:00"
---

# Use foveated streaming to bring immersive content to visionOS

## Title

Use foveated streaming to bring immersive content to visionOS

## Description

Find out how foveated streaming delivers remotely rendered scenes to Apple Vision Pro in full fidelity. Explore how this framework combines native visionOS capabilities with third-party streaming technologies completely wirelessly, demonstrated using an OpenXR scene and NVIDIA CloudXR. Learn about the FoveatedStreaming framework, integration with the NVIDIA CloudXR SDK, and how dynamically foveated streaming provides benefits while still preserving privacy.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/286/4/fa302edd-f95a-49f4-b51c-3899d49c6dec/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 248 | [Open](https://developer.apple.com/videos/play/wwdc2026/286/?time=0) |
| 4:08 | How Foveated Streaming works | 248 | 286 | [Open](https://developer.apple.com/videos/play/wwdc2026/286/?time=248) |
| 4:46 | Set up the streaming endpoint | 286 | 318 | [Open](https://developer.apple.com/videos/play/wwdc2026/286/?time=286) |
| 5:18 | Create a visionOS receiver app | 318 | 482 | [Open](https://developer.apple.com/videos/play/wwdc2026/286/?time=318) |
| 8:02 | Integrate with the streaming endpoint | 482 | 688 | [Open](https://developer.apple.com/videos/play/wwdc2026/286/?time=482) |
| 11:28 | Measure performance | 688 | 716 | [Open](https://developer.apple.com/videos/play/wwdc2026/286/?time=688) |
| 11:56 | Enhance with visionOS features | 716 | 836 | [Open](https://developer.apple.com/videos/play/wwdc2026/286/?time=716) |
| 13:56 | Next steps | 836 | 862 | [Open](https://developer.apple.com/videos/play/wwdc2026/286/?time=836) |

## Resources

- [Analyzing the performance of a foveated streaming session](https://developer.apple.com/documentation/FoveatedStreaming/analyzing-the-performance-of-a-foveated-streaming-session)
- [Establishing foveated streaming sessions with Apple Vision Pro](https://developer.apple.com/documentation/FoveatedStreaming/establishing-foveated-streaming-sessions-with-apple-vision-pro)
- [Streaming a CloudXR application to Apple Vision Pro with foveation](https://developer.apple.com/documentation/FoveatedStreaming/streaming-a-cloudxr-application-to-apple-vision-pro-with-foveation)
- [Creating a foveated streaming client on visionOS](https://developer.apple.com/documentation/FoveatedStreaming/creating-a-foveated-streaming-client-on-visionos)
- [Foveated Streaming](https://developer.apple.com/documentation/FoveatedStreaming)
- [StreamingSession: Streaming immersive content from a CloudXR™ application to visionOS and iOS](https://github.com/apple/StreamingSession)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/286/4/fa302edd-f95a-49f4-b51c-3899d49c6dec/downloads/wwdc2026-286_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/286/4/fa302edd-f95a-49f4-b51c-3899d49c6dec/downloads/wwdc2026-286_sd.mp4?dl=1)

## Related Video Links

- **WWDC26**: [Build next-generation experiences with visionOS 27](https://developer.apple.com/videos/play/wwdc2026/287)
- **WWDC26**: [visionOS Group Lab](https://developer.apple.com/videos/play/wwdc2026/8004)

## Summary

### 0:00 - Introduction

Overview of Foveated Streaming — a new framework in visionOS 26.4 that lets Apple Vision Pro connect to a PC and stream immersive OpenXR content with eye-tracking-based video optimization.

### 4:08 - How Foveated Streaming works

Learn the architecture: the visionOS receiver app uses the FoveatedStreaming framework, the streaming endpoint implements the Foveated Streaming Protocol, and NVIDIA CloudXR handles the OpenXR runtime and Wi-Fi/cloud streaming.

### 4:46 - Set up the streaming endpoint

Set up your Windows streaming endpoint using open-source sample code on GitHub, which includes a reference implementation of the Foveated Streaming Protocol and an example OpenXR application.

### 5:18 - Create a visionOS receiver app

Build your visionOS receiver app using FoveatedStreamingSession to connect and pair with the endpoint, present streamed content in an ImmersiveSpace, and enrich the UI with SwiftUI windows and progressive immersion.

### 8:02 - Integrate with the streaming endpoint

Configure your OpenXR client with the Foveated Streaming Protocol for authentication and pairing, and integrate the NVIDIA CloudXR runtime to handle input data, hand tracking, depth buffers, and alpha channel compositing.

### 11:28 - Measure performance

Use the Foveated Streaming instrument in Xcode to measure your stream bandwidth, pose latency, and frame rate, and diagnose performance issues before shipping.

### 11:56 - Enhance with visionOS features

Enhance your app with message channels to exchange data between the visionOS and OpenXR apps, ARKit to anchor virtual content to the physical world, and RealityKit to composite native 3D objects alongside the streamed content.

### 13:56 - Next steps

Download sample code on GitHub and developer.apple.com to get started, set up your own receiver app, and integrate your OpenXR client with the Foveated Streaming Protocol.

## Transcript

[00:07] Hi I'm Adrian and I'm an engineer at Apple.
[00:11] visionOS allows you to bring people to new worlds
[00:14] and create rich spatial applications.
[00:17] Some existing spatial apps require an external device, such as a PC.
[00:22] Or they're built with alternative technologies like OpenXR.
[00:26] Now there's a new way to enhance these apps for Apple Vision Pro.
[00:31] It's called Foveated Streaming!
[00:35] Foveated Streaming helps Apple Vision Pro connect to external devices,
[00:39] like a PC,
[00:40] to stream OpenXR content.
[00:43] visionOS automatically sends input data,
[00:46] like hands, controller positions, and microphone.
[00:50] And the device streams your OpenXR content as video and audio.
[00:55] We introduced the Foveated Streaming framework in visionOS 26.4
[01:00] and developers have already created some amazing experiences with it.
[01:04] For example, X-Plane 12 from Laminar Research
[01:07] brings a premium flight simulation experience to Apple Vision Pro.
[01:11] The X-Plane app on visionOS uses ARKit to understand your space and equipment,
[01:16] and streams the simulated experience from a PC.
[01:19] It feels incredible to interact with a physical flight simulator
[01:23] while fully immersed in the virtual world.
[01:25] You can look around the cockpit, or out the side windows.
[01:29] visionOS seamlessly blends the real and the virtual
[01:32] to deliver an immersive and effective simulation.
[01:36] iRacing, a motorsport racing game for PC,
[01:40] delivers an incredible sim racing experience on Apple Vision Pro.
[01:45] The iRacing Connect app uses ARKit hand tracking
[01:48] to match the position of your physical racing wheel with the virtual cockpit.
[01:52] So, you can see your hands holding the virtual wheel!
[01:56] And Innoactive brings Autodesk VRED to Apple Vision Pro.
[01:59] This enables designers and engineers
[02:01] to visualize massive 3D assets and simulations.
[02:06] In this video, designers at Kia use this technology
[02:09] to see their cars at one-to-one scale,
[02:12] and in rigorous detail.
[02:14] So, Foveated Streaming already enables some fantastic experiences
[02:17] on Apple Vision Pro.
[02:19] And the video quality is incredible,
[02:21] because our system intelligently optimizes the video stream.
[02:26] Foveated Streaming compresses video based on where a person is looking.
[02:31] We use the eye tracking technology in Apple Vision Pro
[02:34] to stream things you're focused on in higher detail.
[02:38] This sophisticated stream processing is built in to visionOS,
[02:42] so we've done the heavy lifting for you.
[02:45] It all happens so quickly that you don't even notice!
[02:48] Under the hood, visionOS comes with NVIDIA CloudXR™ streaming, built-in.
[02:54] This means that your immersive content is streamed
[02:56] with a high performance streaming protocol and with minimal latency.
[03:01] CloudXR™ is so performant that you can stream immersive content
[03:04] without any cables attached, over Wi-Fi.
[03:07] It can stream content from a local PC over your home network,
[03:11] or from the cloud.
[03:13] Your apps can also integrate with native visionOS frameworks.
[03:17] So you can build user interfaces with SwiftUI,
[03:20] you can mix your content and the real world with ARKit,
[03:23] and you can combine on-device RealityKit rendering
[03:26] with your streamed content.
[03:28] It's super easy to use.
[03:30] We've found that you can start streaming your OpenXR application in just one day.
[03:36] And in a week, you can enhance your application
[03:38] with capabilities that you can only find on visionOS.
[03:42] So let's talk all about it!
[03:44] First, I'll describe how Foveated Streaming works,
[03:46] and show you how to get started in just a few hours.
[03:50] Next, we will set up a visionOS app to display the streamed content.
[03:55] Then we'll set up your OpenXR client so that it can stream to Apple Vision Pro.
[04:00] And finally, I'll talk about how you can enhance your application with capabilities
[04:05] only possible on visionOS.
[04:08] So let's get started!
[04:10] Here is a block diagram that outlines the frameworks you will build on.
[04:14] Both for visionOS and for your streaming endpoint.
[04:17] Your OpenXR app should implement Apple's Foveated Streaming Protocol,
[04:22] which manages pairing with the device.
[04:25] Also, your app should use the OpenXR runtime
[04:29] provided by the NVIDIA CloudXR™ SDK.
[04:32] On visionOS, your app uses the FoveatedStreaming framework
[04:36] to connect to the streaming endpoint.
[04:39] And you can integrate with other visionOS frameworks
[04:41] such as ARKit, SwiftUI, and RealityKit.
[04:46] Let's begin by setting up your Streaming endpoint.
[04:49] We've provided an open source,
[04:51] end to end example on Apple's Github page.
[04:54] Our windows sample code contains a reference implementation
[04:57] of Apple's Foveated Streaming Protocol.
[05:01] We have also provided an example OpenXR application
[05:04] and helpful guides to help you set up the NVIDIA CloudXR™ runtime.
[05:09] So to get started, check out our Github page.
[05:12] And feel free to copy our reference implementation!
[05:15] This can help you set everything up in an afternoon.
[05:18] Next, let's talk about how to build a visionOS receiver app.
[05:24] The visionOS app you create welcomes people into your experience.
[05:29] It uses the FoveatedStreaming.framework to connect to streaming endpoints.
[05:34] And most importantly, it adds unique features to your experience
[05:38] by leveraging the great frameworks in visionOS.
[05:42] To get started, download our visionOS sample on developer.apple.com.
[05:47] You can use our sample code,
[05:49] both for visionOS and for Windows,
[05:51] to get your application streaming in an afternoon.
[05:55] For the remainder of the talk, I'll dig into how these samples work.
[05:59] To begin, let's talk more about the receiver app.
[06:03] The Foveated Streaming framework uses a session-based API.
[06:07] So your app should create a FoveatedStreamingSession.
[06:11] When you call connect,
[06:13] the framework will automatically present a list of endpoints
[06:16] your app can connect to.
[06:18] Apple Vision Pro must pair with your endpoint
[06:21] before beginning the stream.
[06:22] To do this, the endpoint presents a QR code with pairing information.
[06:27] We'll talk more about how to properly present this later.
[06:31] When the code is on screen,
[06:32] the framework automatically presents a user interface to scan.
[06:36] You scan the code by looking at it.
[06:39] Once you're connected, it's time to present the streamed content.
[06:43] You can do this with SwiftUI.
[06:45] On visionOS, you present spatial content with an ImmersiveSpace.
[06:50] If you pass a FoveatedStreamingSession to your ImmersiveSpace,
[06:53] it will include the streamed content.
[06:57] You can add additional windows,
[06:59] just like any other SwiftUI application.
[07:02] For example, our sample app adds a window to the scene
[07:05] to pause and resume the session.
[07:08] It also adds views to the ImmersiveSpace itself,
[07:11] like this widget to re-open the main window.
[07:15] And finally, it configures the immersive space
[07:17] to have a progressive immersion style.
[07:20] Progressive immersion is a great fit for Foveated Streaming.
[07:24] It allows people to view your experience through a portal,
[07:28] grounded in their physical environment.
[07:30] In fact, you have access to all of SwiftUI's features
[07:34] when using Foveated Streaming.
[07:36] So your streaming client can use native spatial gestures,
[07:39] and the visionOS look and feel.
[07:42] You can add SwiftUI windows to your app, including volumetric windows.
[07:47] And you can use immersion styles, like progressive immersion.
[07:50] If you're new to SwiftUI,
[07:52] there are a ton of resources to help you get started.
[07:55] I like the talk "Get started with building apps for spatial computing" from WWDC23.
[08:02] Now let's look at what your streaming endpoint needs to do
[08:05] to integrate with Foveated Streaming.
[08:08] I mentioned before that your OpenXR app needs to do two things.
[08:12] First, it should implement the Foveated Streaming Protocol,
[08:16] which handles authentication and pairing.
[08:19] Second, it should use the OpenXR runtime provided by the NVIDIA CloudXR™ SDK.
[08:26] Let's begin by talking about the Foveated Streaming Protocol.
[08:30] This is a lightweight, TCP-based connection
[08:33] which is established separately from the streaming connection.
[08:37] It helps to authenticate the secure foveated stream.
[08:41] It also communicates session state between visionOS and the endpoint.
[08:46] For details on the protocol format, see our article on developer.apple.com.
[08:52] We've also provided a reference implementation of the protocol
[08:55] on our Github page,
[08:56] so you can use that to get started.
[08:59] For example, here's what happens when your app calls connect().
[09:04] Endpoints become visible to your local network with Bonjour.
[09:09] When someone selects it, visionOS establishes a connection.
[09:14] Then, pairing occurs.
[09:16] And once that's done, the stream begins, and connect() returns.
[09:21] Let's dive in to the specific messages that are sent
[09:24] and received during barcode pairing.
[09:27] Messages in the Foveated Streaming Protocol are JSON-encoded.
[09:32] The protocol uses a request-acknowledge pattern.
[09:36] First, visionOS requests a connection,
[09:38] and if unpaired, it requests a pairing barcode.
[09:42] The barcode is also JSON-encoded.
[09:46] It contains two things:
[09:48] a client token,
[09:49] and a hash of the secure connection's certificate.
[09:52] Both of these are provided by the NVIDIA CloudXR™ SDK.
[09:59] visionOS will update your endpoint on the session status.
[10:04] And once the endpoint reports the content is ready, streaming begins.
[10:09] It's important that you monitor the session status
[10:12] to have a stable user experience.
[10:15] For example, when you take off the device,
[10:17] it goes to sleep.
[10:19] Just before, it informs your endpoint that the streaming session is paused.
[10:25] While asleep, all connections are severed.
[10:29] You should keep the endpoint available so that someone can reconnect
[10:32] when they put the device back on.
[10:35] Now, let's talk about how NVIDIA CloudXR™ integrates with your OpenXR client.
[10:40] NVIDIA CloudXR™ provides an OpenXR runtime for windows.
[10:45] Your OpenXR application automatically connects to this runtime,
[10:49] and CloudXR™ handles the streaming details.
[10:53] CloudXR provides visionOS input data to OpenXR automatically.
[10:58] For example, you can use the OpenXR extension for hand tracking.
[11:03] PlayStation VR2 Sense Controllers also pass through.
[11:08] We recommend using a depth buffer for the best experience.
[11:12] Also, provide an alpha channel to mix your content with the user's surroundings.
[11:17] For more information, see our article on developer.apple.com.
[11:22] You can also consult our sample code on Github
[11:24] to understand how to set up NVIDIA's runtime.
[11:28] Now that you have everything set up,
[11:29] let's talk about how to evaluate
[11:31] the performance of your streamed experience.
[11:34] We've provided an instrument in Xcode to measure statistics of the stream.
[11:40] The Foveated Streaming instrument
[11:42] informs you about the stream's bandwidth,
[11:44] pose latency, frame rate, and more.
[11:47] You can use this to diagnose issues with the streamed content.
[11:52] To learn more, see our article on developer.apple.com.
[11:56] Now that you have your streaming client up and running,
[11:58] I'll talk about some ways that you can enhance the experience
[12:01] with features you can only find on visionOS.
[12:06] As we've seen, your streaming experience is composed of two apps:
[12:10] the receiver app on visionOS
[12:13] and the host app on your streaming endpoint.
[12:17] The Foveated Streaming framework allows them
[12:19] to communicate with the message channels API.
[12:24] On visionOS, message channels are an API on FoveatedStreamingSession.
[12:29] And CloudXR provides an OpenXR extension for message channels.
[12:35] These messages are completely Opaque Data blobs,
[12:38] so you can send whatever you want!
[12:41] For example, you can present a SwiftUI interface to select a level in your game,
[12:46] and send a command to the OpenXR application
[12:48] to initiate the load.
[12:51] And while it's loading,
[12:52] the OpenXR app can report its progress.
[12:55] Or, your visionOS app can send ARKit data,
[12:58] to align the scene in the users's real space.
[13:02] X-Plane 12 is a great example of this.
[13:06] The visionOS app uses ARKit
[13:08] to find the location of a physical flight simulator.
[13:11] It uses message channels to sync this to the PC,
[13:14] so the real and the virtual are perfectly aligned.
[13:18] It's easy to use ARKit and message channels
[13:20] to enhance your OpenXR experience.
[13:23] FoveatedStreamingSession offers an API to convert between OpenXR
[13:27] and ARKit coordinate frames.
[13:29] As a reminder,
[13:30] controller and hand tracking are already built in!
[13:33] And use an alpha channel,
[13:34] to blend your content with a person's environment.
[13:37] You can also compose your streamed content with native RealityKit rendering!
[13:42] To do this, simply add a RealityView to your ImmersiveSpace.
[13:46] RealityKit content seamlessly composes with your streamed content.
[13:50] And if you supply depth to your OpenXR scene,
[13:53] the content will even occlude each other!
[13:56] And that concludes our session.
[13:58] I invite you to download and review our sample code,
[14:01] which makes it super easy for you to get started.
[14:04] Try to set up your own receiver app,
[14:06] and integrate your OpenXR client with our protocol.
[14:10] Have fun, and enjoy the rest of WWDC!

## Code

### 6:03 - Connect to a streaming endpoint

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/286/?time=363)

```swift
// Connect to a streaming endpoint

import SwiftUI
import FoveatedStreaming

struct ConnectView: View {
    let session: FoveatedStreamingSession

    var body: some View {
        Button("Connect") {
            Task {
                try await session.connect()
            }
        }
    }
}
```

### 6:44 - Display a Foveated Streaming session in your immersive space

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/286/?time=404)

```swift
// Display a Foveated Streaming session in your immersive space

import SwiftUI
import FoveatedStreaming

@main struct FoveatedStreamingSampleApp: App {
    private let session = FoveatedStreamingSession()

    var body: some SwiftUI.Scene {
        ImmersiveSpace(foveatedStreaming: session)
    }
}
```

### 6:55 - Compose SwiftUI content with Foveated Streaming

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/286/?time=415)

```swift
// Compose SwiftUI content with Foveated Streaming

import SwiftUI
import FoveatedStreaming

@main struct FoveatedStreamingSampleApp: App {
    private let session = FoveatedStreamingSession()
    private let appModel = AppModel()

    var body: some SwiftUI.Scene {
        Window("Main", id: appModel.mainWindowId) {
            ContentView(session: session)
                .environment(appModel)
                .environment(session)
                // ...
        }
      
        ImmersiveSpace(foveatedStreaming: session) {
            SpatialContainer {
                ReopenMainWindowView().environment(appModel)
                TransformStreamWidgetView().environment(session)
            }
        }
       
    }
}
```

### 13:42 - Compose RealityKit content with Foveated Streaming

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/286/?time=822)

```swift
// Compose RealityKit content with Foveated Streaming

import SwiftUI
import RealityKit
import FoveatedStreaming

@main struct FoveatedStreamingSampleApp: App {
    private let session = FoveatedStreamingSession()
    private let appModel = AppModel()

    var body: some SwiftUI.Scene {
        ImmersiveSpace(foveatedStreaming: session) {
            RealityView { content in
                // ...
            }
        }

    }
}
```
