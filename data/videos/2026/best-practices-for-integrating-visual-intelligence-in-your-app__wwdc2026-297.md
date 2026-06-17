---
source_url: "https://developer.apple.com/videos/play/wwdc2026/297/"
video_id: "wwdc2026-297"
title: "Best practices for integrating visual intelligence in your app"
year: 2026
fetched_at: "2026-06-17T15:19:52+00:00"
---

# Best practices for integrating visual intelligence in your app

## Title

Best practices for integrating visual intelligence in your app

## Description

Gain insight on how visual intelligence can transform content discovery in your app. Explore how to define entities, process images, and handle multiple result types effectively. Learn best practices for optimizing speed and relevance, and discover how intents enable direct actions like opening or playing content with a single tap.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/297/5/25343020-b502-4808-967a-6f6460789dc2/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:07 | Introduction | 7 | 122 | [Open](https://developer.apple.com/videos/play/wwdc2026/297/?time=7) |
| 2:02 | Defining your content | 122 | 303 | [Open](https://developer.apple.com/videos/play/wwdc2026/297/?time=122) |
| 5:03 | Implementing a query | 303 | 498 | [Open](https://developer.apple.com/videos/play/wwdc2026/297/?time=303) |
| 8:18 | Opening results | 498 | 603 | [Open](https://developer.apple.com/videos/play/wwdc2026/297/?time=498) |
| 10:03 | Mac and iPad adoption | 603 | 747 | [Open](https://developer.apple.com/videos/play/wwdc2026/297/?time=603) |
| 12:27 | Returning multiple result types | 747 | 776 | [Open](https://developer.apple.com/videos/play/wwdc2026/297/?time=747) |
| 12:56 | Continuing search in your app | 776 | 867 | [Open](https://developer.apple.com/videos/play/wwdc2026/297/?time=776) |
| 14:27 | System store integrations | 867 | 1036 | [Open](https://developer.apple.com/videos/play/wwdc2026/297/?time=867) |
| 17:16 | Next steps | 1036 | 1065 | [Open](https://developer.apple.com/videos/play/wwdc2026/297/?time=1036) |

## Resources

- [Integrating your app with visual intelligence](https://developer.apple.com/documentation/VisualIntelligence/integrating-your-app-with-visual-intelligence)
- [Visual Intelligence](https://developer.apple.com/documentation/VisualIntelligence)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/297/5/25343020-b502-4808-967a-6f6460789dc2/downloads/wwdc2026-297_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/297/5/25343020-b502-4808-967a-6f6460789dc2/downloads/wwdc2026-297_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

### 0:07 - Introduction

Visual Intelligence integration and what's new in iOS 26, iPadOS, and macOS, using a sample music-discovery app built throughout the session. Outlines the agenda: defining content, implementing a query, cross-platform adoption, and system store integrations.

### 2:02 - Defining your content

Model your app's content as an AppEntity so Visual Intelligence can display it in search results. Covers the entity's DisplayRepresentation (title, subtitle, thumbnail) and best practices around concise identifying text and thumbnail-sized images.

### 5:03 - Implementing a query

IntentValueQuery returns results from a SemanticContentDescriptor's pixel buffer — using the Vision framework's GenerateImageFeaturePrintRequest for on-device image similarity, with pre-computed feature prints and distance thresholds to keep results fast.

### 8:18 - Opening results

Implement an OpenIntent to take people straight to the selected content. Keep it lightweight since it runs as the app foregrounds, and reuse an existing OpenIntent rather than creating one specific to Visual Intelligence.

### 10:03 - Mac and iPad adoption

The same entities, query, and OpenIntent carry over to iPadOS and macOS with minimal changes. Account for platform differences such as camera versus screenshot input and the much larger pixel buffers on Mac that may need resizing.

### 12:27 - Returning multiple result types

The @UnionValue type returns more than one entity type from a single query — here albums plus nearby concerts — encouraging you to derive related content rather than only matching pixels.

### 12:56 - Continuing search in your app

The semanticContentSearch schema lets people continue into your full in-app search — pre-populating results from the captured context so they land on filters, categories, and deeper content.

### 14:27 - System store integrations

Visual Intelligence can also write data your app reads back via system stores: events through EventKit (EKEventStore), contacts via CNContactStore, and medical-device readings via HealthKit (HKHealthStore). Observe store-change notifications so captured data appears automatically.

### 17:16 - Next steps

Recaps the two integration points, Image Search and system stores, across iOS, iPadOS, and macOS. Points to documentation and related App Intents and Vision sessions.

## Transcript

[00:07] Hi, I'm David,
[00:09] an ML engineer on System Experience.
[00:13] Let's build something with Visual Intelligence.
[00:16] In this session, I'll take you step by step
[00:19] through integrating your app with Visual Intelligence
[00:23] and share some best practices along the way.
[00:26] Since Visual Intelligence was introduced, people have been using it
[00:30] to quickly learn more about what's around them
[00:33] whether in their physical surroundings or on their iPhone screen.
[00:39] This year, we're adding new capabilities like adding to contacts,
[00:43] saving multiple calendar events, and medical device logging,
[00:48] as well as bringing Visual Intelligence to iPad and macOS.
[00:55] So how do you bring your app into this experience?
[00:58] I'll show you by building one.
[01:00] I love listening to and discovering new music.
[01:04] So I want to create an app that helps me discover albums
[01:07] and find upcoming concerts.
[01:10] Here's what we'll build today.
[01:12] This is my music app.
[01:14] I can browse albums, check out upcoming concerts,
[01:17] and start listening to anything with a tap.
[01:21] If I take a picture or screenshot of some album artwork,
[01:25] and highlight to search,
[01:26] my app shows matching albums and concerts right in Visual Intelligence.
[01:31] I can even capture a post about an upcoming concert,
[01:36] use Visual Intelligence to add the event to my calendar
[01:41] and the concert shows up automatically in my app.
[01:45] By the end of this session, you'll know how to build all of this.
[01:49] There are a few steps
[01:50] to making the most of your integration with Visual Intelligence,
[01:53] which I'll go over today.
[01:55] First, we'll define the content we want to return from our app
[01:59] using App entities.
[02:02] Next, we'll implement a query so Visual Intelligence can find
[02:07] and return our app's content.
[02:10] Then, we'll take our integration beyond iOS — bringing it to Mac and iPad,
[02:17] covering some considerations for each platform along the way.
[02:22] And to wrap things up, we'll explore system store integrations
[02:27] where information extracted by Visual Intelligence
[02:30] can be read by your app automatically,
[02:32] from common data stores you may have already adopted.
[02:36] Let's start with the basics of Image Search.
[02:39] Integrating Image Search leverages both the App Intents
[02:43] and Visual Intelligence frameworks.
[02:46] If you're new to App Intents,
[02:47] I'd recommend checking out these sessions from WWDC25.
[02:54] The first step to integrating Image Search is defining the content we want to return.
[03:00] We'll use App entities from the App Intents framework for this.
[03:04] App entities are the nouns within your app.
[03:07] In our app, I want our Image Search to first return visually similar albums,
[03:12] so I'll define an album entity.
[03:16] Let's see how this looks in code.
[03:20] We'll start by defining an AlbumEntity
[03:22] that Visual Intelligence can display in its search results.
[03:27] First I'll add a default EntityQuery
[03:30] and a typeDisplayRepresentation, which are standard for any App entity.
[03:37] Then I'll define the content of the entity.
[03:41] Each AlbumEntity has an identifier,
[03:43] name, artistName, and thumbnail data for the album artwork.
[03:50] And I'll add a displayRepresentation
[03:52] which tells Visual Intelligence how to present each result.
[03:57] Let's talk about the display representation we just defined.
[04:01] This is the first thing people will see in the Image Search results.
[04:05] And there's not a lot of room —
[04:07] you get about three lines of text for a title and subtitle,
[04:11] as well as a thumbnail image.
[04:15] It's good practice to put the most important
[04:17] identifying information here.
[04:19] In my case, the album name and the artist.
[04:24] And if you initialize a display representation
[04:27] with an image URL,
[04:29] I'd recommend serving a thumbnail-sized image when appropriate,
[04:33] rather than pointing to your full-resolution asset.
[04:38] For example, if you always expect to return multiple results,
[04:42] using smaller images can help your results load faster
[04:46] and still look good in a two column layout.
[04:50] However, if you only return one result,
[04:54] keep in mind that this image will take up the full width of the results sheet.
[04:59] Now that I have my entity defined,
[05:02] how does Visual Intelligence actually query my app for results?
[05:06] That's where the Intent value query comes in.
[05:10] An Intent value query is a lightweight query protocol
[05:13] that provides entity values to the system.
[05:17] You might already have one
[05:18] if you've adopted App Intents to make your app work with Siri.
[05:23] For Visual Intelligence, the key difference is the input,
[05:28] the system passes a SemanticContentDescriptor
[05:31] containing information about the captured image.
[05:35] Let's jump back to the code to build this.
[05:39] I'll adopt the IntentValueQuery protocol
[05:42] and implement its values for requirement with a SemanticContentDescriptor as input.
[05:49] In the body, I'll grab the pixelBuffer from the input
[05:53] and pass it to my catalog.search method, which returns matching albums.
[05:59] But how does that search actually work?
[06:01] Let's look at that next.
[06:05] For this app, I'll search on device using a local catalog of saved albums.
[06:11] I'll use the Vision framework for this,
[06:14] which provides pre-trained machine learning models for computer vision tasks.
[06:20] Each entry in our catalog will have a featurePrint,
[06:23] a compact numerical representation of the image,
[06:26] which we can use to compare image similarity.
[06:31] I'll define a function to compute feature prints
[06:34] using GenerateImageFeaturePrintRequest.
[06:37] I'll make sure to pre-compute these for albums in my catalog,
[06:41] so we don't need to do this computation at query time.
[06:45] For our query, I'll first convert the pixelBuffer to a CGImage
[06:49] using VideoToolbox.
[06:52] Then, I'll generate a new feature print for this image.
[06:57] I'll compare that against the pre-computed feature prints in my catalog,
[07:01] applying a maximum distance threshold to filter out dissimilar results.
[07:08] Finally, I sort by similarity and return the top results.
[07:14] A few things to note.
[07:16] I pre-compute feature prints for my album catalog,
[07:19] to keep the query fast.
[07:21] And I sort results by similarity so the best match appears first.
[07:26] Whether you're searching on device or hitting a server,
[07:30] the same principles apply — return results fast and ranked.
[07:36] I'd also recommend limiting the number of results returned
[07:39] to ensure they're relevant.
[07:42] If you don't find any good matches, you can return an empty array.
[07:46] The system will handle displaying an empty response.
[07:50] And I encourage you to check out the Vision framework APIs
[07:54] to learn more about image processing techniques you can use in your app.
[07:59] We just scratched the surface with feature prints,
[08:01] but you can do so much more like extract text,
[08:05] scan barcodes, detect faces, and classify images, just to name a few.
[08:11] These can be incredibly useful techniques
[08:13] for extending the capabilities of your app's visual search.
[08:18] Now, how can we land people on the right screen of the app
[08:22] when they tap on a result?
[08:24] For that, we need an OpenIntent.
[08:27] When someone taps an album in the Image Search results,
[08:30] the system calls this intent with the selected entity.
[08:35] My perform method navigates to the album detail page.
[08:40] Your OpenIntent should take people straight to the content they selected.
[08:45] If you already have an OpenIntent for your entity
[08:48] from adopting App Intents to power other features,
[08:51] you can reuse it here too.
[08:54] You don't need a separate one just for Visual Intelligence.
[08:58] And it's recommended to keep this lightweight.
[09:01] This method runs as the app comes to the foreground,
[09:04] so do your navigation and save any heavy loading
[09:07] for after the view appears.
[09:11] And that's everything you need for a basic Image Search integration.
[09:15] Let's take a look at what we've built so far.
[09:19] My friend sent me this recommendation,
[09:22] let's use Visual Intelligence to start listening to it in our app.
[09:26] I'll take a screenshot, highlight to search,
[09:30] and choose our app from the available providers.
[09:35] Our query worked,
[09:36] and we were able to find the album and return it as the top result.
[09:41] It's worth mentioning that your app appears here alongside other adopting apps.
[09:47] The system decides the ordering based
[09:49] on which Image Search providers are available on the device.
[09:53] If I tap on this result, it takes me right to the album page in my app.
[09:58] That's our entity, our query, and our OpenIntent all working together.
[10:05] Now, let's bring this to more platforms.
[10:08] This year,
[10:09] Visual Intelligence is also available on iPadOS and macOS.
[10:15] The same APIs are available on these new platforms as well,
[10:19] with minimal changes needed to your app.
[10:23] Your IntentValueQuery, your entities,
[10:26] and your OpenIntent all work across iOS, iPadOS, and macOS.
[10:31] That's the same code we just wrote.
[10:35] That said,
[10:36] there are a few platform differences worth keeping in mind.
[10:40] On iOS, people often use Visual Intelligence through the camera —
[10:44] capturing physical objects like vinyl records or concert posters.
[10:50] On macOS and iPad, the primary entry point is screenshots — capturing digital media.
[10:57] Make sure your search handles both kinds of content well.
[11:01] Also keep in mind that on Mac,
[11:04] the input pixel buffer can be much larger than what you'd encounter on iPhone.
[11:09] Consider if resizing is necessary for your use case.
[11:14] Let's build our app for macOS and see how it looks.
[11:19] I'll take a screenshot of that same image,
[11:22] and with no changes to our query or entity code,
[11:26] our app's Image Search works on macOS.
[11:30] The result looks great.
[11:33] Now that we've covered the basics,
[11:35] I want to add even more capabilities to our app.
[11:39] What if we could search not only for visually similar albums,
[11:43] but also for upcoming concerts by artists of those albums?
[11:47] For that, we can use UnionValue.
[11:50] Since our app can only have one IntentValueQuery
[11:53] that accepts a SemanticContentDescriptor,
[11:56] I'll define a @UnionValue enum with a case for each entity type — album and concert.
[12:04] And since I have two entity types now, I'll need an OpenIntent for each one.
[12:12] Then I'll update my query to return this union type.
[12:16] I'll search for the top matching albums first,
[12:20] then use the artists from those albums to find nearby concerts,
[12:24] and combine them into a single results list.
[12:28] Consider if it makes sense for your app to return multiple types of results.
[12:33] And it's worth thinking about the different types of content
[12:36] your app can return beyond simply matching pixels.
[12:41] I found albums through image similarity,
[12:43] then used those artist names to surface nearby concerts,
[12:46] a completely different kind of result.
[12:50] Feel free to be creative about the type of content you return
[12:53] based on the context.
[12:56] As a final touch, if people don't find the result they're looking for immediately,
[13:01] I want to provide an easy way for them to continue the search inside the app.
[13:07] We can use the semanticContentSearch schema to do that.
[13:11] I'll create an intent conforming to the semanticContentSearch schema.
[13:15] The system provides the semanticContent property automatically.
[13:20] That's the same SemanticContentDescriptor we saw before with the pixel buffer.
[13:25] In perform, I'll navigate to an in-app search view
[13:29] with some pre-populated search results.
[13:33] Now when someone taps More results,
[13:36] they'll land in my app's full search experience.
[13:39] It's good practice to use semantic content search
[13:42] to give people a way to continue into your full search experience.
[13:47] And you can pre-populate your search view based on the input context,
[13:51] rather than starting from scratch.
[13:54] Your app can show much more than the Visual Intelligence results view —
[13:57] filters, categories, the full depth of your content.
[14:02] Take advantage of that.
[14:04] Let's see everything we've built in action.
[14:07] I'll take another screenshot of this album,
[14:10] and my app returns matching albums and concerts right in Visual Intelligence.
[14:16] And if I want to browse more,
[14:18] tapping the More results button takes me into my app's full search.
[14:23] We've talked about your app providing results to Visual Intelligence.
[14:27] But there's another side to this story.
[14:30] Your app can also receive data from Visual Intelligence
[14:32] through system store integrations.
[14:35] Providing results to Visual Intelligence
[14:37] is done through the Image Search integration,
[14:40] which is everything we've built so far.
[14:43] Other Visual Intelligence actions write data to system stores,
[14:47] which provide developers with a bridge to shared system data.
[14:51] Events can be read with EventKit, contact information with Contacts,
[14:57] and medical device readings with HealthKit.
[15:00] If your app already reads from the data stores in these frameworks,
[15:04] Visual Intelligence becomes a new source of input automatically.
[15:10] For our app, I want to know upcoming concerts people are interested in
[15:14] so we can suggest songs for them to listen to beforehand.
[15:18] So let's add an EventKit integration to access these events.
[15:23] This is my UpcomingConcertManager,
[15:26] which uses EKEventStore.
[15:30] I'll request read access to calendar, then query for upcoming events.
[15:37] For our app, I'll simply filter for events in the near future
[15:41] that match artists in my catalog.
[15:45] I'll also add a notification observer
[15:47] so new events, including ones created by Visual Intelligence,
[15:51] appear automatically.
[15:54] Now let's see the final piece.
[15:57] When I capture this social media post about an upcoming concert,
[16:01] Visual Intelligence detects the event so I can add it to my calendar.
[16:06] When I open my app,
[16:08] it's already there in Upcoming Concerts, with a suggestion to start listening.
[16:14] The same pattern applies to other system stores.
[16:18] Contacts added through Visual Intelligence,
[16:20] for example from a business card, can be accessed through CNContactStore.
[16:27] And medical device readings captured by Visual Intelligence
[16:31] from displays on blood pressure monitors,
[16:33] glucose meters or weight scales can be queried using HKHealthStore.
[16:40] If your health or fitness app reads from HealthKit,
[16:44] Visual Intelligence becomes another way for people to log data
[16:47] without manual entry.
[16:50] We've covered a lot today.
[16:52] To recap, Visual Intelligence offers two powerful integration points for your app.
[16:58] You can provide results to Visual Intelligence
[17:00] through Image Search,
[17:02] and you can receive data from Visual Intelligence
[17:04] through system store integrations.
[17:07] With Visual Intelligence now available on iOS, iPadOS, and macOS,
[17:13] your integration can reach people across their devices.
[17:17] If you want to learn more,
[17:19] check out the documentation available on the developer website.
[17:24] You can also view these related sessions to explore further capabilities
[17:28] in App Intents and the Vision framework.
[17:32] Thanks for watching.
[17:33] I can't wait to see what you build with Visual Intelligence.

## Code

### 3:21 - Define the content you want to return as an App Entity

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/297/?time=201)

```swift
// Define the content you want to return as an App Entity
  import AppIntents
  
  struct AlbumEntity: AppEntity {
      var id: String
      @Property var name: String
      @Property var artistName: String
      var coverArtData: Data
      
      var displayRepresentation: DisplayRepresentation {
          DisplayRepresentation( 
              title: "\(name)",
              subtitle: "\(artistName)",
              image: .init(data: coverArtData)
          )   
      }   
      
      static let defaultQuery = AlbumEntityQuery()
      
      static var typeDisplayRepresentation: TypeDisplayRepresentation { "Album" }
  }   
  
  struct AlbumEntityQuery: EntityQuery {
      @Dependency var catalog: AlbumCatalog
      func entities(for identifiers: [String]) async throws -> [AlbumEntity] {
          catalog.albums(for: identifiers)
      }
  }
```

### 5:39 - Adopt IntentValueQuery to return results

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/297/?time=339)

```swift
// Adopt IntentValueQuery to return visual search results
  import AppIntents
  import VisualIntelligence
  
  struct SearchHandler: IntentValueQuery {
      @Dependency var catalog: AlbumCatalog
      @Dependency var concertFinder: ConcertFinder
      
      func values(for input: SemanticContentDescriptor) async throws -> [VisualSearchResult] {
          guard let pixelBuffer = input.pixelBuffer else {
              return []
          }   
          
          let albums = try await catalog.search(matching: pixelBuffer)
          
          return albums.map { VisualSearchResult.album($0) }
      }
  }
```

### 6:24 - Build a catalog of albums with precomputed feature prints

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/297/?time=384)

```swift
// Build a catalog of albums with precomputed feature prints
  import Vision
  
  @Observable
  class AlbumCatalog {
      static let shared = AlbumCatalog()
      
      struct CatalogEntry: Sendable {
          let album: AlbumEntity
          let featurePrint: FeaturePrintObservation
      }   
      
      private(set) var entries: [CatalogEntry] = []
      
      private func generateFeaturePrint(
          for image: CGImage
      ) async throws -> FeaturePrintObservation {
          let request = GenerateImageFeaturePrintRequest()
          let result = try await request.perform(on: image)
          return result
      }
  }
```

### 6:45 - Search the catalog for albums matching the captured image

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/297/?time=405)

```swift
// Search the catalog for albums matching the captured image
  func search(matching pixelBuffer: CVReadOnlyPixelBuffer, limit: Int = 10, maxDistance: Double = 1.0) async throws ->
  [AlbumEntity] {
      var cgImage: CGImage?
      _ = pixelBuffer.withUnsafeBuffer { VTCreateCGImageFromCVPixelBuffer($0, options: nil, imageOut: &cgImage) }
      guard let cgImage else { return [] }
      
      let queryPrint = try await generateFeaturePrint(for: cgImage)
      
      return try entries.compactMap { entry -> (album: AlbumEntity, distance: Double)? in
          let distance = try queryPrint.distance(to: entry.featurePrint)
          guard distance <= maxDistance else { return nil }
          return (entry.album, distance)
      }   
      .sorted { $0.distance < $1.distance }
      .prefix(limit)
      .map { $0.album }
  }
```

### 8:27 - Create an open intent to land users on the right screen

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/297/?time=507)

```swift
// Create an open intent to land users on the right screen
  import AppIntents
  
  struct OpenAlbumIntent: OpenIntent {
      static let title: LocalizedStringResource = "Open Album"
      
      @Parameter(title: "Album")
      var target: AlbumEntity
      
      @Dependency var appState: AppState
      
      func perform() async throws -> some IntentResult {
          await appState.openAlbum(id: target.id)
          return .result()
      }
  }
```

### 12:05 - Use UnionValue to return multiple visual search result types

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/297/?time=725)

```swift
// Use UnionValue to return multiple visual search result types
  @UnionValue
  enum VisualSearchResult {
      case album(AlbumEntity)
      case concert(ConcertEntity)
  }   
  
  struct OpenConcertIntent: OpenIntent {
      static let title: LocalizedStringResource = "Open Concert"
      
      @Parameter(title: "Concert")
      var target: ConcertEntity
      
      @Dependency var appState: AppState
      
      func perform() async throws -> some IntentResult {
          await appState.openConcert(id: target.id)
          return .result()
      }
  }
```

### 12:18 - Expand the IntentValueQuery to return the UnionValue

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/297/?time=738)

```swift
// Expand the IntentValueQuery to return the UnionValue
  struct SearchHandler: IntentValueQuery {
      @Dependency var catalog: AlbumCatalog
      @Dependency var concertFinder: ConcertFinder
      
      func values(for input: SemanticContentDescriptor) async throws -> [VisualSearchResult] {
          guard let pixelBuffer = input.pixelBuffer else {
              return []
          }   
          
          let albums = try await catalog.search(matching: pixelBuffer)
          
          let artists = albums.map { $0.artistName }
          
          let concerts = await concertFinder.findNearby(byArtists: artists)

          return albums.map { VisualSearchResult.album($0) }
              + concerts.map { VisualSearchResult.concert($0) }
      }
  }
```

### 13:13 - Provide a link to in-app search

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/297/?time=793)

```swift
// Provide a link to in-app search
  @AppIntent(schema: .visualIntelligence.semanticContentSearch)
  struct SemanticContentSearchIntent: AppIntent {
      static let title: LocalizedStringResource = "Search in app"
      static let openAppWhenRun: Bool = true
      
      var semanticContent: SemanticContentDescriptor
      @Dependency var catalog: AlbumCatalog
      @Dependency var concertFinder: ConcertFinder
      @Dependency var appState: AppState
      
      func perform() async throws -> some IntentResult {
          guard let pixelBuffer = semanticContent.pixelBuffer else { return .result() }
          let albums = try await catalog.search(matching: pixelBuffer)
          let artists = albums.map { $0.artistName }
          let concerts = await concertFinder.findNearby(byArtists: artists)
          await appState.openSearch(albums: albums, concerts: concerts)
          return .result()
      }   
  }
```

### 15:24 - Request calendar access and fetch upcoming concerts

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/297/?time=924)

```swift
// Request calendar access and fetch upcoming concerts
  import EventKit
  
  @Observable
  class UpcomingConcertManager {
      private let eventStore = EKEventStore()
      var upcomingConcerts: [EKEvent] = []
      var authorizationStatus: EKAuthorizationStatus = .notDetermined
      
      func requestAccessAndFetch() async throws {
          let granted = try await eventStore.requestFullAccessToEvents()
          guard granted else {
              authorizationStatus = .denied
              return
          }   
          authorizationStatus = .fullAccess
          await fetchUpcomingConcerts()

          // ...
      }
  }
```

### 15:42 - Filter for upcoming events that match known artists in our catalog

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/297/?time=942)

```swift
// Filter for upcoming events that match known artists in our catalog
  class UpcomingConcertManager {
      func fetchUpcomingConcerts() async {
          let predicate = eventStore.predicateForEvents(
              withStart: .now,
              end: .now.addingTimeInterval(90 * 24 * 60 * 60),
              calendars: nil
          )   
          
          let events = eventStore.events(matching: predicate)
          
          upcomingConcerts = events.filter { event in
              AlbumCatalog.shared.entries.contains { entry in
                  event.title?.localizedCaseInsensitiveContains(entry.album.artistName) == true
              }
          }
      }
  }
```

### 15:44 - Observe newly created events

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/297/?time=944)

