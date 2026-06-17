---
source_url: "https://developer.apple.com/videos/play/wwdc2026/265/"
video_id: "wwdc2026-265"
title: "Build real-time apps and services with gRPC and Swift"
year: 2026
fetched_at: "2026-06-17T14:33:24+00:00"
---

# Build real-time apps and services with gRPC and Swift

## Title

Build real-time apps and services with gRPC and Swift

## Description

Build engaging live experiences with gRPC in your Swift app and backend. gRPC is an open-source RPC framework designed for high-performance, bidirectional streaming APIs. Explore how the gRPC Swift package provides a modern, safe runtime built with Swift concurrency. Learn how integrated tools streamline your workflow and help you deliver real-time features with ease.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/265/4/05249c6d-4136-4164-a8d0-5db0bbb22c7f/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 99 | [Open](https://developer.apple.com/videos/play/wwdc2026/265/?time=0) |
| 1:39 | Meet gRPC | 99 | 133 | [Open](https://developer.apple.com/videos/play/wwdc2026/265/?time=99) |
| 2:13 | App overview and demo setup | 133 | 210 | [Open](https://developer.apple.com/videos/play/wwdc2026/265/?time=133) |
| 3:30 | Defining the ListRaces RPC | 210 | 270 | [Open](https://developer.apple.com/videos/play/wwdc2026/265/?time=210) |
| 4:30 | Setting up Xcode to generate gRPC code | 270 | 470 | [Open](https://developer.apple.com/videos/play/wwdc2026/265/?time=270) |
| 7:50 | Managing the gRPC client lifecycle | 470 | 576 | [Open](https://developer.apple.com/videos/play/wwdc2026/265/?time=470) |
| 9:36 | Protobuf message format and binary efficiency | 576 | 753 | [Open](https://developer.apple.com/videos/play/wwdc2026/265/?time=576) |
| 12:33 | Implementing a bidirectional streaming RPC | 753 | 1211 | [Open](https://developer.apple.com/videos/play/wwdc2026/265/?time=753) |
| 20:11 | Deploying the service | 1211 | 1391 | [Open](https://developer.apple.com/videos/play/wwdc2026/265/?time=1211) |
| 23:11 | Next steps | 1391 | 1465 | [Open](https://developer.apple.com/videos/play/wwdc2026/265/?time=1391) |

## Resources

- [About gRPC](https://grpc.io/)
- [gRPC Swift Extras](https://github.com/grpc/grpc-swift-extras)
- [gRPC Swift Protobuf](https://github.com/grpc/grpc-swift-protobuf)
- [gRPC Swift NIO Transport](https://github.com/grpc/grpc-swift-nio-transport)
- [gRPC Swift](https://github.com/grpc/grpc-swift-2)
- [Swift on Server](https://www.swift.org/server/)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/265/4/05249c6d-4136-4164-a8d0-5db0bbb22c7f/downloads/wwdc2026-265_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/265/4/05249c6d-4136-4164-a8d0-5db0bbb22c7f/downloads/wwdc2026-265_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [Meet Containerization](https://developer.apple.com/videos/play/wwdc2025/346)
- **WWDC24**: [Explore the Swift on Server ecosystem](https://developer.apple.com/videos/play/wwdc2024/10216)
- **WWDC23**: [Meet Swift OpenAPI Generator](https://developer.apple.com/videos/play/wwdc2023/10171)

## Summary

### 0:00 - Introduction

Why hand-crafting networking code is error-prone, and how generating code from a service specification saves time and eliminates mistakes — setting up gRPC Swift as the approach for real-time experiences.

### 1:39 - Meet gRPC

gRPC is explained as a CNCF-standard remote procedure call framework that uses Protocol Buffers to define APIs as typed functions rather than HTTP endpoints.

### 2:13 - App overview and demo setup

A go-karting iOS app demo is introduced, showing how gRPC will replace static mock data with live server-fetched content.

### 3:30 - Defining the ListRaces RPC

The ListRaces RPC and its request/response messages are defined in a .proto file, covering fields, field numbers, types, and Protobuf Well Known Types.

### 4:30 - Setting up Xcode to generate gRPC code

The grpc-swift-nio-transport and grpc-swift-protobuf packages are added to the Xcode project, and the GRPCProtobufGenerator build plugin is configured to auto-generate Swift code from the proto file.

### 7:50 - Managing the gRPC client lifecycle

A shared ClientManager is introduced to reuse connections across views and disconnect the client when the app enters the background, reducing unnecessary latency.

### 9:36 - Protobuf message format and binary efficiency

The Protobuf binary serialization format is explained — using field numbers instead of names makes messages roughly half the size of equivalent JSON, benefiting mobile apps and service-to-service communication.

### 12:33 - Implementing a bidirectional streaming RPC

The FollowRace bidirectional streaming RPC is defined, implemented on the Swift server using async sequences and task groups, and wired up in the iOS app to stream live kart positions and standings.

### 20:11 - Deploying the service

The Swift server is containerised and deployed, then the app is updated to connect over TLS to the live production service.

### 23:11 - Next steps

Recap of the full gRPC workflow, with pointers to prototype your own integrations, explore the open-source GitHub repository, and contribute to the project.

## Transcript

[00:07] Hi, I'm George from the Swift Server team.
[00:10] In this video,
[00:11] I'll show you how you can build real time experiences
[00:14] in your apps and services with gRPC Swift.
[00:17] Dynamic app experiences usually depend
[00:20] on fetching data from a server,
[00:22] but working with services can be challenging.
[00:25] Hand crafting networking code
[00:27] to interact with a service can be time consuming.
[00:30] You start with some documentation,
[00:32] spend time crafting great APIs
[00:34] and end up with something that seems to work.
[00:36] But the documentation isn't always up-to-date,
[00:39] and maybe you made some mistakes along the way
[00:42] and the result can be something that doesn't always work as you expect.
[00:45] Fortunately, there's a better way.
[00:48] Many service APIs are defined separately in a specification
[00:52] which acts as the source of truth for the service.
[00:55] This allows you to generate the code required to interact with it,
[00:59] saving you time and eliminating errors.
[01:02] These benefits scale across all of the APIs
[01:04] that you need to interact with.
[01:07] A great option for HTTP based APIs is OpenAPI.
[01:12] It's widely used and has great support in Swift
[01:14] which my teammate Si talked about
[01:16] in the session named "Meet Swift OpenAPI Generator".
[01:21] We'll look at an alternative called gRPC.
[01:24] Then I'll show you how you can use it in your app to make simple requests
[01:29] and build real-time experiences using streaming RPCs.
[01:33] Then, we'll see how to implement a gRPC service
[01:36] and deploy it to the cloud.
[01:39] First though, let's talk about what gRPC is.
[01:43] gRPC is a framework for making remote procedure calls.
[01:48] It's a CNCF project and widely adopted industry standard.
[01:52] Like with OpenAPI you work with code that's generated from a specification,
[01:57] allowing you to start working with services quickly.
[02:00] But in gRPC your APIs are defined in terms of functions with input and outputs,
[02:07] rather than in terms of HTTP.
[02:10] Let's see how this works in practice.
[02:13] There's a new go karting league starting nearby.
[02:15] They've got a system which tracks everything
[02:17] from the schedule to all of the live race data,
[02:20] but they need a way to make that information available.
[02:24] I've been working on integrating an iOS app
[02:26] with their backend via a gRPC service.
[02:30] I've prepared a few views in the app
[02:32] and populated them with some example data.
[02:35] I can list the upcoming races.
[02:38] And then tap in to each to get more information.
[02:41] But it would be great to use gRPC to get this content from the server instead.
[02:46] A function to return the race schedule might be called list races.
[02:51] It could be called with the number of races to request
[02:54] and it would return the list of races.
[02:58] As a remote procedure call,
[02:59] the request message is sent by the client to the server,
[03:03] which executes the function
[03:04] and sends back the list of races as the response.
[03:08] Let's put this theory into practice
[03:10] and see how to use gRPC Swift in my app.
[03:14] I'll start by defining the service API.
[03:17] Then I'll add the required dependencies to my Xcode project,
[03:21] configure the gRPC build plugin to generate the code I need to call my service.
[03:26] And then, update my app to make a call to the server.
[03:30] The most common format for specifying gRPC services is called Protocol Buffers,
[03:35] or Protobuf for short.
[03:38] In a .proto file, I'll define the service with one RPC called ListRaces.
[03:44] It has a ListRacesRequest as the input
[03:47] and a ListRacesResponse as the output.
[03:50] The request message has one field called limit
[03:53] which is an integer representing the maximum number of races
[03:57] to include in the response.
[03:59] I've given it a default value of 100.
[04:02] Every field in a message is also assigned a unique field number.
[04:07] The response message contains a repeated Race field.
[04:10] Race is defined as a separate message and contains information such as its name,
[04:15] location, and championship as strings, the number of laps as an integer
[04:19] and the start time as a timestamp.
[04:22] The timestamp type is one of Protobuf's Well Known Types and defined elsewhere
[04:27] so I need to import its definition.
[04:30] Now that I've defined the service I can switch
[04:32] to Xcode to add the gRPC dependencies
[04:35] and configure the code generator.
[04:38] To get started, I need to add some dependencies to my project.
[04:41] I'll navigate to the Project Editor.
[04:46] Then, I'll select the Package Dependencies tab
[04:48] and then click plus.
[04:51] First, I'll add a dependency on grpc-swift-nio-transport
[04:55] which provides the high performance networking code
[04:57] built on top of the open source SwiftNIO library.
[05:02] Then I'll add a dependency
[05:04] on grpc-swift-protobuf which provides a build plugin
[05:07] for generating gRPC code from my proto file.
[05:13] Now that I've setup the dependencies,
[05:15] I can configure the target to use the build plugin.
[05:18] I'll select the app Target.
[05:20] Then, I'll select the Build Phases tab,
[05:22] and expand the section named Run Build Tool Plug-ins.
[05:26] Then I'll click the plus icon,
[05:28] select GRPCProtobufGenerator and click Add.
[05:32] The plugin scans the target directory for proto files
[05:36] and can be configured using a JSON config file.
[05:39] I'll add those to my target now.
[05:50] The JSON file configures what code is generated.
[05:54] Since this is an app I only need messages and clients,
[05:57] I don't need the server code.
[05:59] Now I can recompile the app to generate the code.
[06:03] As a security measure,
[06:04] you'll be asked to trust the plug-in the first time you use it.
[06:10] That's everything setup, I'm now ready to call my service.
[06:14] I'll open up the RaceScheduleView.
[06:22] And import the modules I need.
[06:26] The core module provides common gRPC runtime components,
[06:30] the HTTP module provides the networking code,
[06:33] and SwiftProtobuf lets us interact with our Protobuf messages.
[06:38] Next, I'll add a task modifier to the view
[06:41] in which I'll make the request.
[06:42] Inside the task,
[06:43] I'm going to use the withGRPCClient function to create a client.
[06:48] I'll do this inside a do catch block and just print the errors for now.
[06:53] gRPC Swift lets you configure the implementation used for networking.
[06:58] I'll use a SwiftNIO based one to connect to a server running locally on my Mac.
[07:04] The client passed to the closure only knows about the server.
[07:08] It doesn't know anything about the service.
[07:10] This is where the generated code comes in:
[07:13] I'll create a SwiftKart client,
[07:18] and initialize it with the gRPC client,
[07:22] then I'll create the request,
[07:26] call the list races RPC and await the response.
[07:33] Finally, I'll update the view with the new data
[07:36] by mapping the response from the server
[07:37] to the data model used by the view.
[07:42] And just like that we've fetched the race schedule from our local server.
[07:47] Finite Loops sounds fun, and it's starting soon!
[07:50] Before I go any further I need to make one important change.
[07:55] At the moment, my app creates a new gRPC client every time the view appears.
[08:00] This means each view needs to establish its own connection to the server,
[08:04] adding unnecessary latency.
[08:07] Instead, my app should create a client and share it between views
[08:11] so that connections can be reused.
[08:14] I can propagate the client via the app's environment.
[08:18] Clients should also be disconnected
[08:20] when the app enters the background to free up resources.
[08:24] In Xcode I'll add some code for a client manager I wrote earlier.
[08:36] Then I'll open the app entry point and create an instance of the manager.
[08:43] I'll make it available to child views via the environment modifier.
[08:48] I should also disconnect the client when the scene enters the background phase.
[08:52] To do that, I'll create a scene phase property
[08:56] and then watch it for changes.
[09:00] My manager class connects lazily
[09:02] when asked for a client so I don't need to do anything
[09:05] when the scene enters the active state.
[09:07] Now I'll use the manager in the RaceScheduleView.
[09:11] I'll add it to the view,
[09:15] and make it available in the preview.
[09:20] Finally I'll replace the withGRPCClient call with a call to the manager.
[09:28] That's my app setup and talking to my service using code
[09:32] generated from a service API defined in Protobuf.
[09:36] In addition to the Service API,
[09:38] Protobuf provides a message interchange format.
[09:42] SwiftProtobuf has a code generator
[09:45] so that you can work directly with Swift types
[09:47] that represent your messages.
[09:49] For example I can create a race message
[09:51] and populate the fields with the relevant information.
[09:55] When gRPC sends messages between the client and server,
[09:58] it serializes them to a binary representation.
[10:02] It uses the unique field number rather than name to identify each field.
[10:07] As a result, the Protobuf message
[10:09] is roughly half the size of the equivalent JSON message.
[10:13] Reducing message size is great for mobile apps
[10:17] where minimizing data transfer helps improve
[10:19] the performance of your network calls.
[10:21] This is especially important when network conditions are poor.
[10:26] This efficiency is great for other environments too,
[10:29] like service-to-service communication.
[10:32] And interprocess communication
[10:34] like in Apple's open source Containerization framework.
[10:37] It uses gRPC Swift to communicate over virtual sockets
[10:42] between the host operating system and a Linux Virtual Machine.
[10:46] gRPC Swift is also a key component in cloud services
[10:50] like Private Cloud Compute,
[10:51] iCloud Keychain and Photos, and SharePlay file sharing.
[10:55] But our use doesn't just power external facing services,
[10:59] gRPC runs deep into our internal infrastructure,
[11:02] such as in our OS build and release systems.
[11:06] One of gRPC's standout features is its first class support for streaming
[11:11] Many RPCs, like list races,
[11:14] simply send a single request message to the server
[11:17] which replies with a single response message.
[11:20] This is called a unary RPC.
[11:23] But RPCs can stream request and response messages,
[11:26] meaning there are three other types of RPC to explore.
[11:30] A client streaming RPC is when the client sends any number of messages to the server
[11:35] which replies with a single response message.
[11:38] Imagine each go kart streaming its telemetry data to the server.
[11:42] In server streaming RPCs the client sends a single request message to the server
[11:47] which replies with any number of response messages.
[11:51] Think about real-time updates, like a live text commentary feed.
[11:55] The final type is bidirectional streaming
[11:58] where the client and server can send each other any number of messages.
[12:03] I've got a great idea for how I can use this in my app
[12:05] to provide live race updates.
[12:08] The request messages will tell the server
[12:10] what type of events the client has subscribed to,
[12:13] and the response messages will contain the relevant events.
[12:17] The client can send more messages to the server when they change
[12:20] what events they're interested in receiving.
[12:25] My app has been making requests to a server running on my Mac
[12:28] which is also written in Swift.
[12:30] Let's take a look.
[12:33] Setting up the server is straightforward.
[12:35] I create a server object
[12:37] initialized with a transport,
[12:39] and the services it should offer.
[12:41] To start the server, I just call serve.
[12:45] The service is just a type
[12:47] that implements a protocol generated by the build plugin.
[12:51] You can see the list races RPC I implemented earlier:
[12:55] it's an async function
[12:56] which takes a request and returns a response.
[13:00] Implementing it is just a matter of querying the database for races,
[13:04] populating the message and then returning it.
[13:07] To incorporate the streaming RPC, I'll update the service definition,
[13:11] then I'll switch to the server and regenerate the code
[13:14] so I can implement the new RPC.
[13:16] And once that's done, I'll update the app to call it.
[13:20] I'll start by adding a FollowRace RPC to the service definition.
[13:25] Because the RPC streams request and response messages,
[13:29] I need to add the stream keyword before the input and output.
[13:33] Then I need to define the messages.
[13:36] The request message includes the name of the race to follow
[13:39] and a list of event types to subscribe to
[13:41] which is represented as an enum.
[13:44] The response type has a oneof field
[13:46] which is just like a Swift enum with associated values.
[13:50] The message can either hold the locations of each kart
[13:53] or the current race standings,
[13:55] which are defined as separate messages.
[13:58] Now that the service definition has been updated,
[14:01] I'll switch to the server in Xcode
[14:03] so I can work on implementing the new RPC.
[14:06] I'll build the project to regenerate the code.
[14:12] I have a build error now because the protocol has a new requirement
[14:15] that I haven't implemented yet, so I'll fill out a stub.
[14:21] This looks a bit different to the list races RPC because of the streaming.
[14:25] The request parameter is an async sequence of request messages
[14:29] and the response parameter is an object
[14:31] for writing response messages to the client.
[14:34] I know that I need to handle two streams of data simultaneously
[14:37] so I'll need a task group.
[14:41] I need to wait for the first request message
[14:43] so that I know the name of the race to track
[14:45] and which events the caller is interested in.
[14:48] I'll create an async iterator and await the first message.
[14:52] I'll store the events in a set protected by a mutex
[14:56] because two different tasks will need to access it concurrently.
[15:00] Then I'll add a task to the task group
[15:03] which calls the live race tracker with the name of the race to follow.
[15:10] This gives me an async sequence of events which I can then filter
[15:14] to only include the ones the client is currently interested in.
[15:21] I'll iterate the filtered events
[15:25] and create an empty response message.
[15:31] Then, I'll switch over the event and populate the message.
[15:35] First, I'll map the array of kart locations from the tracker
[15:39] to the data type used by the RPC.
[15:42] Then, I'll do the same for the standings.
[15:46] Now I'll write the message to the client.
[15:51] There are a few things left to do:
[15:54] the first is to continue consuming the request messages
[15:57] as the caller might change what events they're interested in.
[16:00] We'll use the end of the request stream
[16:02] as a signal that the client no longer wants any more events,
[16:05] so we can cancel the tasks running in the task group
[16:08] to stop sending back messages.
[16:11] Finally I'll restart my server so that the client can call the new RPC.
[16:18] That's the RPC implemented in the service, now I can update the app.
[16:23] I'll open the Xcode project for the app,
[16:24] and update the proto file to include the new RPC and messages.
[16:44] I'll build the project to regenerate the gRPC code.
[16:50] Then I'll navigate to the RaceInfoView.
[16:54] and add a NavigationLink to a LiveStreamView that I created earlier.
[16:59] Then I'll open up the live stream view.
[17:06] It displays a map that will draw annotations
[17:08] representing the positions of each kart in the race.
[17:12] There's also a toolbar button which opens a sheet
[17:14] to display a live leaderboard.
[17:17] The showLeaderboard property tracks whether this is displayed or not.
[17:21] The view already has properties
[17:23] to store the various bits of state I'm interested in,
[17:26] I just need to call the RPC
[17:27] and wire up the data received from the server.
[17:31] First, I'll add the imports I used earlier.
[17:34] Then I'll inject the client via the environment.
[17:42] Like before I'll create a task,
[17:47] and call manager.withClient.
[17:51] Then I'll create a kart client
[17:58] and call the FollowRace RPC.
[18:04] Its structure is different to the unary list races RPC.
[18:08] It has two closures, one for writing request messages
[18:11] and another for handling response messages.
[18:14] I need to send a request message every time the value of showLeaderboard changes.
[18:20] I'll use an AsyncStream to track it over time
[18:22] and store its continuation as a property.
[18:26] When showLeaderboard changes,
[18:28] I'll yield the new value to the continuation.
[18:32] I'll create the AsyncStream and its continuation in the task.
[18:39] I'll need to yield the current value of showLeaderboard to the stream
[18:42] as the initial value.
[18:45] In the first closure of the RPC I can iterate the stream,
[18:50] and send a message to the server for each value.
[18:55] If the leaderboard is being shown I'll add the standings event.
[19:02] And then I'll write the message to the server.
[19:07] In the response closure,
[19:08] I'll iterate the messages and update the view state for each event.
[19:11] I'll use a helper method for handling the events.
[19:16] I'll switch over the event
[19:17] and map each to the data type used by the view.
[19:22] I'll start with the kart locations.
[19:24] And then I'll do the same for the standings
[19:29] Finally, I'll iterate the response messages
[19:31] and call the helper for each event.
[19:45] Let's check it out.
[19:49] It looks like a race is about to start at Apple Park.
[19:53] They're heading down towards the Rainbow Arches
[19:56] and now it looks like they're turning right towards the Duck Pond.
[20:00] Monty's in the lead, followed closely by Pepper and Bo.
[20:04] That's great, but I still haven't achieved my goal
[20:06] of making the information available to spectators
[20:09] because the service is running locally.
[20:11] Let's deploy it to the cloud
[20:13] so that it's available to everyone using the app.
[20:16] I'm using Google Cloud Platform to host my service,
[20:19] but you could use another platform like AWS or Fly.io.
[20:24] The approach will be similar but the exact steps will be different.
[20:28] Most servers run Linux and that's what I'll deploy to today.
[20:32] I don't need to make any code changes
[20:34] but I do need to package up the server executable
[20:37] into a container image with its runtime dependencies.
[20:41] Then I'll publish the image to my cloud provider's image registry.
[20:46] After that I'll create a deployment.
[20:48] Finally I'll update the app to target the deployed service.
[20:53] I'll start by creating a Containerfile
[20:55] which describes the steps required to build the container image.
[21:00] I'll use swift:latest as the base image.
[21:03] Next, I'll set the working directory,
[21:05] and copy over the package manifest and source files.
[21:09] Then I'll build the server in release mode and copy it into a known location.
[21:14] At this point, I have the server executable in my image,
[21:18] but it also contains the whole Swift toolchain.
[21:21] I don't need all of that to run my server
[21:23] and it makes the image much larger than it needs to be.
[21:27] I'll use a multi-stage build
[21:29] and copy the binary into a swift:slim runtime image.
[21:33] Finally, I expose a port and set the entry point to be the server.
[21:38] That's the Containerfile written,
[21:40] at this point I would build and publish the image
[21:43] to a container registry
[21:45] but that will take a few minutes,
[21:46] so I'll use one I published earlier.
[21:49] In the terminal I can use the gcloud run deploy command.
[21:55] I'll provide the name of the deployment, the image name and the region.
[22:00] Then I need to specify that my service uses http2
[22:04] and allows unauthenticated requests.
[22:08] When the deployment finishes, it prints out the URL for the service
[22:11] which I'll need when I update the client, so I'll copy it now.
[22:17] I'll switch back to the app and open the ClientManager.
[22:21] I'll update the connect target to the DNS name of the service
[22:24] from the deploy command.
[22:26] Then I'll enable TLS by changing the transport security option
[22:30] from plaintext to TLS.
[22:37] Let's test it out.
[22:48] It looks like we just made the start of the Finite Loops race.
[22:53] Oh what a disastrous start for Pepper,
[22:55] as Monty takes first position, followed closely by Mycroft and Kiko.
[23:00] The drivers are turning into the Infinite Loop campus.
[23:04] Pepper's gained back a few positions.
[23:07] It looks like we're in for a great race here.
[23:11] I've shown you how to use gRPC Swift
[23:13] to build great live experiences in your apps,
[23:16] and how it can simplify app-to-server communication
[23:19] from defining a service, generating code,
[23:22] all the way through to implementing and deploying a service to the cloud.
[23:26] And that's just the start.
[23:28] gRPC Swift has plenty of built in features
[23:31] to help you take your application from prototype to production
[23:35] Whether that's integration with other Swift packages
[23:38] like Swift OTel or Swift service lifecycle.
[23:41] Or advanced connection management features like custom transports and name resolvers,
[23:46] and client side load balancing.
[23:48] You're now ready to use gRPC in your app:
[23:52] why not prototype part of the app to server interactions
[23:55] and see how simple gRPC Swift makes the workflow.
[23:59] Or you could try out one of the tutorials
[24:01] and examples in the project's repository available on GitHub.
[24:06] Because the project is open source,
[24:07] you can also contribute, whether that's asking questions,
[24:10] improving documentation, or proposing and implementing new features.
[24:15] Thank you for watching and see you on track!

## Code

### 3:38 - ListRaces RPC definition

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=218)

```swift
edition = "2024";

import "google/protobuf/timestamp.proto";

service SwiftKartService {
  rpc ListRaces(ListRacesRequest) returns (ListRacesResponse);
}

message ListRacesRequest {
  int32 limit = 1 [default = 100];
}

message ListRacesResponse {
  repeated Race races = 1;
}

message Race {
  string name = 1;
  string location = 2;
  google.protobuf.Timestamp start_time = 3;
  int32 laps = 4;
  string championship = 5;
}
```

### 5:55 - grpc-swift-proto-generator-config.json

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=355)

```swift
{
    "generate": {
        "clients": true,
        "servers": false,
        "messages": true
    }
}
```

### 6:24 - Add gRPC imports

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=384)

```swift
import GRPCCore
import GRPCNIOTransportHTTP2
import SwiftProtobuf
```

### 6:38 - Create a gRPC client connected to a local server

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=398)

```swift
.task {
    do {
        try await withGRPCClient(
            transport: .http2NIOTS(
                address: .ipv4(host: "127.0.0.1", port: 8080),
                transportSecurity: .tls
            )
        ) { client in
            <#code#>
        }
    } catch {
        print("gRPC error: \(error)")
    }
}
```

### 7:14 - Call the ListRaces RPC and update the view

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=434)

```swift
.task {
    do {
        try await withGRPCClient(
            transport: .http2NIOTS(
                address: .ipv4(host: "127.0.0.1", port: 8080),
                transportSecurity: .tls
            )
        ) { client in
            let kart = SwiftKartService.Client(wrapping: client)
            let request = ListRacesRequest()
            let response = try await kart.listRaces(request)
            self.races = response.races.map { race in
                RaceInfo(
                    name: race.name,
                    location: race.location,
                    startTime: race.startTime.date,
                    championship: race.championship,
                    laps: Int(race.laps),
                    drivers: race.drivers
                )
            }
        }
    } catch {
        print("gRPC error: \(error)")
    }
}
```

### 8:30 - ClientManager.swift

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=510)

```swift
import GRPCCore
import GRPCNIOTransportHTTP2
import Synchronization
import SwiftUI

@Observable
final class ClientManager: Sendable {
    fileprivate let state = Mutex(State.disconnected)

    static func makeTransport() throws -> HTTP2ClientTransport.TransportServices {
        try .http2NIOTS(
            target: .ipv4(address: "127.0.0.1", port: 8080),
            transportSecurity: .plaintext
        )
    }

    func withClient(
        body: (_ client: GRPCClient<HTTP2ClientTransport.TransportServices>) async throws -> Void
    ) async throws {
        let client = try connectIfNecessary()
        try await body(client)
    }

    private func connectIfNecessary() throws -> GRPCClient<HTTP2ClientTransport.TransportServices> {
        try self.state.withLock { state in
            try state.connectIfNecessary()
        }
    }

    func disconnect() {
        let client = self.state.withLock { state in
            state.disconnect()
        }

        client?.beginGracefulShutdown()
    }
}

extension ClientManager {
    enum State {
        case connected(GRPCClient<HTTP2ClientTransport.TransportServices>, Task<Void, any Error>)
        case disconnected
    }
}

extension ClientManager.State {
    mutating func connectIfNecessary() throws -> GRPCClient<HTTP2ClientTransport.TransportServices> {
        switch self {
        case .connected(let client, _):
            return client

        case .disconnected:
            let client = try GRPCClient(transport: ClientManager.makeTransport())
            let task = Task { try await client.runConnections() }
            self = .connected(client, task)
            return client
        }
    }

    mutating func disconnect() -> GRPCClient<HTTP2ClientTransport.TransportServices>? {
        switch self {
        case .connected(let client, _):
            self = .disconnected
            return client
        case .disconnected:
            return nil
        }
    }
}
```

### 8:39 - Propagate ClientManager to child views

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=519)

```swift
import SwiftUI

@main
struct SwiftKartApp: App {
    let manager = ClientManager()

    var body: some Scene {
        WindowGroup {
            RaceScheduleView()
                .environment(manager)
        }
    }
}
```

### 8:52 - Disconnect ClientManager when the scene enters the background phase

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=532)

```swift
import SwiftUI

@main
struct SwiftKartApp: App {
    let manager = ClientManager()
    @Environment(\.scenePhase) private var scenePhase

    var body: some Scene {
        WindowGroup {
            RaceScheduleView()
                .environment(manager)
        }
        .onChange(of: scenePhase) { _, newPhase in
            switch newPhase {
            case .background :
                manager.disconnect()
            case .inactive, .active:
                break
            @unknown default:
                break
            }
        }
    }
}
```

### 9:12 - Inject ClientManager into the view via @Environment

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=552)

```swift
@Environment(ClientManager.self) var manager
```

### 9:21 - Replace withGRPCClient with manager.withClient

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=561)

```swift
.task {
    do {
        try await manager.withClient { client in
            let kart = SwiftKartService.Client(wrapping: client)
            let request = ListRacesRequest()
            let response = try await kart.listRaces(request)
            self.races = response.races.map { race in
                RaceInfo(
                    name: race.name,
                    location: race.location,
                    startTime: race.startTime.date,
                    championship: race.championship,
                    laps: Int(race.laps),
                    drivers: race.drivers
                )
            }
        }
    } catch {
        print("gRPC error: \(error)")
    }
}
```

### 9:41 - Using SwiftProtobuf

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=581)

```swift
var race = Race()
race.name = "Duck Pond Dash"
race.location = "Apple Park, Cupertino"
race.startTime = .init(roundingTimeIntervalSince1970: 1_781_198_600)
race.laps = 6
race.championship = "Corporate Cup"
race.drivers = ["Monty", "Pepper", "Mycroft", "Pancakes", "Duke", "Kiko", "Sissi", "Bo"]

try race.serializedBytes()
```

### 12:32 - Server

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=752)

```swift
let server = GRPCServer(
    transport: .http2NIOPosix(
        address: .ipv4(host: "127.0.0.1", port: 8080),
        transportSecurity: .plaintext
    ),
    services: [Service()]
)
try await server.serve()
```

### 12:45 - Service

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=765)

```swift
struct Service: SwiftKartService.SimpleServiceProtocol {
    private let database = RaceDB()

    func listRaces(
        request: ListRacesRequest,
        context: ServerContext
    ) async throws -> ListRacesResponse {
        var response = ListRacesResponse()
        response.races = await database.listRaces(atMost: request.limit)
        return response
    }
}
```

### 13:20 - swift_kart_service.proto

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=800)

```swift
edition = "2024";

import "google/protobuf/duration.proto";
import "google/protobuf/timestamp.proto";

service SwiftKartService {
  rpc ListRaces(ListRacesRequest) returns (ListRacesResponse);
  rpc FollowRace(stream FollowRaceRequest) returns (stream FollowRaceResponse);
}

message ListRacesRequest {
  int32 limit = 1 [default = 100];
}

message ListRacesResponse {
  repeated Race races = 1;
}

message Race {
  string name = 1;
  string location = 2;
  google.protobuf.Timestamp start_time = 3;
  int32 laps = 4;
  string championship = 5;
  repeated string drivers = 6;
}

message FollowRaceRequest {
  string race_name = 1;
  repeated RaceEventType event_types = 2;
}

enum RaceEventType {
  RACE_EVENT_TYPE_UNSPECIFIED = 0;
  RACE_EVENT_TYPE_KART_LOCATIONS = 1;
  RACE_EVENT_TYPE_STANDINGS = 2;
}

message FollowRaceResponse {
  oneof event {
    KartLocations locations = 1;
    Standings standings = 2;
  }
}

message KartLocations {
  message Kart {
    int32 number = 1;
    double latitude = 2;
    double longitude = 3;
    google.protobuf.Timestamp recorded_at = 4;
  }
  repeated Kart karts = 1;
}

message Standings {
  message Entry {
    int32 kart_number = 1;
    google.protobuf.Duration gap_to_leader = 2;
    int32 position = 3;
    int32 lap = 4;
  }

  repeated Entry entries = 1;
}
```

### 14:16 - FollowRace stub

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=856)

```swift
func followRace(
    request: RPCAsyncSequence<FollowRaceRequest, any Error>,
    response: RPCWriter<FollowRaceResponse>,
    context: ServerContext
) async throws {
    throw RPCError(code: .unimplemented, message: "FollowRace is unimplemented")
}
```

### 14:38 - Implement the FollowRace RPC

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=878)

```swift
func followRace(
    request: RPCAsyncSequence<FollowRaceRequest, any Error>,
    response: RPCWriter<FollowRaceResponse>,
    context: ServerContext
) async throws {
    try await withThrowingTaskGroup { group in
        var iterator = request.makeAsyncIterator()
        guard let first = try await iterator.next() else { return }
        let eventTypes = Mutex(Set(first.eventTypes))

        group.addTask {
            let events = tracker.events(forRace: first.raceName).filter { event in
                eventTypes.withLock { $0.contains(event.type) }
            }

            for await event in events {
                var message = FollowRaceResponse()
                switch event {
                case .locations(let locations):
                    message.locations.karts = locations.map { location in
                        var kart = KartLocations.Kart()
                        kart.number = Int32(location.number)
                        kart.latitude = location.latitude
                        kart.longitude = location.longitude
                        return kart
                    }
                case .standings(let standings):
                    message.standings.entries = standings.map { standing in
                        var entry = Standings.Entry()
                        entry.gapToLeader = .init(rounding: standing.delta, rule: .towardZero)
                        entry.kartNumber = Int32(standing.kartNumber)
                        entry.lap = Int32(standing.lap)
                        entry.position = Int32(standing.position)
                        return entry
                    }
                }

                try await response.write(message)
            }
        }

        while let next = try await iterator.next() {
            eventTypes.withLock { $0 = Set(next.eventTypes) }
        }

        group.cancelAll()
    }
}
```

### 16:39 - swift_kart_service.proto

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=999)

```swift
edition = "2024";

import "google/protobuf/duration.proto";
import "google/protobuf/timestamp.proto";

service SwiftKartService {
  rpc ListRaces(ListRacesRequest) returns (ListRacesResponse);
  rpc FollowRace(stream FollowRaceRequest) returns (stream FollowRaceResponse);
}

message ListRacesRequest {
  int32 limit = 1 [default = 100];
}

message ListRacesResponse {
  repeated Race races = 1;
}

message Race {
  string name = 1;
  string location = 2;
  google.protobuf.Timestamp start_time = 3;
  int32 laps = 4;
  string championship = 5;
  repeated string drivers = 6;
}

message FollowRaceRequest {
  string race_name = 1;
  repeated RaceEventType event_types = 2;
}

enum RaceEventType {
  RACE_EVENT_TYPE_UNSPECIFIED = 0;
  RACE_EVENT_TYPE_KART_LOCATIONS = 1;
  RACE_EVENT_TYPE_STANDINGS = 2;
}

message FollowRaceResponse {
  oneof event {
    KartLocations locations = 1;
    Standings standings = 2;
  }
}

message KartLocations {
  message Kart {
    int32 number = 1;
    double latitude = 2;
    double longitude = 3;
    google.protobuf.Timestamp recorded_at = 4;
  }
  repeated Kart karts = 1;
}

message Standings {
  message Entry {
    int32 kart_number = 1;
    google.protobuf.Duration gap_to_leader = 2;
    int32 position = 3;
    int32 lap = 4;
  }

  repeated Entry entries = 1;
}
```

### 16:40 - swift_kart_service.proto

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=1000)

