---
source_url: "https://developer.apple.com/videos/play/wwdc2026/246/"
video_id: "wwdc2026-246"
title: "LLM search using Core Spotlight"
year: 2026
fetched_at: "2026-06-17T15:19:52+00:00"
---

# LLM search using Core Spotlight

## Title

LLM search using Core Spotlight

## Description

Level up basic search into a retrieval-augmented system using SpotlightSearchTool and LanguageModelSession. Explore Core Spotlight integration, delegate-based hydration patterns, and how metadata quality impacts your search results. Learn how to use custom PipelineStages for tasks like sentiment analysis. Discover best practices for indexing and building flexible, context-rich search experiences in your app.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/246/4/b390ab9d-d231-4cf5-9d1b-e4270ef5012b/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 101 | [Open](https://developer.apple.com/videos/play/wwdc2026/246/?time=0) |
| 1:41 | Grounding answers with Spotlight tool-calling | 101 | 240 | [Open](https://developer.apple.com/videos/play/wwdc2026/246/?time=101) |
| 4:00 | Configure and add SpotlightSearchTool | 240 | 404 | [Open](https://developer.apple.com/videos/play/wwdc2026/246/?time=240) |
| 6:44 | Displaying results and partial replies | 404 | 406 | [Open](https://developer.apple.com/videos/play/wwdc2026/246/?time=404) |
| 6:46 | Provide full items with an index delegate | 406 | 492 | [Open](https://developer.apple.com/videos/play/wwdc2026/246/?time=406) |
| 8:12 | Customizing with guidance profiles | 492 | 662 | [Open](https://developer.apple.com/videos/play/wwdc2026/246/?time=492) |
| 11:02 | Reference resolution with a contact resolver | 662 | 684 | [Open](https://developer.apple.com/videos/play/wwdc2026/246/?time=662) |
| 11:24 | Custom pipeline stages | 684 | 767 | [Open](https://developer.apple.com/videos/play/wwdc2026/246/?time=684) |
| 12:47 | Evaluating response quality | 767 | 953 | [Open](https://developer.apple.com/videos/play/wwdc2026/246/?time=767) |
| 15:53 | Next steps | 953 | 985 | [Open](https://developer.apple.com/videos/play/wwdc2026/246/?time=953) |

## Resources

- [Spotlight search tool](https://developer.apple.com/documentation/CoreSpotlight/Spotlight-search-tool)
- [Making your indexed content available to Foundation Models](https://developer.apple.com/documentation/CoreSpotlight/making-your-indexed-content-available-to-foundation-models)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/246/4/b390ab9d-d231-4cf5-9d1b-e4270ef5012b/downloads/wwdc2026-246_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/246/4/b390ab9d-d231-4cf5-9d1b-e4270ef5012b/downloads/wwdc2026-246_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

### 0:00 - Introduction

Build conversational search by making app content available to a language model. Sets up the running example: a hiking trails app that browses state parks and trails and stores personal notes on completed hikes.

### 1:41 - Grounding answers with Spotlight tool-calling

A LanguageModelSession answers broad questions from world knowledge, but to answer only about the app's hikes you ground it in the Core Spotlight index via the Foundation Models Tool protocol. Introduces SpotlightSearchTool (iOS, iPadOS, macOS, visionOS) and the prerequisite of donating searchable content.

### 4:00 - Configure and add SpotlightSearchTool

Import CoreSpotlight and FoundationModels, create the tool (optionally with a custom configuration like a FileSource), choose a model (SystemLanguageModel or a Model Provider), and add the tool to a session. Walks the tool-call trajectory from query to grounded response.

### 6:44 - Displaying results and partial replies

The session response suits an assistant-style UI, while the tool's searchable items suit a list UI. Search replies arrive as an async sequence of batched results; use the query token to know when to refresh, since the model may call the tool multiple times per response.

### 6:46 - Provide full items with an index delegate

Some donated metadata is stored compactly and isn't readable by the model. Implement searchableItemsForIdentifiers on the CSSearchableIndexDelegate to recover the full CSSearchableItem on demand and attach extra attributes for the model to reason over.

### 8:12 - Customizing with guidance profiles

SpotlightSearchTool exposes its full search capabilities for guided generation; a GuidanceProfile scopes that guidance to only what the app needs (such as specific attributes or a dynamic guide level), which matters for the smaller context of on-device models.

### 11:02 - Reference resolution with a contact resolver

When a query references a person ("Who did I go hiking with?"), supply a ContactResolver that returns contact information matching the user's identity, so the tool can disambiguate and filter to the right results.

### 11:24 - Custom pipeline stages

For complex requests the model can run a pipeline of search plus computation stages instead of a simple query. Register your own @Generable stages (such as a happiness-score stage over notes); the model generates stages on demand and may return computed data back to the app for display.

### 12:47 - Evaluating response quality

Use the Evaluations framework to measure tool-calling and response quality. Define a dataset via ModelSampleProtocol with expected item identifiers and trajectory, expand seed samples with the Sample Generation APIs, and assert metrics like result coverage in a test.

### 15:53 - Next steps

Download the hiking trails sample, add your own custom functionality and evaluation suite, and lean into the deep-dive sessions. The takeaway: stop writing search queries, provide the content and let intelligence do the rest.

## Transcript

[00:07] Hi, I'm Jennifer,
[00:08] from the Spotlight engineering team.
[00:10] This year, we're taking search to a whole new level,
[00:13] with Foundation Models and Core Spotlight.
[00:15] You can build rich, conversational experiences in your app,
[00:19] simply by making your app content available
[00:21] to a large language model for reasoning and response generation.
[00:25] Now I'm from California, and there are so many beautiful hikes in the area.
[00:30] I've been slowly making my way through some of the nicest trails,
[00:33] so I thought I'd build an app to help me along.
[00:36] In my hiking trails app, I can already browse through state parks and trails.
[00:40] And once I've completed a trail,
[00:42] I like to write my own notes on what I enjoyed most about the hike.
[00:46] But it would be really great to be able to ask a language model
[00:49] all about the hikes I've already gone on,
[00:51] or even about new hikes I should try.
[00:54] Well, the Foundation Models framework makes it easy to get started.
[00:57] By introducing a language model session into the app,
[01:00] I can ask broad questions,
[01:02] and the model will answer just by drawing on its own knowledge of the world.
[01:06] Now, I really only want answers about hikes that my app knows about.
[01:10] And this is where Spotlight can help.
[01:12] The hiking trails app has indexed all these great hikes
[01:15] into a Core Spotlight search index.
[01:17] So to help the model answer questions about those particular hikes,
[01:21] we can use the app's Core Spotlight search index,
[01:23] through tool-calling from the Foundation Models framework.
[01:27] The Tool protocol from Foundation Models is a powerful concept
[01:30] that can be used to extend a model's capabilities,
[01:33] both by taking actions for a request,
[01:35] or by looking up context that a model needs to generate a response.
[01:40] A tool works by declaring its arguments and output,
[01:43] along with some instructions on what the tool does.
[01:46] And then, when the model decides it needs to use a tool,
[01:49] it will simply generate the arguments to call up that tool,
[01:52] and use that output for response generation.
[01:56] If you haven't already, there are some great sessions,
[01:58] such as the "Deep dive into the Foundation Models framework",
[02:01] to learn more about how tool-calling works.
[02:04] So what if we had a tool that lets a model generate a search
[02:07] on an app's Core Spotlight index?
[02:09] Well, today, we're introducing SpotlightSearchTool.
[02:12] It's a tool that adopts the tool protocol,
[02:14] to let a language model directly search your app's content in Core Spotlight
[02:18] for contextual response generation.
[02:21] SpotlightSearchTool is available on iOS, iPadOS, macOS, and visionOS.
[02:27] Before we get started,
[02:28] you'll want to make sure your app donates searchable content with Core Spotlight.
[02:32] Take a look at our past session
[02:33] on "Supporting semantic search with Core Spotlight",
[02:36] where we talk through how to donate searchable content to Spotlight,
[02:40] how to manage donations with a delegate and reindex extension,
[02:43] and how to perform structured search over item attributes,
[02:46] and search against the semantic index.
[02:49] Once your app has donated searchable items to Core Spotlight,
[02:52] or indexed entities for Apple Intelligence,
[02:55] we're ready to begin.
[02:57] We have a lot to cover in this video!
[02:59] We'll show you how to provide the new SpotlightSearchTool
[03:03] to your language model session.
[03:05] Then we'll explore how to customize SpotlightSearchTool with guidance,
[03:09] knowledge providers, and specialized capabilities .
[03:12] And finally, we'll look at ways to evaluate model responses,
[03:16] with the evaluations framework.
[03:17] Alright let's get started.
[03:20] First, let's see how SpotlightSearchTool
[03:22] can be used for contextual response generation.
[03:25] In our hiking trails app, we've donated searchable items,
[03:28] to the Spotlight index that represent hiking trails.
[03:32] Each trail has metadata like the trail's name and location.
[03:36] And on some of the hikes, there's also some personal details
[03:38] such as the date when a hike was completed,
[03:41] and some notes I wrote about how those hikes went.
[03:44] If I wanted to ask: What hikes have I gone on?,
[03:47] the model will need to search for items by attributes, like completion date
[03:50] and location, to be able to formulate its response.
[03:54] So let's build this functionality into our app.
[03:56] There's three things we'll look at when adopting SpotlightSearchTool.
[04:00] We'll need to configure the tool,
[04:01] for the kind of search we want the model to perform.
[04:04] Then we'll want to add additional context to the model,
[04:07] while the search is active, to get the best response.
[04:10] And finally,
[04:11] we'll explore different ways to display results in our app's user interface.
[04:16] Configuring the tool is not too different from performing a Spotlight query directly.
[04:20] We'll start by importing both CoreSpotlight and FoundationModels.
[04:24] Then, in one line of code, the tool is ready to search your app's Core Spotlight index.
[04:29] You can also provide SpotlightSearchTool with a custom configuration.
[04:33] Here we're specifying a FileSource
[04:34] to perform a search against file paths in your app's sandbox.
[04:38] Next you'll want to choose the right model for your app,
[04:41] whether it's the SystemLanguageModel or a model of your choosing,
[04:45] which you can do using the new Model Provider APIs.
[04:48] Once you've chosen the model,
[04:50] add the new SpotlightSearchTool instance to your LanguageModelSession
[04:53] to start getting a response.
[04:56] It feels like magic,
[04:57] but the response follows a path of tool calling and generation.
[05:01] For a question like: What hikes have I gone on?,
[05:04] the trajectory might start with the model deciding it needs to use SpotlightSearchTool
[05:09] the model will invoke the tool with a generated query
[05:12] Spotlight will execute that query
[05:14] and return a description of the result set back,
[05:17] and the model will reason over that output
[05:19] and generate its final response.
[05:23] Now when I ask: What hikes have I gone on?,
[05:26] the model can generate an answer grounded in the app's content.
[05:31] You might notice from some responses,
[05:33] that the model was not able to see all of the metadata,
[05:35] that was donated for the items.
[05:38] That's because some metadata in the Spotlight index,
[05:40] like text content and HTML,
[05:42] is stored in a highly-compact representation that can be searched,
[05:46] but not recovered in a way that a language model can read it.
[05:49] For these cases, you'll want to consider providing additional metadata for an item,
[05:54] while SpotlightSearchTool is performing a search.
[05:57] If your app donates searchable content to Core Spotlight,
[06:00] you'll already be familiar with the index delegate protocol.
[06:03] Your app would set an index delegate on your CSSearchableIndex
[06:07] to handle reindex requests,
[06:09] such as when Spotlight needs to perform migration or recovery.
[06:12] For SpotlightSearchTool,
[06:14] we've added a method to the delegate to recover the full CSSearchableItem
[06:17] by its unique identifier.
[06:19] This allows the model
[06:20] to efficiently manage responses over potentially millions of results.
[06:24] On your index delegate,
[06:25] simply adopt the new searchableItems (forIdentifiers:)
[06:28] to return the complete CSSearchableItem.
[06:31] If your app has metadata that doesn't make sense to donate for search,
[06:35] but might be useful for the model to reason about,
[06:37] this is the right time to set any additional attributes on an item
[06:40] for the model to see.
[06:42] Now that we've configured the tool to perform searches,
[06:45] we'll want to think about how to display results
[06:47] and responses in our user interface.
[06:49] The session response is a concise description over the result set.
[06:53] And in an assistant-style interface,
[06:55] this response is typically what an app would want to display.
[06:59] But search results are also available directly on SpotlightSearchTool itself.
[07:03] For a list-style display, this is the best way to access searchable items,
[07:07] especially when the result set is large.
[07:10] Search replies pass back results in batches during the search,
[07:13] so query tokens can be used to manage the conversation stream,
[07:17] ensuring that user interface stays up-to-date with the model.
[07:20] To access results from the SpotlightSearchTool,
[07:23] your app can wait for search replies
[07:25] and check for CSSearchableItem in the content of the reply.
[07:28] Search replies come as an async sequence of events,
[07:31] where each reply may include a batch of results, until the tool call completes.
[07:36] Keep in mind that for any given response,
[07:38] the model may call SpotlightSearchTool more than once,
[07:40] before generating its final response.
[07:42] For that reason, use the queryToken on each reply,
[07:45] to determine when the user interface should refresh.
[07:49] SpotlightSearchTool provides a host of search capabilities,
[07:52] from semantic search over text, to structured search over metadata,
[07:55] like dates, persons, locations and more.
[07:58] But depending on the language model you choose,
[08:00] you may want to customize SpotlightSearchTool
[08:03] both for the model, and your app content.
[08:05] There's a few ways to customize SpotlightSearchTool.
[08:08] Guidance profiles can be used to scope the tool's search capabilities.
[08:13] Providing the tool with world knowledge can help with reference resolution.
[08:16] And implementing custom pipeline stages,
[08:19] can improve model reasoning over your app's content.
[08:22] SpotlightSearchTool provides its entire set of search capabilities
[08:25] to a model for guided generation.
[08:28] But guidance profiles can help scope that guidance to only what an app needs.
[08:32] The hiking trails app doesn't donate person relationships,
[08:35] so guiding the model on how to search for authors and recipients,
[08:38] could be skipped for limited-context models.
[08:41] To selectively enable guidance on search capabilities like people and dates,
[08:46] use a GuidanceProfile.
[08:47] You can even specify the exact list of metadata attributes,
[08:50] that the model should consider during a search.
[08:53] Then set a dynamic guide level using the profile,
[08:56] when creating SpotlightSearchTool.
[08:58] On-device models have a more restricted model context size,
[09:01] so it's best to use focused guidance for simpler search capabilities.
[09:06] Reference resolution is another way for your app
[09:08] to provide context that's not directly available in the search index.
[09:12] As an example, if the hiking trails app did donate person relationships,
[09:16] the person using the app might want to ask about other participants on the trail.
[09:20] In that case, the model needs to know who that person refers to in a prompt.
[09:24] If the app already knows who that person is,
[09:26] use a contact resolver to help the tool filter to the right set of results.
[09:31] A contactResolver should return
[09:32] any contact information related to the user's identity,
[09:36] that can be matched against metadata in the search index.
[09:39] And at last, your app can take advantage of custom pipeline stages,
[09:43] that take document reasoning even further.
[09:46] For really complex requests,
[09:48] the language model might forgo a simple search query,
[09:50] in favor of a pipeline search.
[09:52] A pipeline search brings together queries to the index,
[09:55] plus computation over a result set, for maximal efficiency.
[10:00] I could ask:
[10:01] how many trails have I hiked this year, and for each month,
[10:04] how many miles have I gone on average?
[10:07] Now, the model could perform a simple search
[10:09] and keep a tally in memory to answer the question.
[10:11] Or, if the result set is likely to be large,
[10:14] SpotlightSearchTool allows the model to request
[10:17] that Spotlight run a pipeline of search and computation stages.
[10:21] With a pipeline search,
[10:22] the model can break down this complex query into a set of steps.
[10:26] The model might generate a search for completed hikes,
[10:30] along with a counting stage that builds a table by month,
[10:33] then a stage that computes an average over all counts.
[10:36] Pipeline stages allow the tool to perform efficient computation, or transformation,
[10:41] over a search result set on behalf of the model.
[10:44] And your app can participate by registering its own custom stages.
[10:48] Pipeline stages are Generable,
[10:49] so the model will generate a stage on-demand based on the user's prompt.
[10:54] And whenever a stage is generated,
[10:56] the model may choose to return data back to the app when it makes sense.
[10:59] The Foundation Models deep dive has a great segment on Guided Generation
[11:03] and Generable types that I highly recommend.
[11:06] Let's take a look at the hiking trails app again.
[11:08] Some trails includes personal notes on how each hike went,
[11:11] so I might want to ask:
[11:13] I remember being really happy on some of my hikes. Which ones were they?
[11:17] On its own, the model could make its best guess at my happiness level,
[11:20] just by reading my notes.
[11:23] Or, the app could register a custom stage,
[11:25] that computes a happiness score over each item,
[11:28] allowing the model to generate a response,
[11:29] solely on the computed top-scoring results.
[11:33] To build a custom stage that computes a happiness score,
[11:36] we'll want to operate on CSSearchableItem as the input,
[11:39] and return a scored version as the output.
[11:41] The score could be computed by running a sentiment analysis model
[11:44] over the notes attribute on the item,
[11:46] or by some other custom logic,
[11:48] perhaps taking into account hikes rated with 5 stars.
[11:51] And since this is a Generable type,
[11:53] we can add properties with Guides
[11:55] to inform the model on which results to prefer.
[11:58] Then we simply register the stage by adding it to the tool's configuration.
[12:03] There's one more thing:
[12:04] remember how SpotlightSearchTool returns replies with search results for display?
[12:09] Well, the model may decide to send back
[12:11] a search reply with the output data of a pipeline stage,
[12:14] as another kind of partial result.
[12:17] From aggregate counts and tables,
[12:19] to free-form text or computed numeric values,
[12:22] your app can display some or all of these data types.
[12:25] And each reply comes with a handy LLM-generated label
[12:28] describing the content,
[12:30] giving your app the most flexibility for its user interface.
[12:34] With so many options for customization,
[12:36] from the model we choose
[12:37] and the searchable content our app donates,
[12:39] to guidance levels and custom reasoning,
[12:42] how can we verify, in a broad way,
[12:44] how well the model is responding in our app?
[12:47] Well, the Evaluations framework can help us in a few important ways.
[12:51] Not only can we quickly build evaluations
[12:53] to see how well the model is calling the tool,
[12:56] and how meaningful the response;
[12:58] we can also rapidly iterate on our app's searchable content
[13:01] paired with different guidance profiles on SpotlightSearchTool itself.
[13:05] The Evaluations framework has some great APIs
[13:07] for building an end-to-end evaluation suite,
[13:10] from large-scale dataset generation,
[13:13] to evaluation runs using custom metrics, and reporting.
[13:17] There are some great sessions that go in-depth on sample data generation APIs,
[13:21] and the video on creating robust evaluations for an agentic app
[13:25] is a great resource to get started
[13:27] on evaluating model responses with tool-calling.
[13:31] For our purposes, we're going to focus on result coverage
[13:34] as a way to evaluate the hiking trails conversational experience.
[13:38] We want to know, given a dataset that's indexed in Core Spotlight,
[13:42] how well does the model generate responses based on the items we expect it to find.
[13:47] We'll start by defining a dataset that adopts the ModelSampleProtocol.
[13:51] Our TrailRequest already includes the natural language input
[13:54] that a person might ask about trails in our app,
[13:57] the output is a language model response
[14:00] and an expectation of the trajectory of the request.
[14:03] We'll also be adding a set of unique identifiers of searchable items
[14:06] that we expect the tool to return for that prompt.
[14:10] If we have real data to test against, that's great;
[14:14] but if not, we can use Sample Generation APIs
[14:17] to generate data based on a prompt.
[14:19] Let's take a look at this in Xcode.
[14:22] For our evaluations, we can define a set of hiking trails
[14:25] with the metadata that our app is expected to donate to Core Spotlight.
[14:30] Then we'll build a set of seed samples to use in our evaluations.
[14:33] Samples can be serialized in any Codable format,
[14:36] and JSON works well for that purpose.
[14:39] Our samples include the query and the set of item identifiers
[14:42] we expect to be returned for the search.
[14:44] We can also provide a sample response that we can use later
[14:47] in a quality comparison with the model's actual response.
[14:51] Using the Sample Generation APIs in a command line tool,
[14:54] I can expand this seed set to many more variations,
[14:58] to get broad coverage on how people might want to ask about trails.
[15:02] The next step is to define our evaluation with metrics and trajectory.
[15:06] For our samples, we expect the trajectory of a response
[15:09] to include a call to SpotlightSearchTool to perform a query,
[15:12] so here's how we might define that expectation.
[15:16] And here's an overview of an evaluation flow
[15:19] that takes into account how many expected items were included in the final response.
[15:24] In our test target,
[15:25] our evaluation will load the trail items and samples from our generated datasets.
[15:30] Then, we'll donate the trail items to Core Spotlight,
[15:33] and configure SpotlightSearchTool for this evaluation.
[15:36] Once the evaluation completes its run,
[15:39] we can set the expectation for any metric we've included,
[15:42] like result coverage.
[15:45] This is just the start towards building comprehensive evaluations
[15:48] that will help you craft the best experience possible for your app.
[15:52] It's a big year for Foundation Models, and we hope you'll make the most of it.
[15:56] Download our sample code to see the hiking trails app in action.
[15:59] Try adding your own custom functionality to the app to really see what's possible.
[16:04] You might also want to add your own evaluation suite,
[16:06] with some inspiration from the evaluations agentic deep dive.
[16:11] And remember, we're not writing search queries anymore.
[16:14] We're providing the content, and letting intelligence do the rest.

## Code

### 0:59 - Ask the model with a Foundation Models session

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=59)

```swift
let response = try await session.respond(to: "What are some nice hikes near water?")
```

### 4:20 - Set up SpotlightSearchTool

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=260)

```swift
// Set up SpotlightSearchTool
  import CoreSpotlight
  import FoundationModels

  // In one line, the tool is ready to search your app's Core Spotlight index
  let tool = SpotlightSearchTool()

  // Or provide a custom configuration — e.g. search file paths in your app's sandbox
  let fileTool = SpotlightSearchTool(
      configuration: .init(
          sources: [
              .files
          ]
      )
  )
```

### 4:50 - Add SpotlightSearchTool to a session

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=290)

```swift
// Add SpotlightSearchTool to a session
  import CoreSpotlight
  import FoundationModels
  
  let tool = SpotlightSearchTool()

  let session = LanguageModelSession(model: model, tools: [tool], instructions: instructions)

  let response = try await session.respond(to: "What hikes have I gone on?")
```

### 6:24 - Implement an index delegate

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=384)

```swift
// Implement an index delegate
  import CoreSpotlight

  class IndexDelegate: NSObject, CSSearchableIndexDelegate {

      // Called when the index requests searchable items for the provided identifiers
      func searchableItems(forIdentifiers identifiers: [String]) async -> [CSSearchableItem] {
          let entries = await mystore.fetchEntries(ids: identifiers)
          return entries.map { makeSearchableItem(from: $0) }
      }
  }
```

### 7:37 - Track the query token for refresh

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=457)

```swift
// Track the query token for refresh
  import CoreSpotlight
  import FoundationModels

  let tool = SpotlightSearchTool()

  for await reply in tool.searchResults {
  
      if reply.queryToken != currentToken {
          // New query — start a new display section
          currentToken = reply.queryToken
      }

      switch reply.content {
      case .items(let searchItems):
      }
  }
```

### 8:42 - Set a dynamic guidance profile

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=522)

```swift
// Set a dynamic guidance profile
  import CoreSpotlight
  import FoundationModels

  let profile = SpotlightSearchTool.GuidanceProfile(
      textMatch: true,
      dates: true,
      people: false,
      attributes: [.title, .altitude, .completionDate]
  )

  let tool = SpotlightSearchTool(
      configuration: .init(
          guide: .init(level: .dynamic(profile))
      )
  )

  // On-device models have smaller context — prefer focused guidance
  let focusedTool = SpotlightSearchTool(
      configuration: .init(
          guide: .init(level: .focused(.items))
      )
  )
```

### 9:32 - Implement a ContactResolver

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=572)

```swift
// Implement a ContactResolver
  import CoreSpotlight
  import FoundationModels

  struct MyContactResolver: ContactResolver {
  
      func userIdentity() -> ResolvedContact {
          // Pull from whatever identity source your app has —
          // account profile, Contacts framework, sign-in session, etc.
          var contact = ResolvedContact(displayName: "Jane Doe")
          contact.emailAddresses = ["jane@example.com", "jdoe@work.com"]
          contact.names = ["Jane", "JD"]
          return contact
      }
  }
  
  tool.contactResolver = MyContactResolver()
```

### 11:34 - Define a custom stage

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=694)

```swift
// Define a custom stage
  import CoreSpotlight
  import FoundationModels

  @Generable
  struct HappinessStage: CustomStage {
      static var name = "happiness"
      static var description = "Scores hike by how happy the author was"
      static var inputTypes: [SearchPipelineDataType] = [.items]
      static var outputTypes: [SearchPipelineDataType] = [.scoredItems]

      @Guide(description: "Minimum happiness score (0.0-1.0) to include in results")
      var threshold: Double?

      func execute(on input: SearchPipelineData) async throws -> SearchPipelineData {
          return SearchPipelineData(payload: .scoredItems(sorted))
      }
  }

  // Register the stage by adding it to the tool's configuration
  let tool = SpotlightSearchTool(configuration: .init(
      customStages: [.happinessBoost(threshold: 0.5)])
  )
```

### 12:10 - Handle a reply data types

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=730)

```swift
// Handle a reply data types
  import CoreSpotlight
  import FoundationModels

  for await reply in tool.searchResults {

      let label = reply.label
      case .items(let searchItems):
      case .scoredItems(let scored):
      case .groupedItems(let groups):
      case .count(let count):
      case .table(let table):
      case .statistic(let statistic):
      case .text(let text):
          continue
      }   
  }
```

### 13:47 - Define an evaluation dataset with ModelSampleProtocol

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=827)

```swift
// Evaluations
  import Evaluations
  
  struct TrailRequest: ModelSampleProtocol {
  
      typealias ExpectedValue = String                    // sample response
      typealias Expectation   = TrajectoryExpectation     
      
      var input:  ModelSampleInput
      var output: ModelSampleOutput<String, TrajectoryExpectation>
      
      var expectedIdentifiers: [String]
  }
```

### 15:06 - Define the trajectory expectation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=906)

```swift
// Evaluations
  import Evaluations
  
  TrajectoryExpectation(
      unordered: [
          ToolExpectation("searchSpotlight", arguments: [.keyOnly(argumentName: "query")])
      ]   
  )
```

### 15:17 - Run the evaluation test —

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/246/?time=917)

```swift
@Test("Trail search evaluation meets quality thresholds")
  func trailSearchEval() async throws {
  
      let items = try Self.loadItems()
      let samples = try Self.loadSamples()
      
      try await Self.indexDelegate.indexSearchableItems(items)
      let tool = Self.makeSearchTool()
      
      let evaluation = TrailSearchEvaluation(
          tool: tool,
          dataset: ArrayLoader(samples: samples)
      )   
      
      let result = try await evaluation.run()
      let coverageMean = result.aggregateValue(.mean(of: Metric("ResultCoverage")))
      #expect(coverageMean >= 0.5, "Result coverage should be at least 50% across queries")
  }
```

<!-- CODEX_ANALYSIS_START -->
## Codex Analysis

## Purpose and Audience

This video is for Apple platform developers who want to turn app search into a conversational, retrieval-augmented experience. It shows how an app can let a language model answer questions using content already indexed in Core Spotlight.

The target audience is developers building iOS, iPadOS, macOS, or visionOS apps with searchable local content: notes, documents, activities, messages, media libraries, knowledge bases, or domain-specific records. The hiking trails example maps well to any app where users ask natural-language questions over personal or app-owned data.

## Technologies and APIs

The core technology is `SpotlightSearchTool`, a Core Spotlight tool that conforms to the Foundation Models `Tool` protocol. It lets a `LanguageModelSession` generate Spotlight queries, retrieve indexed app content, and use those results to produce grounded responses.

Key APIs and concepts include:

- `CoreSpotlight` for indexing app content as `CSSearchableItem`
- `FoundationModels` for `LanguageModelSession`, tool calling, guided generation, and `@Generable` types
- `SpotlightSearchTool()` for searching the app’s Core Spotlight index
- `SpotlightSearchTool.Configuration` for sources, guidance, and custom pipeline stages
- `CSSearchableIndexDelegate.searchableItems(forIdentifiers:)` for hydrating full items on demand
- `tool.searchResults` as an async stream of partial search replies
- `GuidanceProfile` for scoping which search capabilities and attributes the model should consider
- `ContactResolver` for resolving user identity references against indexed person metadata
- Custom `SearchPipelineData` stages for computation over result sets
- `Evaluations`, `ModelSampleProtocol`, `TrajectoryExpectation`, and custom metrics for validating quality

## Developer Experience Impact

The main developer benefit is that apps no longer need to manually translate every natural-language intent into hand-written search queries. Developers provide indexed content, metadata, guidance, and optional custom stages; the model decides when and how to search.

The adoption path is incremental. Existing Core Spotlight donations become the retrieval layer, then `SpotlightSearchTool` is added to a `LanguageModelSession`. More advanced behavior can be layered in later through metadata hydration, guidance profiles, contact resolution, custom stages, and evaluations.

The async result stream is important for app architecture. Developers can use the model’s final response for assistant-style UIs while also consuming `tool.searchResults` for list, table, or progressive result displays.

## User Experience or Product Impact

For users, this enables search that feels less like filtering and more like asking an informed assistant. Instead of typing exact keywords or selecting filters, a user can ask questions like “What hikes have I gone on?”, “Which trails near water did I like?”, or “How many miles did I hike each month?”

The product impact is strongest when app data is personal, contextual, or hard to browse manually. The model can combine semantic search, structured metadata, dates, locations, people, and computed summaries into a concise answer.

The video also makes clear that the UI does not need to be only chat. Apps can show the generated answer, the underlying searchable items, grouped results, counts, tables, statistics, scored items, or custom pipeline outputs.

## Code Review and Adoption Guidance

Before adding `SpotlightSearchTool`, review the quality of your Core Spotlight donations. The model’s answers will only be as useful as the indexed titles, attributes, dates, people, locations, identifiers, and text content.

Use the index delegate hydration pattern when important content is stored compactly in Spotlight and cannot be recovered directly for model reasoning. The delegate should reconstruct full `CSSearchableItem` values from your source of truth and attach only the extra attributes the model needs.

Track `reply.queryToken` when consuming `tool.searchResults`. A single user prompt may cause multiple tool calls, so UI refresh logic should separate result batches by query token instead of assuming one prompt equals one search.

Treat the code snippets as architectural examples, not drop-in complete app code. The reply-handling snippet, for example, implies a `switch reply.content` structure; production code should handle enum cases explicitly, cancellation, empty results, errors, and availability checks.

## App Integration Ideas

A notes app could answer questions across personal notes, cluster related notes, surface forgotten notes, and compute sentiment or topic scores through custom stages.

A document manager could search local files with `.files`, summarize matching documents, and display both the answer and the source files used.

A health, fitness, or travel app could answer questions over activities, dates, distances, places, companions, ratings, and user-written reflections.

A CRM or productivity app could use structured metadata to answer questions about meetings, contacts, projects, deadlines, or recent activity, while using a `ContactResolver` to disambiguate people.

A media app could let users ask for photos, videos, clips, or recordings by semantic content plus metadata such as date, location, people, or user annotations.

## Risks and Migration Notes

Poor metadata will produce poor retrieval. If titles are vague, identifiers are unstable, or useful fields are missing, the model may retrieve incomplete or irrelevant results.

Privacy boundaries need careful design. Contact resolution and personal content hydration should expose only what is necessary for the current search and should respect app permissions, account state, and user expectations.

On-device models have smaller context windows, so broad guidance can waste model context. Use `GuidanceProfile` and focused guide levels to limit capabilities to the attributes and search modes your app actually supports.

Custom pipeline stages add power but also add validation burden. Stages that compute scores, statistics, or transformations should be deterministic where possible, tested independently, and evaluated against representative datasets.

Migration is easiest for apps already using Core Spotlight. Apps without high-quality searchable donations should first invest in indexing, stable identifiers, reindex support, and representative test data.

## Actionable Takeaways

Index app content with rich, accurate Core Spotlight metadata before introducing LLM search.

Add `SpotlightSearchTool` to a `LanguageModelSession` to ground responses in app content instead of relying only on model world knowledge.

Implement `CSSearchableIndexDelegate.searchableItems(forIdentifiers:)` when the model needs full item data that Spotlight stores compactly.

Use `tool.searchResults` for progressive list-style UI and the session response for assistant-style summaries.

Scope model guidance with `GuidanceProfile`, especially for on-device models.

Use `ContactResolver` when queries may refer to the current user or known people.

Add custom `@Generable` pipeline stages for domain-specific computation such as scoring, grouping, ranking, sentiment analysis, or aggregate statistics.

Build evaluations with expected identifiers, trajectory expectations, and result coverage metrics before shipping LLM-powered search broadly.
<!-- CODEX_ANALYSIS_END -->