```swift
// Observe newly created events
  @Observable
  class UpcomingConcertManager {
      // ...

      func requestAccessAndFetch() async throws {
          // ...

          for await _ in NotificationCenter.default
              .notifications(
                  named: .EKEventStoreChanged
              ) {
              await fetchUpcomingConcerts()
          }
      }
  }
```

<!-- CODEX_ANALYSIS_START -->
## Codex Analysis

## Purpose and Audience

This video is for app teams that want their content to appear inside Apple’s Visual Intelligence experience and want captured visual context to become useful in their app. The sample is a music discovery app, but the patterns apply to shopping, media, travel, education, productivity, events, health, and any app with visually identifiable content.

The core purpose is to show two integration paths: providing app results to Visual Intelligence through Image Search, and receiving Visual Intelligence-created data through system stores such as Calendar, Contacts, and Health.

## Technologies and APIs

The main technologies are `AppIntents`, `VisualIntelligence`, `Vision`, `VideoToolbox`, `EventKit`, `Contacts`, and `HealthKit`.

The Image Search path is built around `AppEntity`, `EntityQuery`, `DisplayRepresentation`, `IntentValueQuery`, `SemanticContentDescriptor`, and `OpenIntent`. The app models searchable content as entities, receives visual input through `SemanticContentDescriptor.pixelBuffer`, returns ranked app results, and opens the selected result with an intent.