```swift
edition = "2024";

import "google/protobuf/timestamp.proto";

service SwiftKartService {
  rpc ListRaces(ListRacesRequest) returns (ListRacesResponse);
}

message ListRacesRequest {
  int32 limit = 1 [default = 100];
}

message ListRacesResponse {
  repeated Race races = 1;
}

message Race {
  string name = 1;
  string location = 2;
  google.protobuf.Timestamp start_time = 3;
  int32 laps = 4;
  string championship = 5;
  repeated string drivers = 6;
}
```

### 16:56 - Navigation link to LiveStreamView

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=1016)

```swift
NavigationLink(destination: LiveStreamView(race: race)) {
    Text("Live stream")
}
```

### 17:32 - Call the FollowRace RPC in the LiveStreamView

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=1052)

```swift
import SwiftUI
import GRPCCore
import GRPCNIOTransportHTTP2
import SwiftProtobuf

struct LiveStreamView: View {
    private let race: RaceInfo

    @Environment(ClientManager.self) var manager
    @State private var tracking: KartTrackingViewModel
    @State private var standings: [StandingsEntry] = []
    @State private var showLeaderboard = false
    @State private var continuation: AsyncStream<Bool>.Continuation?

    init(race: RaceInfo) {
        self.race = race
        self.tracking = KartTrackingViewModel(race: race)
    }

    var body: some View {
        VStack {
            KartTrackingMapView(viewModel: tracking)
                .ignoresSafeArea()
                .onAppear { tracking.start() }
                .onDisappear { tracking.stop() }
        }
        .onChange(of: showLeaderboard) { _, newValue in
            continuation?.yield(newValue)
        }
        .sheet(isPresented: $showLeaderboard) {
            LeaderboardView(race: race, standings: standings)
                .presentationDetents([.fraction(0.3), .medium, .large])
                .presentationBackgroundInteraction(.enabled)
        }
        .toolbar {
            Toggle(isOn: $showLeaderboard) {
                Label("Leaderboard", systemImage: "list.number")
            }
        }
        .toolbarBackgroundVisibility(.visible, for: .navigationBar)
        .task {
            do {
                let (stream, continuation) = AsyncStream.makeStream(of: Bool.self)
                self.continuation = continuation
                continuation.yield(showLeaderboard)

                try await manager.withClient { client in
                    let kart = SwiftKartService.Client(wrapping: client)
                    try await kart.followRace { requestStream in
                        for await showLeaderboard in stream {
                            var message = FollowRaceRequest()
                            message.raceName = race.name
                            message.eventTypes = [.kartLocations]
                            if showLeaderboard {
                                message.eventTypes.append(.standings)
                            }
                            try await requestStream.write(message)
                        }
                    } onResponse: { responseStream in
                        for try await message in responseStream.messages {
                            if let event = message.event {
                                await handleEvent(event)
                            }
                        }
                    }

                }
            } catch {
                print("gRPC error: \(error)")
            }
        }
    }

    @MainActor
    private func handleEvent(_ event: FollowRaceResponse.OneOf_Event) {
        switch event {
        case .locations(let locations):
            self.tracking.updateKartCoordinates(
                locations.karts.map {
                    TrackedKart(number: $0.number, latitude: $0.latitude, longitude: $0.longitude)
                }
            )
        case .standings(let standings):
            self.standings = standings.entries.map {
                StandingsEntry(
                    kartNumber: $0.kartNumber,
                    secondsToLeader: $0.gapToLeader.timeInterval,
                    position: $0.position,
                    lap: $0.lap
                )
            }
        }
    }
}

#Preview {
    NavigationStack {
        LiveStreamView(race: .example4)
            .environment(ClientManager())
    }
}
```

### 20:55 - Containerfile

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=1255)

```swift
FROM swift:latest AS builder

# Copy sources into /app
WORKDIR /app
COPY Package.swift Package.resolved .
COPY Sources/ Sources/

# Build the server
RUN swift build -c release --product server
RUN cp "$(swift build -c release --show-bin-path)/server" /usr/bin/server

# Copy the binary from the builder into a smaller runtime image.
FROM swift:slim
COPY --from=builder /usr/bin/server /usr/bin/server

EXPOSE 8080
ENTRYPOINT ["/usr/bin/server"]
```

### 21:56 - Deploy service

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=1316)

```swift
gcloud run deploy wwdc-demo-server \
  --image us-central1-docker.pkg.dev/wwdc26/wwdc-demo-server/wwdc-demo-server:latest \
  --region us-central1 \
  --use-http2 \
  --allow-unauthenticated
```

### 22:22 - Target deployed service

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/265/?time=1342)

```swift
static func makeTransport() throws -> HTTP2ClientTransport.TransportServices {
    try .http2NIOTS(
        target: .dns(host: "wwdc-demo-server-863666503339.us-central1.run.app"),
        transportSecurity: .tls
    )
}
```
