---
source_url: "https://developer.apple.com/videos/play/wwdc2026/345/"
video_id: "wwdc2026-345"
title: "Discover new capabilities in the App Intents framework"
year: 2026
fetched_at: "2026-06-17T15:19:52+00:00"
---

# Discover new capabilities in the App Intents framework

## Title

Discover new capabilities in the App Intents framework

## Description

Level up your App Intents adoption with advanced features to make it faster, more flexible, and more relevant. Find out how ValueRepresentation and RelevantEntities make your content more discoverable and allow it to travel across apps, EntityCollection improves performance, and SyncableEntity let you scale across devices. Explore richer parameter types including union values and long-running intents that handle cancellation gracefully.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/345/4/bc719e14-772a-4737-aceb-6e54cda6b511/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 160 | [Open](https://developer.apple.com/videos/play/wwdc2026/345/?time=0) |
| 2:40 | Share entities across apps with ValueRepresentation | 160 | 225 | [Open](https://developer.apple.com/videos/play/wwdc2026/345/?time=160) |
| 3:45 | Register relevant entities with RelevantEntities | 225 | 425 | [Open](https://developer.apple.com/videos/play/wwdc2026/345/?time=225) |
| 7:05 | Handle entities efficiently with EntityCollection | 425 | 535 | [Open](https://developer.apple.com/videos/play/wwdc2026/345/?time=425) |
| 8:55 | Use entities across devices with SyncableEntity | 535 | 661 | [Open](https://developer.apple.com/videos/play/wwdc2026/345/?time=535) |
| 11:01 | Richer parameter types | 661 | 758 | [Open](https://developer.apple.com/videos/play/wwdc2026/345/?time=661) |
| 12:38 | Union value parameters | 758 | 806 | [Open](https://developer.apple.com/videos/play/wwdc2026/345/?time=758) |
| 13:26 | Extend execution with LongRunningIntent | 806 | 927 | [Open](https://developer.apple.com/videos/play/wwdc2026/345/?time=806) |
| 15:27 | Target the right process with ExecutionTargets | 927 | 1034 | [Open](https://developer.apple.com/videos/play/wwdc2026/345/?time=927) |
| 17:14 | Next steps | 1034 | 1082 | [Open](https://developer.apple.com/videos/play/wwdc2026/345/?time=1034) |

## Resources

- [Adopting App Intents to support system experiences](https://developer.apple.com/documentation/AppIntents/adopting-app-intents-to-support-system-experiences)
- [App Intents](https://developer.apple.com/documentation/AppIntents)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/345/4/bc719e14-772a-4737-aceb-6e54cda6b511/downloads/wwdc2026-345_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/345/4/bc719e14-772a-4737-aceb-6e54cda6b511/downloads/wwdc2026-345_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

### 0:00 - Introduction

The 2027 App Intents updates — more control, flexibility, and a smoother developer experience across Siri, Shortcuts, Spotlight, Widgets, and Apple Intelligence. Three areas: entity enhancements, richer parameters, and intent execution, built on the Landmarks Travel Tracking sample.

### 2:40 - Share entities across apps with ValueRepresentation

Beyond Transferable's File and Data representations, the new ValueRepresentation shares structured types the system understands, for example exporting a landmark as a PlaceDescriptor (GeoToolbox) so it flows to Maps for directions. Use a key-path if the entity already has the property.

### 3:45 - Register relevant entities with RelevantEntities

Spotlight indexing and interaction donation can't surface never-seen, never-used content. RelevantEntities lets you suggest entities with a context (such as running playlists when a workout starts) via updateEntities, and remove them by context, by entity, or entirely.

### 7:05 - Handle entities efficiently with EntityCollection

Resolving every entity before an intent runs is costly at scale (tagging thousands of photos). EntityCollection passes just identifiers to perform() without full resolution, a one-line parameter-type change that made tagging 1000 photos nearly instant.

### 8:55 - Use entities across devices with SyncableEntity

Siri conversations now continue across devices, but local IDs differ per device. SyncableEntity declares a stable ID (server UUID or CloudKit record ID); when you only have local IDs, SyncableEntityIdentifier pairs a local and a stable ID so on-device code uses local and the system uses stable.

### 11:01 - Richer parameter types

Declaring a @Parameter gives a native picker, Siri understanding, and localization for free, now extended to more native types like Duration (no custom time pickers) and PersonNameComponents, working across Siri, Shortcuts, and Widgets.

### 12:38 - Union value parameters

A @UnionValue enum lets one parameter accept multiple types, for example a single widget showing photos from either a landmark collection or a photo album. The macro generates type info, case metadata, and picker support (typeDisplayRepresentation, caseDisplayRepresentations), and works everywhere including Shortcuts.

### 13:26 - Extend execution with LongRunningIntent

Intents normally have 30 seconds; LongRunningIntent runs beyond it, manages the background task lifecycle, and shows progress as a Live Activity. Wrap work in performBackgroundTask and report progress (it builds on ProgressReportingIntent). Add CancellableIntent's onCancel to clean up gracefully; it also supports background GPU access.

### 15:27 - Target the right process with ExecutionTargets

When intents live in a shared package linked by the app and extensions, the system picks a process by heuristics, not always right (for example a widget favorite button needs the writing main app). ExecutionTargets overrides this to target the main app, an App Intents extension, a WidgetKit extension, or any combination.

### 17:14 - Next steps

Add ValueRepresentation to carry structured data, register relevant content, adopt EntityCollection for large entity sets, and add LongRunningIntent for work over 30 seconds. See "Code-along: Make your app available to Siri" and "Validate your App Intents adoption with AppIntentsTesting."

## Transcript

[00:07] Hi, my name is Moe, an engineer on the App Intents team.
[00:11] I'm excited to share with you, the new App Intents capabilities
[00:14] we're introducing with our 2027 releases.
[00:18] App Intents is the framework that lets you express your app's actions and content
[00:21] to other parts of the system
[00:23] in ways that feel natural and deeply integrated.
[00:27] From Siri and the Shortcuts app to Spotlight and Widgets,
[00:33] App Intents has been the engine
[00:35] behind some of the most delightful experiences on Apple platforms.
[00:39] And is now a key pillar of Apple Intelligence.
[00:42] In our 2027 releases, driven by your feature requests,
[00:46] we're bringing more control, more flexibility,
[00:49] and a significantly smoother developer experience.
[00:53] Today, we'll explore three areas.
[00:55] We'll start with entities.
[00:57] I'll show you new ways to share them across apps,
[01:00] tell the system when they're relevant, and process them at scale.
[01:05] Then, I'll walk you through new support for native types
[01:08] and union values with full Shortcuts integration.
[01:12] And finally, I'll show you how your intents can run longer,
[01:15] handle cancellation gracefully, and target the right process for execution.
[01:21] I'm going to focus on new features today.
[01:23] But, if you're new to App Intents or need a refresher on the basics,
[01:27] I'd recommend checking out "Get to know App Intents" from WWDC25.
[01:31] That video introduces the Landmarks Travel Tracking app.
[01:34] I'll be building on it with the APIs we cover today.
[01:37] You can download the sample code and follow along.
[01:41] Let's dive into what's new.
[01:42] Your entities, your app's content, like a landmark or a playlist,
[01:46] live inside your app.
[01:48] But the people using your app don't.
[01:50] They move between apps all the time.
[01:52] Let's go through a pair of examples using Mail and Maps with my travel tracking app.
[01:57] I built a shortcut to share trip ideas with friends.
[02:01] It finds a nearby landmark and sends it along with a message.
[02:04] My entity conforms to transferable from the CoreTransferable framework.
[02:09] So the shortcut can share it in a format Mail can use.
[02:12] And that works great.
[02:14] But what if instead of sending it to a friend,
[02:17] I want to get directions to that landmark?
[02:19] Well, that won't work.
[02:21] Maps needs some structured information — a coordinate, an address,
[02:25] or something it can navigate to.
[02:27] But that kind of data doesn't have an associated data format
[02:30] that can be put in a file or data.
[02:33] The existing file and data representations
[02:35] work great for known formats like PDFs or images —
[02:39] but not for structured types that don't have any.
[02:42] This is where ValueRepresentation comes in.
[02:45] It's a new representation type that lets you share structured types
[02:49] that the system already understands.
[02:51] Here's my LandmarkEntity — it represents a place in the travel tracking app.
[02:56] It already conforms to Transferable, so I just need to add a ValueRepresentation
[03:01] alongside any existing representations.
[03:04] Inside my ValueRepresentation,
[03:06] I export my landmark's coordinate and name,
[03:09] as a PlaceDescriptor from the GeoToolbox framework.
[03:12] PlaceDescriptor carries coordinates and other metadata
[03:14] that Maps needs to navigate.
[03:17] If my entity already has a PlaceDescriptor @Property,
[03:21] I can skip the closure entirely and use a key-path.
[03:24] Same result, much less code.
[03:28] So, going back to my shortcut, I tap run —
[03:32] my landmark flows to Maps as a PlaceDescriptor,
[03:35] and Maps opens with directions to the landmark.
[03:39] Your entities now have more ways to travel across apps.
[03:43] Now, let's talk about helping the system suggest them when they are relevant.
[03:47] Suppose you're building a music app like CosmoTunes,
[03:50] the sample app from the video
[03:52] "Explore advanced App Intents features for Siri and Apple Intelligence".
[03:57] Your app has a brand new, high-tempo playlist,
[03:59] that's perfect for running.
[04:01] When someone sets up a running workout in the Fitness app,
[04:04] they get a list of suggested playlists.
[04:07] How do you get your playlist into those suggestions?
[04:11] Today, you have two ways to make your content available to the system.
[04:15] The first is to index your content with Spotlight.
[04:18] This makes it available to people searching for your content
[04:21] in the Spotlight UI, including semantic search.
[04:24] This is also the primary way Siri is able to retrieve your content.
[04:29] The second approach is interaction donation.
[04:32] When people take actions in your app, you donate those interactions to the system
[04:36] through the IntentDonationManager API.
[04:39] Over time, the system learns patterns
[04:41] and can suggest similar actions in the future.
[04:44] Siri also uses these interactions to deliver a more personalized experience.
[04:49] But what about that new playlist?
[04:51] Nobody's searched for it in Spotlight since they don't know it exists.
[04:55] And since nobody's played it, there's no interaction to donate either.
[04:59] You need a way to tell the system this playlist is relevant
[05:03] so it can surface it at the right moment.
[05:06] Introducing RelevantEntities.
[05:08] With RelevantEntities, you can suggest entities to the system
[05:12] and provide context about when and why they're relevant.
[05:15] Here's how this works.
[05:18] You start by identifying the relevant entities —
[05:20] in this case, your running playlists.
[05:23] Next, you create a context to tell the system
[05:26] these playlists are relevant when someone starts a run.
[05:29] Then you call updateEntities to register them.
[05:33] The system surfaces these playlists as suggestions in the right context —
[05:37] even if they were never played before.
[05:40] Entities stay registered until you remove them.
[05:43] You can removeAllEntities for a specific context,
[05:47] remove specific entities from a context,
[05:50] or clear all your entities across all contexts.
[05:54] Now you have more options for helping people discover your content.
[05:58] How do you choose between them?
[06:00] Use Spotlight when you want your content to be searchable and retrievable by Siri.
[06:05] Use interaction donation to teach Siri and the system
[06:09] how people use your app — so it can identify patterns
[06:11] and suggest actions people may want to repeat.
[06:14] And use RelevantEntities to hint to the system
[06:17] which content is relevant in specific situations —
[06:20] so the system can suggest it at the right moment.
[06:24] For more on these topics, check out our new documentation on Spotlight
[06:27] and interaction donation.
[06:30] Your entities are shared and the system knows when they're relevant.
[06:33] Now, let's make them more efficient.
[06:36] Back in the travel tracking app.
[06:38] The app has landmark photos,
[06:40] but I also wanted to let people save their own travel photos.
[06:44] So I added a photo album view —
[06:46] and to make the photos available to the system,
[06:48] I defined a PhotoEntity with an app schema for photos.
[06:52] This gives the system the context it needs to work with my photos across Siri,
[06:56] Shortcuts, and Spotlight.
[07:00] I also created an intent to tag my photos by keyword
[07:03] so people could organize and find them easily.
[07:06] As the photo library grew, I noticed something.
[07:09] Tagging a lot of photos at once was slower than expected.
[07:12] Let's walk through the code to understand why.
[07:16] The intent is very simple, it just adds a keyword to my photos.
[07:20] It takes a list of photo entities and a tag as @Parameter.
[07:25] And the perform method just applies the tag to each photo item.
[07:28] So why was that, actually a problem?
[07:32] Well, it has to do with how app intents resolve parameters.
[07:37] Before an intent runs, the system resolves every entity.
[07:41] That means calling the entity query to populate all of its properties,
[07:45] so the intent has everything it may need.
[07:47] For most intents, that's exactly what you want.
[07:50] But in my case, this meant resolving hundreds or thousands of photo entities,
[07:55] even though my code only needs the entity ID to update my data model.
[07:59] So, how do I fix this?
[08:01] EntityCollection fixes this.
[08:03] It's a new type that stores an array of entity identifiers,
[08:07] instead of the fully resolved entities.
[08:09] When you use EntityCollection as your parameter type,
[08:12] the system passes just the identifiers to the intent's perform method,
[08:16] without resolving the full entities.
[08:18] Here's the updated code.
[08:20] I changed my @Parameter type to EntityCollection,
[08:22] and passed the identifiers directly to my tagging method.
[08:26] And that's all it took.
[08:28] To confirm the fix worked,
[08:30] I built a Shortcut to find and tag 1000 photos.
[08:34] First, with a regular array of photo entities.
[08:40] Then with EntityCollection, which was almost instant.
[08:44] The code change is small,
[08:45] but the performance difference is significant.
[08:49] Now, what happens when the same entity needs to work on multiple devices?
[08:55] With our 2027 releases, Siri can continue conversations across devices —
[09:00] and your entities can be part of those conversations.
[09:03] If your app runs on multiple devices,
[09:06] people might start a conversation with Siri on one device
[09:09] and continue on another.
[09:10] But there's a challenge.
[09:12] If I ask Siri on my iPhone to add a photo to an album,
[09:16] then switch to my other device and ask Siri to tag that photo —
[09:20] Siri might not be able to find that photo.
[09:22] To understand why, let's think about how entities are identified.
[09:27] Every entity needs an ID, that's how the system finds it.
[09:30] Your entity's ID might be generated locally on each device.
[09:34] Local IDs work great on the device they were created on.
[09:37] But each device generates its own local IDs.
[09:41] So the same entity can end up with a different ID on each device.
[09:45] For Siri to reference your entities across devices,
[09:48] it needs a stableID that's the same everywhere.
[09:51] That could come from your server, or from CloudKit record IDs.
[09:55] Then, you need a way to tell the system your entity's ID is stable.
[09:59] That's what SyncableEntity does —
[10:01] it declares to the system that your entity's ID is stable
[10:05] and can be used across devices.
[10:07] Here's how to adopt it.
[10:09] I start by adding the SyncableEntity protocol to my entity.
[10:13] Then, I need to provide the stable ID.
[10:16] If your entity already uses an ID that's the same across all devices —
[10:21] like a server-assigned UUID or a CloudKit record ID —
[10:24] no more change is needed.
[10:26] But if you use local identifiers, like CoreData row IDs, you need both:
[10:31] a local ID and a stable one.
[10:33] SyncableEntityIdentifier pairs them into a single ID.
[10:37] On-device, your code uses the local ID.
[10:39] And across devices, the system uses the stable one.
[10:43] So far, we've focused on entities.
[10:46] Now, let's talk about the intents that use them.
[10:49] Your intents take parameters — the inputs people provide,
[10:53] like a date, a name, or an address.
[10:56] When you declare a @Parameter, the system gives you a native picker,
[10:59] Siri understanding, and localization for free.
[11:02] We're extending that same support to more native types.
[11:06] We're adding native support for Duration, so no more building custom time pickers.
[11:11] And PersonNameComponents for structured name input
[11:14] instead of a plain string.
[11:16] And more.
[11:19] Each one gets a native picker and works everywhere your intent does —
[11:22] Siri, Shortcuts and Widgets.
[11:25] Those are individual types — one type per @Parameter.
[11:29] But sometimes a parameter needs to accept more than one type.
[11:33] A union value is a Swift enum where each case wraps a different type,
[11:38] letting a single parameter represent one of several options.
[11:42] Now that I have both landmarks and travel photos in the app,
[11:46] I wanted a widget that shows photos from either a photo album
[11:49] or a landmark collection.
[11:51] With @UnionValue supporting input parameters,
[11:54] I can use one widget for both.
[11:56] Here's the code.
[11:57] I define my union value as an enum, the @UnionValue macro.
[12:01] And each case wraps a different entity type —
[12:04] one for landmark collections, and one for photo albums.
[12:08] The macro generates everything the system needs —
[12:11] type information, case metadata, and picker support.
[12:15] I also configure how each option appears in the picker.
[12:19] typeDisplayRepresentation is the label for the overall type
[12:22] and caseDisplayRepresentations maps each case to the name shown in the picker.
[12:28] And this isn't limited to Widgets —
[12:30] @UnionValue parameters work everywhere your intent does,
[12:34] including the Shortcuts app.
[12:37] To learn more, check out the travel tracking sample code project
[12:40] and its corresponding article.
[12:43] Everything we've covered so far makes your entities and parameters
[12:46] more expressive and efficient.
[12:48] Now, let's talk about execution.
[12:52] When your intent runs — from Siri, Shortcuts, or any system surface —
[12:56] it only has 30 seconds to finish.
[12:59] That works for most everyday actions.
[13:01] But not every intent is that quick.
[13:03] Now that my app supports tagging and organizing photos,
[13:07] I wanted to let people share their travel photos —
[13:09] uploading them to a shared album without opening the app.
[13:13] So I created an upload intent
[13:15] and added a button to my widget to trigger it.
[13:17] But with large photos, the upload takes time —
[13:20] and the intent kept failing because it couldn't finish
[13:23] within the 30-second limit.
[13:25] LongRunningIntent fixes this.
[13:27] It lets your intent run beyond the 30-second limit —
[13:30] and manages the background task lifecycle of your app.
[13:33] And as your intent runs, progress updates appear automatically as a Live Activity.
[13:38] Now, lets check out the code.
[13:41] Here's the intent I wrote to upload my photos.
[13:44] I'm conforming to LongRunningIntent.
[13:47] I take a photo file as input.
[13:50] Then I wrap my work in performBackgroundTask
[13:52] for extended execution.
[13:55] LongRunningIntent requires the intent to report progress,
[13:58] so the system knows it's still working and hasn't stalled.
[14:01] And because it builds on ProgressReportingIntent,
[14:04] I get a built-in progress object to track my work.
[14:07] I calculate the number of chunks for the file and set the total count,
[14:12] then upload each chunk and update the progress as I go.
[14:18] Here's what happens when my intent runs.
[14:21] It can run longer and there's a stop button right on the Live Activity,
[14:25] so the person can cancel it at anytime.
[14:28] Though, It'd be great if my intent got a heads-up before being stopped.
[14:33] CancellableIntent lets your intent clean up gracefully when cancelled —
[14:37] whether the person tapped cancel,
[14:39] the system timed out or needed to reclaim resources.
[14:43] Here's how I can add cancellation support.
[14:46] I add CancellableIntent
[14:49] and implement the onCancel handler.
[14:52] When cancellation reason happens,
[14:54] handler gives me the reason,
[14:56] and I can use it to cleanup partial uploads
[14:59] or cancel in-flight requests.
[15:01] LongRunningIntent also supports background GPU access on supported devices —
[15:06] for tasks like photo processing or on-device inference.
[15:10] Just make sure to add GPU access to your app's entitlement.
[15:14] To learn more about the mechanics of running tasks in the background,
[15:17] check out this video from WWDC25.
[15:20] So far we've covered how long your intent runs
[15:23] and what happens when it stops.
[15:25] Let's talk about which process runs it.
[15:28] As your app grows, you may move some intents into a Widget extension,
[15:32] or an App Intents extension.
[15:34] Lightweight, separate processes that can handle requests without launching your app.
[15:40] You may also create a shared Swift package
[15:44] or framework where your intents and entities live,
[15:47] and import it into your app and extensions.
[15:50] In fact, that's exactly what I did with the travel tracking app —
[15:53] all my intents live in a shared package,
[15:56] imported by both the main app and the widget extension.
[15:59] When your intents, entities, and queries live in a shared package like this —
[16:03] linked by your app and extensions —
[16:05] the system has to decide,
[16:07] which process runs each intent when a request comes in.
[16:10] It picks a target based on heuristics like
[16:12] if the app is already running, it prefers the app.
[16:15] and if not, it launches the extension.
[16:18] But sometimes that's not the right choice.
[16:21] For example, I wanted to add a favorite button to my widget
[16:25] so people can mark a photo as favorite right from the Home Screen.
[16:30] My widget shares the data model with the app —
[16:32] but having two processes write to the same data store
[16:36] can cause conflicts.
[16:38] So I gave the widget read-only access and the main app handles all the writes.
[16:43] When someone taps that button, the intent needs to run in the main app.
[16:47] ExecutionTargets lets you tell the system
[16:50] exactly which process should run your intent.
[16:53] Here's how.
[16:55] You can target the main app,
[16:57] an appIntentsExtension,
[17:00] a widgetKitExtension,
[17:02] or any combination.
[17:03] With ExecutionTargets, you override the system's heuristics
[17:07] and control exactly which process handles your intent.
[17:10] That wraps up the new features I wanted to share.
[17:13] As next steps: add ValueRepresentation to your entities
[17:17] so they can carry structured data across apps.
[17:21] Register relevant content with the system —
[17:23] so it gets surfaced at the right moment.
[17:26] Adopt EntityCollection to make your intents faster
[17:29] when working with large numbers of entities.
[17:31] And add LongRunningIntent to any intent that needs more than 30 seconds to finish.
[17:36] To build your app's Siri experience step by step,
[17:39] check out "Code-along: Make your app available to Siri".
[17:43] And to test your intents with the new AppIntentsTesting framework,
[17:47] check out "Validate your App Intents adoption with AppIntentsTesting".
[17:51] I can't wait to see what you build and thanks for watching!

## Code

### 0:01 - Share structured entities with ValueRepresentation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/345/?time=1)

```swift
struct LandmarkEntity: AppEntity, Transferable {
      var id: Int
      var landmark: Landmark  // contains CLLocationCoordinate2D

      static var transferRepresentation: some TransferRepresentation {
          ValueRepresentation(
              exporting: { entity in
                  PlaceDescriptor(
                      representations: [.coordinate(entity.landmark.locationCoordinate)],
                      commonName: entity.landmark.name
                  )
              }
          )
      }
  }

  // If the entity already has a PlaceDescriptor property, use a key-path — much less code:
  struct LandmarkEntity: AppEntity, Transferable {
      var id: Int
      @Property var placeDescriptor: PlaceDescriptor

      static var transferRepresentation: some TransferRepresentation {
          ValueRepresentation(exporting: \.placeDescriptor)
      }
  }
```

### 5:18 - Register relevant entities with RelevantEntities

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/345/?time=318)

```swift
// Suggest playlists for the workout session
  let playlistEntities = [dailyRun, runningMix]
  let workoutContext = AppEntityContext.audio(.workout(activityType: .running))

  try await RelevantEntities.shared.updateEntities(
      playlistEntities, for: workoutContext
  )
  
  // Clear all entities for a context
  try await RelevantEntities.shared.removeAllEntities(for: workoutContext)

  // Remove specific entities from a context
  try await RelevantEntities.shared.removeEntities(playlistEntities, from: workoutContext)

  // Or remove all entities across all contexts
  try await RelevantEntities.shared.removeAllEntities()
```

### 7:15 - Handle large entity sets with EntityCollection

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/345/?time=435)

```swift
struct TagPhotosIntent: AppIntent {
      static let title: LocalizedStringResource = "Tag Travel Photos"

      @Parameter var photos: EntityCollection<PhotoEntity>   // was: [PhotoEntity]
      @Parameter var tag: String

      func perform() async throws -> some IntentResult {
          modelData.tagPhotos(ids: photos.identifiers, tag: tag)   // was: tagPhotos(photos, tag: tag)
          return .result()
      }
  }
```

### 10:14 - Make entity IDs stable with SyncableEntity

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/345/?time=614)

```swift
// If your ID is already stable across devices (server UUID, CloudKit record ID):
  struct PhotoEntity: AppEntity, SyncableEntity {
      var id: Int  // Already stable across devices — that's it
  }
  
  // If you use local IDs, pair a local and a stable ID:
  struct PhotoEntity: AppEntity, SyncableEntity {
      var id: SyncableEntityIdentifier<String, String>

      init(localID: String, stableID: String) {
          self.id = SyncableEntityIdentifier(local: localID, stable: stableID)
      }
  }
```

### 11:58 - Accept multiple types with @UnionValue

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/345/?time=718)

```swift
@UnionValue
  enum TravelGalleryContent {
      case landmarkCollection(LandmarkCollectionEntity)
      case photoAlbum(PhotoAlbumEntity)

      static let typeDisplayRepresentation: TypeDisplayRepresentation = "Travel Gallery"
      static let caseDisplayRepresentations: [Cases: DisplayRepresentation] = [
          .landmarkCollection: "Landmark Collection",
          .photoAlbum: "Photo Album"
      ]
  }
```

### 13:41 - Run beyond 30 s with LongRunningIntent + CancellableIntent

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/345/?time=821)

```swift
struct UploadPhotoIntent: LongRunningIntent, CancellableIntent {
      static let title: LocalizedStringResource = "Upload Photo"

      @Parameter var photo: IntentFile
  
      func perform() async throws -> some IntentResult & ProvidesDialog {
          let result = try await performBackgroundTask {
              let chunks = calculateChunks(for: photo)
              progress.totalUnitCount = Int64(chunks)

              for chunk in 1...chunks {
                  try Task.checkCancellation()
                  try await uploadChunk(chunk)
                  progress.completedUnitCount = Int64(chunk)
              }
              return "Upload complete!"
          } onCancel: { reason in
              cleanup(for: reason)
          }
          return .result(dialog: "\(result)")
      }
  }
```

### 16:54 - Control which process runs your intent with ExecutionTargets

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/345/?time=1014)

```swift
// Write operation — needs the main app
  struct UpdateFavoriteIntent: AppIntent {
      static var allowedExecutionTargets: ExecutionTargets { .main }
  }

  // Standalone download — runs in the extension
  struct DownloadPhotoIntent: AppIntent {
      static var allowedExecutionTargets: ExecutionTargets { .appIntentsExtension }
  }

  // Display-only — runs in the widget extension
  struct GetLandmarkStatusIntent: AppIntent {
      static var allowedExecutionTargets: ExecutionTargets { .widgetKitExtension }
  }

  // Works in either — lets the system choose
  struct TagPhotosIntent: AppIntent {
      static var allowedExecutionTargets: ExecutionTargets { [.main, .appIntentsExtension] }
  }
```

<!-- CODEX_ANALYSIS_START -->
## Codex Analysis

## Purpose and Audience

This video is for developers who already use, or are ready to adopt, App Intents beyond basic Siri and Shortcuts support. It focuses on making app actions and app content work better across Siri, Shortcuts, Spotlight, Widgets, Apple Intelligence, and extensions.

The target audience is teams with real app data models: places, photos, playlists, albums, files, or other entities that need to be discovered, shared, resolved, synced, or acted on. It is especially relevant for apps with widgets, App Intents extensions, background work, shared Swift packages, CloudKit/server-backed data, or large entity collections.

## Technologies and APIs

The video centers on new App Intents capabilities:

- `ValueRepresentation` for sharing structured values through `Transferable`, such as exporting a `LandmarkEntity` as a `PlaceDescriptor` so Maps can navigate to it.
- `RelevantEntities` for registering entities that should be suggested in specific contexts, using APIs like `updateEntities`, `removeEntities`, and `removeAllEntities`.
- `EntityCollection<Entity>` for passing only entity identifiers into an intent instead of forcing full entity resolution.
- `SyncableEntity` and `SyncableEntityIdentifier` for stable cross-device entity identity.
- Expanded native `@Parameter` types such as `Duration` and `PersonNameComponents`.
- `@UnionValue` for parameters that can accept multiple wrapped entity types.
- `LongRunningIntent`, `performBackgroundTask`, progress reporting, and `CancellableIntent` for work that exceeds the normal intent execution window.
- `ExecutionTargets` for controlling whether an intent runs in the main app, an App Intents extension, a WidgetKit extension, or multiple targets.

## Developer Experience Impact

The main developer experience improvement is that App Intents can now model more real-world app behavior with less custom glue code. `ValueRepresentation` avoids forcing structured data into file/data transfer formats. Native parameter support reduces custom picker and localization work. `@UnionValue` avoids duplicating intents or widgets just because input can come from more than one entity type.

`EntityCollection` is a particularly practical improvement: changing a parameter from `[PhotoEntity]` to `EntityCollection<PhotoEntity>` lets the intent operate on identifiers directly, avoiding expensive pre-resolution of every entity. That is a small code change with major performance impact for bulk workflows.

`LongRunningIntent` also removes a lot of lifecycle complexity. Instead of trying to squeeze uploads, processing, or inference into a 30-second window, the framework manages extended background execution and exposes progress through the system.

`ExecutionTargets` improves predictability for apps that share intents across the app and extensions. Developers no longer have to rely only on system heuristics when a write must happen in the main app or a read-only operation can safely run in an extension.

## User Experience or Product Impact

For users, these APIs make App Intents feel more integrated and less brittle. A landmark can move from a travel app into Maps as navigable place data, not just as a generic shared item. A new running playlist can appear when starting a workout, even before the user has searched for or played it.

Large batch actions become faster because the system does not resolve unnecessary entity details. Siri conversations can continue across devices because entities have stable identifiers. Widgets and Shortcuts can offer cleaner configuration because native pickers and union values better match the user’s mental model.

Long-running intents improve trust for slow tasks like uploads or photo processing. Users can see progress as a Live Activity and cancel the work, while the app gets a chance to clean up partial state.

## Code Review and Adoption Guidance

When reviewing adoption of `ValueRepresentation`, check that the exported value is semantically correct for the receiving system. For example, a `PlaceDescriptor` should include accurate coordinates and useful display metadata, not just the minimum data needed to compile.

For `RelevantEntities`, review lifecycle carefully. Registered entities stay active until removed, so apps need clear rules for updating and clearing stale suggestions. Context choice matters: overbroad contexts can make suggestions noisy, while overly narrow contexts may never surface useful content.

For `EntityCollection`, confirm the intent really only needs identifiers. If `perform()` needs display names, metadata, permissions, or validation from the full entity, full resolution may still be appropriate.

For `SyncableEntity`, verify that the stable ID is truly stable across devices. Server IDs and CloudKit record IDs are good fits; local database row IDs are not. If local IDs are required internally, use `SyncableEntityIdentifier` so app code can keep local lookup efficiency while the system gets cross-device identity.

For `LongRunningIntent`, code review should focus on progress accuracy, cancellation handling, idempotency, retry behavior, and cleanup of partial work. The sample’s `Task.checkCancellation()`, chunked upload loop, and `onCancel` cleanup are the right shape for production code.

For `ExecutionTargets`, review data ownership. Write operations should run where the authoritative store is safely mutated, often the main app. Read-only or isolated work can run in extensions.

## App Integration Ideas

A travel app can export landmarks through `ValueRepresentation` so Shortcuts can send them to Maps, Calendar, Mail, or other apps that understand structured place data.

A music, fitness, meditation, or learning app can use `RelevantEntities` to surface content at situational moments: running playlists during workouts, focus sessions during work hours, lessons near a scheduled study block, or travel guides near a destination.

A photo, document, or notes app can use `EntityCollection` for bulk tagging, moving, archiving, or applying metadata across thousands of items.

A CloudKit-backed app can adopt `SyncableEntity` so Siri and Apple Intelligence can refer to the same entity across iPhone, iPad, Mac, Vision Pro, or Apple Watch.

A widget can use `@UnionValue` to support one configurable surface that accepts different source types, such as an album, smart folder, project, collection, or location.

Apps with uploads, exports, transcription, media processing, or on-device inference can use `LongRunningIntent` so those tasks can be launched from Siri, Shortcuts, or widgets without opening the app.

## Risks and Migration Notes

The biggest migration risk is identity. Apps that currently expose local-only entity IDs may work on one device but fail in cross-device Siri flows. Those entities should be audited before adopting `SyncableEntity`.

Performance improvements from `EntityCollection` depend on using it only where full entity data is unnecessary. Migrating blindly could remove validation or authorization checks that previously happened during entity resolution.

`RelevantEntities` can degrade product quality if treated as a promotional channel. Suggestions should be timely, sparse, and contextually justified.

Long-running intents introduce background execution responsibilities. Apps need cancellation-safe code, resumable or cleanup-safe operations, accurate progress, and appropriate entitlements for specialized work such as background GPU access.

`ExecutionTargets` can fix process-routing bugs, but incorrect targets can create new ones. Teams should map which process owns reads, writes, shared stores, and extension-safe dependencies before setting `allowedExecutionTargets`.

## Actionable Takeaways

Audit existing `AppEntity` types and add `ValueRepresentation` where the entity can be expressed as a structured system value, especially places, contacts, files, media, or other interoperable data.

Use `RelevantEntities` for content that should be suggested before the user has searched for it or interacted with it.

Replace large `[Entity]` parameters with `EntityCollection<Entity>` when the intent only needs identifiers.

Adopt `SyncableEntity` for any entity that may appear in Siri or Apple Intelligence flows across devices.

Replace custom parameter UI with native supported types such as `Duration` and `PersonNameComponents` where possible.

Use `@UnionValue` when separate intents or widget configurations differ only by the type of source entity.

Convert uploads, exports, processing, and inference intents to `LongRunningIntent` when they can exceed 30 seconds, and implement cancellation cleanup.

Set `ExecutionTargets` explicitly for shared-package intents when the default process heuristic does not match the app’s data ownership model.
<!-- CODEX_ANALYSIS_END -->