The Vision example uses `GenerateImageFeaturePrintRequest` and `FeaturePrintObservation` to compare image similarity. The code converts the Visual Intelligence pixel buffer into a `CGImage` with `VTCreateCGImageFromCVPixelBuffer`, generates a query feature print, compares it against precomputed catalog feature prints, filters by maximum distance, sorts by similarity, and limits the result count.

For richer result sets, the video introduces `@UnionValue`, allowing one visual query to return multiple entity types, such as albums and concerts. For deeper continuation, the `semanticContentSearch` App Intent schema lets users move from Visual Intelligence into the app’s full search experience.

## Developer Experience Impact

The integration is intentionally aligned with existing App Intents work. If an app already defines entities and open intents for Siri, Shortcuts, Spotlight-like flows, or other system features, much of that investment can be reused for Visual Intelligence.

The code path is modular: entity definition handles presentation, query implementation handles matching, `OpenIntent` handles navigation, and system store integrations handle incoming data. This separation makes the feature reviewable and testable.

The sample also shows clear performance guidance. Precompute expensive image feature prints, keep query-time work small, return a focused ranked list, and let the app handle heavier loading after foregrounding. That makes the integration more practical for real apps instead of treating Visual Intelligence as a one-off demo surface.

## User Experience or Product Impact

