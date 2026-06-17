---
source_url: "https://developer.apple.com/videos/play/wwdc2025/286/"
video_id: "wwdc2025-286"
title: "Meet the Foundation Models framework"
year: 2025
fetched_at: "2026-06-17T14:42:21+00:00"
---

# Meet the Foundation Models framework

## Title

Meet the Foundation Models framework

## Description

Learn how to tap into the on-device large language model behind Apple Intelligence! This high-level overview covers everything from guided generation for generating Swift data structures and streaming for responsive experiences, to tool calling for integrating data sources and sessions for context management. This session has no prerequisites.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/286/4/6f221dca-f35f-4dad-bfec-0ec0970849bb/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 125 | [Open](https://developer.apple.com/videos/play/wwdc2025/286/?time=0) |
| 2:05 | The model | 125 | 320 | [Open](https://developer.apple.com/videos/play/wwdc2025/286/?time=125) |
| 5:20 | Guided generation | 320 | 465 | [Open](https://developer.apple.com/videos/play/wwdc2025/286/?time=320) |
| 7:45 | Snapshot streaming | 465 | 688 | [Open](https://developer.apple.com/videos/play/wwdc2025/286/?time=465) |
| 11:28 | Tool calling | 688 | 971 | [Open](https://developer.apple.com/videos/play/wwdc2025/286/?time=688) |
| 16:11 | Stateful session | 971 | 1262 | [Open](https://developer.apple.com/videos/play/wwdc2025/286/?time=971) |
| 21:02 | Developer experience | 1262 | 1404 | [Open](https://developer.apple.com/videos/play/wwdc2025/286/?time=1262) |

## Resources

- [Human Interface Guidelines: Generative AI](https://developer.apple.com/design/human-interface-guidelines/generative-ai)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/286/4/6f221dca-f35f-4dad-bfec-0ec0970849bb/downloads/wwdc2025-286_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/286/4/6f221dca-f35f-4dad-bfec-0ec0970849bb/downloads/wwdc2025-286_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [Code-along: Bring on-device AI to your app using the Foundation Models framework](https://developer.apple.com/videos/play/wwdc2025/259)
- **WWDC25**: [Deep dive into the Foundation Models framework](https://developer.apple.com/videos/play/wwdc2025/301)
- **WWDC25**: [Discover machine learning & AI frameworks on Apple platforms](https://developer.apple.com/videos/play/wwdc2025/360)
- **WWDC25**: [Explore prompt design & safety for on-device foundation models](https://developer.apple.com/videos/play/wwdc2025/248)

## Summary

### 0:00 - Introduction

The Foundation Models framework provides you with access to an on-device Large Language Model for macOS, iOS, iPadOS, and visionOS. The framework enables you to create personalized and innovative features such as search suggestions, itineraries, and in-game dialog, all while prioritizing user privacy as data remains on-device and can operate offline. The framework is optimized for content generation, text summarization, and user input analysis. To assist developers, Apple has prepared a series of videos that cover the framework's overview, guided generation, streaming APIs, tool calling, multi-turn support, and seamless integration into the Apple developer ecosystem.

### 2:05 - The model

Xcode's new Playgrounds feature is the optimal starting point to experiment with prompting the on-device large language model. With just a few lines of code, you can test prompts and see the model's responses in real-time. The on-device model, though impressive with 3 billion parameters, is optimized for specific tasks like summarization, extraction, and classification, and is not suitable for world knowledge or advanced reasoning. Break down tasks into smaller pieces to maximize its effectiveness. Guided Generation, a core component of the FoundationModels framework, addresses the challenge of integrating model output into apps. It enables you to build features more reliably by providing a structured approach to model generation, overcoming the limitations of relying on the model to produce easily parsable formats like JSON or CSV.

### 5:20 - Guided generation

With the import of FoundationModels, two new macros, '@Generable' and '@Guide', are introduced. '@Generable' enables the description of types for model-generated instances, which can be constructed from primitives, arrays, and composed or recursive types. '@Guide' provides natural language descriptions of properties and controls generated values, ensuring structural correctness through constrained decoding. This Guided Generation approach simplifies prompts, improves model accuracy, and speeds up inference. It allows you to receive rich Swift objects directly from the model, which can be easily mapped onto engaging views, all without needing to specify the output format in the prompt.

### 7:45 - Snapshot streaming

The FoundationModels framework differs from traditional token-based delta streaming for large language models. Instead, it streams snapshots — partially generated responses with optional properties — which are more robust and convenient for handling structured output. This approach leverages the '@Generable' macro, which produces a 'PartiallyGenerated' type mirroring the outer structure with optional properties. The 'streamResponse' method returns an async sequence of these partially generated types, enabling seamless integration with declarative frameworks like SwiftUI. Use SwiftUI animations and transitions to enhance user experience during streaming. Proper consideration of view identity and property declaration order is also crucial for optimal results.

### 11:28 - Tool calling

Tool calling enables an AI model to execute custom code within an app, enhancing its capabilities. This feature allows the model to autonomously decide when to use external tools to retrieve information or perform actions, such as querying restaurants, hotels, or weather data, based on the context of the person's request. The model can integrate with various sources of truth, like MapKit, to provide accurate and up-to-date information. This process involves the model generating tool calls, which are then automatically executed by the FoundationModels framework, and the results are inserted back into the conversation transcript for the model to use in formulating its final response.

### 16:11 - Stateful session

The Foundation Models framework enables stateful sessions with an on-device general-purpose model. You can provide custom instructions to guide the model's responses, specifying style and verbosity, though this is optional. You set your instructions, which are distinct from user prompts, and the model is trained to obey instructions over prompts to enhance security. Within a session, the model retains context across multi-turn interactions, allowing it to understand and refer to previous prompts and responses. The transcript property can be used to inspect these interactions. The framework also offers built-in specialized use cases, such as the content-tagging adapter, which supports tag generation, entity extraction, and topic detection. Customize these adapters for specific needs. Before creating a session, check the model's availability because it can only run on Apple Intelligence-enabled devices in supported regions. Proper error handling is also essential to manage potential issues like guardrail violations, unsupported languages, or exceeded context windows.

### 21:02 - Developer experience

Playgrounds enable rapid iteration of prompts for large language models within an app project, allowing you to access all project types. The new Instruments app profiling template helps optimize latency by identifying areas for improvement in model requests and prompt verbosity. You are encouraged to provide feedback through Feedback Assistant

## Transcript

[00:07] Hi, I’m Erik.
[00:08] And I’m Yifei.
[00:09] And today, we are so excited to get the privilege of introducing you to the new
[00:14] Foundation Models framework!
[00:17] The Foundation Models framework gives you access
[00:20] to the on-device Large Language Model
[00:23] that powers Apple Intelligence, with a convenient and powerful Swift API.
[00:28] It is available on macOS, iOS, iPadOS, and visionOS!
[00:34] You can use it to enhance existing features in your apps,
[00:37] like providing personalized search suggestions.
[00:40] Or you can create completely new features,
[00:42] like generating an itinerary in a travel app,
[00:45] all on-device.
[00:47] You can even use it to create dialog on-the-fly for characters in a game.
[00:53] It is optimized for generating content, summarizing text,
[00:57] analyzing user input and so much more.
[01:01] All of this runs on-device,
[01:03] so all data going into and out of the model stays private.
[01:08] That also means it can run offline!
[01:11] And it’s built into the operating system, so it won’t increase your app size.
[01:16] It’s a huge year,
[01:17] so to help you get the most out of the FoundationModels framework,
[01:21] we’ve prepared a series of videos.
[01:24] In this first video, we’ll be giving you a high level overview
[01:28] of the framework in its entirety.
[01:30] Starting with the details of the model.
[01:33] We will then introduce guided generation
[01:36] which allows you to get structured output in Swift,
[01:39] and the powerful streaming APIs that turn latency into delight.
[01:44] We will also talk about tool calling, which allows the model to autonomously
[01:49] execute code you define in your app.
[01:53] Finally, we will finish up
[01:54] with how we provide multi-turn support with stateful sessions,
[01:59] and how we seamlessly integrate the framework
[02:02] into the Apple developer ecosystem.
[02:04] The most important part of the framework, of course, is the model that powers it.
[02:10] And the best way to get started with prompting the model,
[02:13] is to jump into Xcode.
[02:15] Testing out a variety of prompts to find what works best
[02:18] is an important part of building with large language models,
[02:22] and the new Playgrounds feature in Xcode is the best way to do that.
[02:26] With just a few lines of code,
[02:28] you can immediately start prompting the on-device model.
[02:31] Here I’ll ask it to generate a title for a trip to Japan,
[02:35] and the model’s output will appear in the canvas on the right.
[02:40] Now, I want to see if this prompt works well for other destinations too.
[02:44] In a #Playground, you can access types defined in your app,
[02:48] so I’ll create a for loop over the landmarks featured in mine.
[02:52] Now Xcode will show me the model’s response for all of the landmarks.
[02:57] The on-device model we just used
[02:59] is a large language model with 3 billion parameters,
[03:03] each quantized to 2 bits.
[03:06] It is several orders of magnitude bigger than any other models
[03:10] that are part of the operating system.
[03:13] But even so, it’s important to keep in mind
[03:16] that the on-device model is a device-scale model.
[03:20] It is optimized for use cases like summarization, extraction,
[03:24] classification, and many more.
[03:27] It’s not designed for world knowledge or advanced reasoning,
[03:30] which are tasks you might typically use server-scale LLMs for.
[03:36] Device scale models require tasks to be broken down into smaller pieces.
[03:40] As you work with the model,
[03:42] you’ll develop an intuition for its strengths and weaknesses.
[03:47] For certain common use cases, such as content tagging,
[03:50] we also provide specialized adapters
[03:52] that maximize the model’s capability in specific domains.
[03:57] We will also continue to improve our models over time.
[04:01] Later in this video we’ll talk about how you can tell us how you use our models,
[04:05] which will help us to improve them in ways that matter to you.
[04:11] Now that we’ve taken a look at the model,
[04:13] the first stop on our journey is Guided Generation.
[04:16] Guided Generation is what makes it possible
[04:19] to build features like the ones you just saw,
[04:21] and it is the beating heart of the FoundationModels framework.
[04:25] Let’s take a look at a common problem
[04:27] and talk about how Guided Generation solves it.
[04:32] By default, language models produce unstructured, natural language as output.
[04:37] It’s easy for humans to read, but difficult to map onto views in your app.
[04:44] A common solution is to prompt the model to produce something that’s easy to parse,
[04:48] like JSON or CSV.
[04:51] However, that quickly turns into a game of whack-a-mole.
[04:56] You have to add increasingly specific instructions
[04:58] about what it it is and isn’t supposed to do…
[05:02] Often that doesn’t quite work…
[05:04] So you end up writing hacks to extract and patch the content.
[05:08] This isn’t reliable because the model is probabilistic
[05:12] and there is a non-zero chance of structural mistakes.
[05:16] Guided Generation offers a fundamental solution to this problem.
[05:21] When you import FoundationModels,
[05:23] you get access to two new macros, @Generable and @Guide.
[05:28] Generable let’s you describe a type that you want the model
[05:31] to generate an instance of.
[05:34] Additionally, Guides let you provide
[05:36] natural language descriptions of properties,
[05:39] and programmatically control the values
[05:42] that can be generated for those properties.
[05:45] Once you’ve defined a Generable type,
[05:48] you can make the model respond to prompts by generating an instance of your type.
[05:53] This is really powerful.
[05:56] Observe how our prompt no longer needs to specify the output format.
[06:00] The framework takes care of that for you.
[06:04] The most important part, of course, is that we now get back a rich Swift object
[06:10] that we can easily map onto an engaging view.
[06:14] Generable types can be constructed using primitives, like Strings,
[06:19] Integers, Doubles, Floats, and Decimals, and Booleans.
[06:26] Arrays are also generable.
[06:29] And Generable types can be composed as well.
[06:33] Generable even supports recursive types,
[06:36] which have powerful applications in domains like generative UIs.
[06:40] The most important thing to understand about Guided Generation
[06:45] is that it fundamentally guarantees structural correctness
[06:49] using a technique called constrained decoding.
[06:52] When using Guided Generation, your prompts can be simpler
[06:56] and focused on desired behavior instead of the format.
[07:00] Additionally, Guided Generation tends to improve model accuracy.
[07:05] And, it allows us to perform optimizations
[07:08] that speed up inference at the same time.
[07:12] This is all made possible by carefully coordinated integration
[07:15] of Apple operating systems,
[07:17] developer tools, and the training of our foundation models.
[07:21] There is still a lot more to cover about guided generation,
[07:24] like how to create dynamic schemas at runtime,
[07:27] so please check out our deep dive video for more details.
[07:31] So that wraps up Guided Generation —
[07:33] we’ve seen how Swift’s powerful type system augments natural language prompts
[07:37] to enable reliable structured output.
[07:40] Our next topic is streaming,
[07:43] and it all builds on top of the @Generable macro
[07:45] you’re already familiar with.
[07:48] If you’ve worked with large language models before,
[07:51] you may be aware that they generate text
[07:53] as short groups of characters called tokens.
[07:56] Typically when streaming output, tokens are delivered in what’s called a delta,
[08:01] but the FoundationModels framework actually takes a different approach,
[08:05] and I want to show you why.
[08:08] As deltas are produced, the responsibility for accumulating them
[08:12] usually falls on the developer.
[08:15] You append each delta as they come in.
[08:17] And the response grows as you do.
[08:20] But it gets tricky when the result has structure.
[08:23] If you want to show the greeting string after each delta,
[08:26] you have to parse it out of the accumulation,
[08:28] and that’s not trivial, especially for complicated structures.
[08:33] Delta streaming just isn’t the right formula
[08:36] when working with structured output.
[08:38] And as you’ve learned,
[08:40] structured output is at the very core of the FoundationModels framework,
[08:44] which is why we’ve developed a different approach.
[08:47] Instead of raw deltas, we stream snapshots.
[08:52] As the model produces deltas, the framework transforms them into snapshots.
[08:58] Snapshots represent partially generated responses.
[09:02] Their properties are all optional.
[09:05] And they get filled in as the model produces more of the response.
[09:09] Snapshots are a robust and convenient representation
[09:13] for streaming structured output.
[09:16] You’re already familiar with the @Generable macro, and as it turns out,
[09:20] it’s also where the definitions for partially generated types come from.
[09:25] If you expand the macro,
[09:27] you’ll discover it produces a type named `PartiallyGenerated`.
[09:30] It is effectively a mirror of the outer structure,
[09:33] except every property is optional.
[09:37] The partially generated type comes into play
[09:40] when you call the `streamResponse` method on your session.
[09:45] Stream response returns an async sequence.
[09:48] And the elements of that sequence are instances of a partially generated type.
[09:53] Each element in the sequence will contain an updated snapshot.
[10:02] These snapshots work great with declarative frameworks like SwiftUI.
[10:06] First, create state holding a partially generated type.
[10:11] Then, just iterate over a response stream, store its elements,
[10:16] and watch as your UI comes to life.
[10:25] To wrap up, let’s review some best practices for streaming.
[10:30] First, get creative with SwiftUI animations
[10:33] and transitions to hide latency.
[10:35] You have an opportunity turn a moment of waiting into one of delight.
[10:40] Second, you’ll need to think carefully about view identity in SwiftUI,
[10:45] especially when generating arrays.
[10:48] Finally, bear in mind that properties are generated
[10:51] in the order they are declared on your Swift struct.
[10:54] This matters both for animations and for the quality of the model’s output.
[11:00] For example, you may find that the model produces the best summaries
[11:04] when they’re the last property in the struct.
[11:08] There is a lot to unpack here,
[11:11] so make sure to check out our video on integrating Foundation Models
[11:14] into your app for more details.
[11:17] So that wraps up streaming with Foundation Models.
[11:20] Next up, Yifei is going to teach you all about tool calling!
[11:24] Thanks Erik!
[11:25] Tool calling is another one of our key features.
[11:29] It lets the model execute code you define in your app.
[11:33] This feature is especially important for getting the most out of our model,
[11:38] since tool calling gives the model many additional capabilities.
[11:42] It allows the model to identify
[11:44] that a task may require additional information or actions
[11:48] and autonomously make decisions about what tool to use and when,
[11:52] when it’s difficult to decide programmatically.
[11:56] The information you provide to the model can be world knowledge,
[12:00] recent events, or personal data.
[12:02] For example, in our travel app,
[12:04] it provides information about various locations from MapKit.
[12:09] This also gives the model the ability to cite sources of truth,
[12:13] which can suppress hallucinations and allow fact-checking the model output.
[12:19] Finally, it allows the model to take actions,
[12:22] whether it’s in your app, on the system,
[12:24] or in the real world.
[12:27] Integrating with various sources of information in your app
[12:30] is a winning strategy for building compelling experiences.
[12:35] Now that you know why tool calling is very useful,
[12:38] let’s take a look at how it works.
[12:41] On the left we have a transcript which records everything
[12:44] that has happened so far.
[12:46] If you’ve provided tools to the session,
[12:49] the session will present these tools to the model along with the instructions.
[12:54] Next comes the prompt, where we tell the model which destination we want to visit.
[13:01] Now, if the model deems that calling a tool can enhance the response,
[13:05] it will produce one or more tool calls.
[13:08] In this example, the model produces two tool calls —
[13:12] querying restaurants and hotels.
[13:15] At this phase, the FoundationModels framework
[13:18] will automatically call the code you wrote for these tools.
[13:22] The framework then automatically inserts the tool outputs back into the transcript.
[13:27] Finally, the model will incorporate the tool output
[13:31] along with everything else in the transcript
[13:33] to furnish the final response.
[13:37] Now that we have a high level understanding of tool calling,
[13:40] let’s define a tool.
[13:43] Here we’re defining a simple weather tool, which conforms to the Tool protocol.
[13:48] The weather tool has kind of emerged
[13:50] as the de-facto ‘hello world’ of tool calling,
[13:53] and it’s a great way to get started.
[13:57] The protocol first requires you to specify a name
[14:00] and a natural language description of the tool.
[14:04] The framework will automatically provide them for the model
[14:07] to help it understand when to call your tool.
[14:11] When the model calls your tool, it will run the call method you define.
[14:17] The argument to the call method can be any Generable type.
[14:22] The reason your arguments need to be generable is because tool calling is built
[14:27] on guided generation to ensure that the model
[14:30] will never produce invalid tool names or arguments.
[14:34] After defining your arguments type,
[14:36] you can now write anything you want in the body of your method.
[14:40] Here we’re using CoreLocation and WeatherKit
[14:43] to find the temperature of a given city.
[14:46] The output is represented using the ToolOutput type,
[14:49] which can be created from GeneratedContent to represent structured data.
[14:55] Or from a string if your tool’s output is natural language.
[14:58] Now that we have defined a tool,
[15:00] we have to ensure that the model has access to it.
[15:04] To do so, pass your tool into your session’s initializer.
[15:08] Tools must be attached at session initialization,
[15:12] and will be available to the model for the session’s lifetime.
[15:17] After creating a session with tools,
[15:20] all you need to do is prompt the model as you would normally.
[15:24] Tool calls will happen transparently and autonomously,
[15:28] and the model will incorporate the tools’ outputs into its final response.
[15:33] The examples I’ve shown here demonstrate
[15:35] how to define type-safe tools at compile time,
[15:38] which is great for the vast majority of use cases.
[15:42] But tools can also be dynamic in every way!
[15:45] For example, you can define the arguments and behaviors of a tool at runtime
[15:50] by using dynamic generation schemas.
[15:53] If you are curious about that,
[15:55] feel free to check out our deep dive video to learn more.
[15:59] That wraps up tool calling.
[16:01] We learned why tool calling is useful
[16:03] and how to implement tools to extend the model’s capabilities.
[16:07] Next, let’s talk about stateful sessions.
[16:10] You’ve seen the word session pop up in this video many times already.
[16:14] The Foundation Models framework is built around the notion of a stateful session.
[16:20] By default, when you create a session,
[16:22] you will be prompting the on-device general-purpose model.
[16:26] And you can provide custom instructions.
[16:29] Instructions are an opportunity for you to tell the model its role
[16:34] and provide guidance on how the model should respond.
[16:38] For example, you can specify things like style and verbosity.
[16:43] Note that providing custom instructions is optional,
[16:46] and reasonable default instructions will be used if you don’t specify any.
[16:52] If you do choose to provide custom instructions,
[16:55] it is important to understand the difference between instructions and prompts.
[17:00] Instructions should come from you, the developer,
[17:03] while prompts can come from the user.
[17:06] This is because the model is trained to obey instructions over prompts.
[17:11] This helps protect against prompt injection attacks,
[17:14] but is by no means bullet proof.
[17:17] As a general rule, instructions are mostly static,
[17:20] and it’s best not to interpolate untrusted user input into the instructions.
[17:27] So this is a basic primer on how to best form your instructions and prompts.
[17:32] To discover even more best practices,
[17:34] check out our video on prompt design and safety.
[17:38] Now that you have initialized a session, let’s talk about multi-turn interactions!
[17:44] When using the respond or streamResponse methods
[17:47] we talked about earlier.
[17:49] Each interaction with the model is retained as context in a transcript,
[17:55] so the model will be able to refer to and understand past multi-turn interactions
[18:01] within a single session.
[18:03] For example, here the model is able to understand when we say “do another one”,
[18:08] that we’re referring back to writing a haiku.
[18:12] And the `transcript` property on the session object
[18:15] will allow you to inspect previous interactions
[18:19] or draw UI views to represent them.
[18:22] One more important thing to know is that while the model is producing output,
[18:27] its `isResponding` property will become `true`.
[18:30] You may need to observe this property and make sure not to submit another prompt
[18:36] until the model finishes responding.
[18:38] Beyond the default model,
[18:40] we are also providing additional built-in specialized use cases
[18:44] that are backed by adapters.
[18:46] If you find a built-in use case that fits your need,
[18:49] you can pass it to SystemLanguageModel’s initializer.
[18:54] To understand what built-in use cases are available
[18:57] and how to best utilize them,
[18:59] check out our documentation on the developer website.
[19:03] One specialized adapter I want to talk more about today
[19:06] is the content tagging adapter.
[19:09] The content tagging adapter provides first class support for tag generation,
[19:14] entity extraction, and topic detection.
[19:17] By default, the adapter is trained to output topic tags,
[19:21] and it integrates with guided generation out of the box.
[19:25] So you can simply define a struct with our Generable macro,
[19:29] and pass the user input to extract topics from it.
[19:34] But there’s more!
[19:35] By providing it with custom instructions and a custom Generable output type,
[19:40] you can even use it to detect things like actions and emotions.
[19:44] Before you create a session, you should also check for availability,
[19:49] since the model can only run on Apple Intelligence-enabled devices
[19:53] in supported regions.
[19:55] To check if the model is currently available,
[19:58] you can access the availability property on the SystemLanguageModel.
[20:04] Availability is a two case enum that’s either available or unavailable.
[20:09] If it’s unavailable, you also receive a reason
[20:12] so you can adjust your UI accordingly.
[20:17] Lastly, you could encounter errors when you are calling into the model.
[20:22] These errors might include guardrail violation, unsupported language,
[20:26] or context window exceeded.
[20:28] To provide the best user experience, you should handle them appropriately,
[20:33] and the deep-dive video will teach you more about them.
[20:37] That’s it for multi-turn stateful sessions!
[20:40] We learned how to create a session and use it,
[20:43] as well as how our model keeps track of your context.
[20:47] Now that you’ve seen all the cool features of the framework,
[20:50] let’s talk about developer tooling and experience.
[20:54] To start, you can go to any Swift file in your project
[20:57] and use the new playground macro to prompt the model.
[21:02] Playgrounds are powerful because they let you quickly iterate on your prompts
[21:06] without having to rebuild and rerun your entire app.
[21:10] In a playground, your code can access all the types in your project,
[21:14] such as the generable types that are already powering your UI.
[21:20] Next, we know that when it comes to building app experiences
[21:24] powered by large language models,
[21:26] it is important to understand all the latency under the hood,
[21:30] because large language models take longer to run
[21:33] compared to traditional ML models.
[21:36] Understanding where latency goes can help you tweak the verbosity of your prompts,
[21:41] or determine when to call useful APIs such as prewarming.
[21:45] And our new Instruments app profiling template
[21:48] is built exactly for that.
[21:51] You can profile the latency of a model request,
[21:54] observe areas of optimizations, and quantify improvements.
[22:00] Now, as you develop your app, you may have feedback
[22:03] that can help us improve our models and our APIs.
[22:08] We encourage you to provide your feedback through Feedback Assistant.
[22:13] We even provide an encodable feedback attachment data structure
[22:17] that you can attach as a file to your feedback.
[22:21] Finally, if you are an ML practitioner with a highly specialized use case
[22:26] and a custom dataset,
[22:28] you can also train your custom adapters using our adapter training toolkit.
[22:33] But bear in mind, this comes with significant responsibilities
[22:37] because you need to retrain it as Apple improves the model over time.
[22:42] To learn more, you can visit the developer website.
[22:46] Now that you’ve learned many of the cool features provided
[22:49] by the new Foundation Models framework,
[22:51] we can’t wait to see all the amazing things you build with it!
[22:55] To discover even more about how you can integrate generative AI into your app,
[22:59] how technologies like guided generation work under the hood,
[23:03] and how you can create the best prompts,
[23:06] we have a whole series of wonderful videos and articles for you.
[23:11] Thank you so much for joining us today!
[23:13] Happy generating!

## Code

### 2:28 - Playground - Trip to Japan

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=148)

```swift
import FoundationModels
import Playgrounds

#Playground {
    let session = LanguageModelSession()
    let response = try await session.respond(to: "What's a good name for a trip to Japan? Respond only with a title")
}
```

### 2:43 - Playground - Loop over landmarks

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=163)

```swift
import FoundationModels
import Playgrounds

#Playground {
    let session = LanguageModelSession()
    for landmark in ModelData.shared.landmarks {
        let response = try await session.respond(to: "What's a good name for a trip to \(landmark.name)? Respond only with a title")
    }
}
```

### 5:32 - Creating a Generable struct

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=332)

```swift
// Creating a Generable struct

@Generable
struct SearchSuggestions {
    @Guide(description: "A list of suggested search terms", .count(4))
    var searchTerms: [String]
}
```

### 5:51 - Responding with a Generable type

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=351)

```swift
// Responding with a Generable type

let prompt = """
    Generate a list of suggested search terms for an app about visiting famous landmarks.
    """

let response = try await session.respond(
    to: prompt,
    generating: SearchSuggestions.self
)

print(response.content)
```

### 6:18 - Composing Generable types

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=378)

```swift
// Composing Generable types

@Generable struct Itinerary {
    var destination: String
    var days: Int
    var budget: Float
    var rating: Double
    var requiresVisa: Bool
    var activities: [String]
    var emergencyContact: Person
    var relatedItineraries: [Itinerary]
}
```

### 9:20 - PartiallyGenerated types

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=560)

```swift
// PartiallyGenerated types

@Generable struct Itinerary {
    var name: String
    var days: [Day]
}
```

### 9:40 - Streaming partial generations

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=580)

```swift
// Streaming partial generations

let stream = session.streamResponse(
    to: "Craft a 3-day itinerary to Mt. Fuji.",
    generating: Itinerary.self
)

for try await partial in stream {
    print(partial)
}
```

### 10:05 - Streaming itinerary view

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=605)

```swift
struct ItineraryView: View {
    let session: LanguageModelSession
    let dayCount: Int
    let landmarkName: String
  
    @State
    private var itinerary: Itinerary.PartiallyGenerated?
  
    var body: some View {
        //...
        Button("Start") {
            Task {
                do {
                    let prompt = """
                        Generate a \(dayCount) itinerary \
                        to \(landmarkName).
                        """
                  
                    let stream = session.streamResponse(
                        to: prompt,
                        generating: Itinerary.self
                    )
                  
                    for try await partial in stream {
                        self.itinerary = partial
                    }
                } catch {
                    print(error)  
                }
            }
        }
    }
}
```

### 11:00 - Property order matters

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=660)

```swift
@Generable struct Itinerary {
  
  @Guide(description: "Plans for each day")
  var days: [DayPlan]
  
  @Guide(description: "A brief summary of plans")
  var summary: String
}
```

### 13:42 - Defining a tool

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=822)

```swift
// Defining a tool
import WeatherKit
import CoreLocation
import FoundationModels

struct GetWeatherTool: Tool {
    let name = "getWeather"
    let description = "Retrieve the latest weather information for a city"

    @Generable
    struct Arguments {
        @Guide(description: "The city to fetch the weather for")
        var city: String
    }

    func call(arguments: Arguments) async throws -> ToolOutput {
        let places = try await CLGeocoder().geocodeAddressString(arguments.city)
        let weather = try await WeatherService.shared.weather(for: places.first!.location!)
        let temperature = weather.currentWeather.temperature.value

        let content = GeneratedContent(properties: ["temperature": temperature])
        let output = ToolOutput(content)

        // Or if your tool’s output is natural language:
        // let output = ToolOutput("\(arguments.city)'s temperature is \(temperature) degrees.")

        return output
    }
}
```

### 15:03 - Attaching tools to a session

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=903)