For users, the feature reduces the distance between seeing something and acting on it. A screenshot or camera capture can lead directly to an album, concert, product, document, recipe, venue, or other app-specific object.

The strongest product impact is contextual discovery. The app does not need to return only literal visual matches; it can infer related content. In the sample, matching album artwork leads to both the album and nearby concerts by the artist. That turns Visual Intelligence from image lookup into an intent-driven entry point for product journeys.

The system store side is also important. If Visual Intelligence adds a calendar event, contact, or health reading, apps that already observe those stores can react automatically. This creates a low-friction capture flow where users do not have to manually re-enter information inside each app.

## Code Review and Adoption Guidance

Review entity definitions first. `DisplayRepresentation` should use concise identifying text, useful subtitles, and appropriately sized thumbnails. The video notes that result cards have limited text space, so titles and subtitles should prioritize recognition over marketing copy.

Review query performance carefully. The `values(for:)` implementation should handle missing `pixelBuffer`, avoid blocking the foreground path, cap results, rank by relevance, and return an empty array when confidence is low. The sample’s `maxDistance` and `limit` parameters are exactly the kind of knobs teams should tune with real data.

Review `OpenIntent` as navigation glue, not a loading pipeline. It should route users to the selected object quickly and defer expensive network or database work until the destination screen appears.

For multiple result types, use `@UnionValue` deliberately. Mixing result types is valuable when the relationship is obvious and useful, but it can become noisy if the app returns loosely related objects just to fill the sheet.

For system store integrations, review authorization states, entitlement requirements, privacy copy, change observation, and failure handling. Calendar, Contacts, and Health data all require careful permission and user-trust handling.

## App Integration Ideas

A commerce app could match product packaging, ads, or screenshots to products, accessories, reviews, and local availability.

A media app could match posters, album art, screenshots, or trailers to movies, albums, playlists, episodes, cast pages, or live events.

A travel app could match landmarks, tickets, maps, or social posts to saved trips, guides, nearby reservations, and calendar events.

An education app could match textbook pages, diagrams, or handwritten notes to lessons, exercises, flashcards, or tutoring flows.

A health app could read HealthKit data created from Visual Intelligence captures of supported device displays, then show trends or reminders without manual entry.

A CRM or contacts app could observe `CNContactStore` changes after Visual Intelligence captures a business card, then enrich or route the new contact inside the app.

## Risks and Migration Notes

Availability is tied to the newer Visual Intelligence platform support described in the video, including iOS 26, iPadOS, and macOS. Apps still need fallback behavior on unsupported OS versions.

Image input differs by platform. iPhone use may involve real-world camera captures, while iPad and Mac are more screenshot-oriented. Matching logic should be tested against both physical-object photos and digital images.