```swift
// Attaching tools to a session

let session = LanguageModelSession(
    tools: [GetWeatherTool()],
    instructions: "Help the user with weather forecasts."
)

let response = try await session.respond(
    to: "What is the temperature in Cupertino?"
)

print(response.content)
// It’s 71˚F in Cupertino!
```

### 16:30 - Supplying custom instructions

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=990)

```swift
// Supplying custom instructions

let session = LanguageModelSession(
    instructions: """
        You are a helpful assistant who always \
        responds in rhyme.
        """
)
```

### 17:46 - Multi-turn interactions

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=1066)

```swift
// Multi-turn interactions

let session = LanguageModelSession()

let firstHaiku = try await session.respond(to: "Write a haiku about fishing")
print(firstHaiku.content)
// Silent waters gleam,
// Casting lines in morning mist—
// Hope in every cast.

let secondHaiku = try await session.respond(to: "Do another one about golf")
print(secondHaiku.content)
// Silent morning dew,
// Caddies guide with gentle words—
// Paths of patience tread.

print(session.transcript) // (Prompt) Write a haiku about fishing
// (Response) Silent waters gleam...
// (Prompt) Do another one about golf
// (Response) Silent morning dew...
```

### 18:22 - Gate on isResponding

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=1102)

```swift
import SwiftUI
import FoundationModels

struct HaikuView: View {

    @State
    private var session = LanguageModelSession()

    @State
    private var haiku: String?

    var body: some View {
        if let haiku {
            Text(haiku)
        }
        Button("Go!") {
            Task {
                haiku = try await session.respond(
                    to: "Write a haiku about something you haven't yet"
                ).content
            }
        }
        // Gate on `isResponding`
        .disabled(session.isResponding)
    }
}
```