Mac screenshots can produce much larger pixel buffers, so resizing may be necessary before feature extraction to avoid slow queries or excessive memory use.

Visual similarity can produce false positives. Teams should tune thresholds, rank results carefully, and avoid returning low-confidence matches just because some distance value exists.

Local feature-print catalogs need an update strategy. If the catalog changes frequently, precomputation, caching, storage, invalidation, and background refresh become part of the feature’s correctness.

System store integrations introduce privacy and permission risk. Calendar, Contacts, and HealthKit data should be requested only when clearly useful, observed responsibly, and handled according to platform rules.

## Actionable Takeaways

Model searchable content as `AppEntity` with strong `DisplayRepresentation`.

Implement one `IntentValueQuery` for `SemanticContentDescriptor` and make it fast, ranked, and confidence-aware.

Use Vision feature prints for on-device visual similarity when the content set is suitable for local matching.

Precompute catalog features instead of doing all image processing at query time.

Use `OpenIntent` to deep link directly to selected content, keeping the intent lightweight.

Use `@UnionValue` when one visual input should produce multiple useful result types.

Add a `semanticContentSearch` intent so users can continue into the app’s full search experience.

Observe relevant system stores, such as EventKit, Contacts, or HealthKit, when Visual Intelligence-created data should appear automatically in the app.
<!-- CODEX_ANALYSIS_END -->