### 18:39 - Using a built-in use case

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=1119)

```swift
// Using a built-in use case

let session = LanguageModelSession(
    model: SystemLanguageModel(useCase: .contentTagging)
)
```

### 19:19 - Content tagging use case - 1

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=1159)

```swift
// Content tagging use case

@Generable
struct Result {
    let topics: [String]
}

let session = LanguageModelSession(model: SystemLanguageModel(useCase: .contentTagging))
let response = try await session.respond(to: ..., generating: Result.self)
```

### 19:35 - Content tagging use case - 2

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=1175)

```swift
// Content tagging use case

@Generable
struct Top3ActionEmotionResult {
    @Guide(.maximumCount(3))
    let actions: [String]
    @Guide(.maximumCount(3))
    let emotions: [String]
}

let session = LanguageModelSession(
    model: SystemLanguageModel(useCase: .contentTagging),
    instructions: "Tag the 3 most important actions and emotions in the given input text."
)
let response = try await session.respond(to: ..., generating: Top3ActionEmotionResult.self)
```

### 19:56 - Availability checking

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=1196)

```swift
// Availability checking

struct AvailabilityExample: View {
    private let model = SystemLanguageModel.default

    var body: some View {
        switch model.availability {
        case .available:
            Text("Model is available").foregroundStyle(.green)
        case .unavailable(let reason):
            Text("Model is unavailable").foregroundStyle(.red)
            Text("Reason: \(reason)")
        }
    }
}
```

### 22:13 - Encodable feedback attachment data structure

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/286/?time=1333)

```swift
let feedback = LanguageModelFeedbackAttachment(
  input: [
    // ...
  ],
  output: [
    // ...
  ],
  sentiment: .negative,
  issues: [
    LanguageModelFeedbackAttachment.Issue(
      category: .incorrect,
      explanation: "..."
    )
  ],
  desiredOutputExamples: [
    [
      // ...
    ]
  ]
)
let data = try JSONEncoder().encode(feedback)
```
