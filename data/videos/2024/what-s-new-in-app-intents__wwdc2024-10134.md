---
source_url: "https://developer.apple.com/videos/play/wwdc2024/10134/"
video_id: "wwdc2024-10134"
title: "What’s new in App Intents"
year: 2024
fetched_at: "2026-06-17T15:19:52+00:00"
---

# What’s new in App Intents

## Title

What’s new in App Intents

## Description

Learn about improvements and all-new features with App Intents, and discover how this framework can help you expose your app's functionality to Siri, Spotlight, Shortcuts, and more. We'll show you how to make your entities more meaningful to the platform with the Transferable API, File Representations, new IntentFile APIs, and Spotlight Indexing, opening up powerful functionality in Siri and the Shortcuts app. Empower your intents to take people deep into your app with URL Representable Entities. Explore new techniques to model your entities and intents with new APIs for error handling and union values.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2024/10134/4/E85B53EC-BD7E-4A59-BCB5-4CECA88B76DE/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 76 | [Open](https://developer.apple.com/videos/play/wwdc2024/10134/?time=0) |
| 1:16 | Spotlight integration | 76 | 300 | [Open](https://developer.apple.com/videos/play/wwdc2024/10134/?time=76) |
| 5:00 | Entities and files | 300 | 701 | [Open](https://developer.apple.com/videos/play/wwdc2024/10134/?time=300) |
| 11:41 | Universal links | 701 | 864 | [Open](https://developer.apple.com/videos/play/wwdc2024/10134/?time=701) |
| 14:24 | Developer improvements | 864 | 1076 | [Open](https://developer.apple.com/videos/play/wwdc2024/10134/?time=864) |

## Resources

- [Accelerating app interactions with App Intents](https://developer.apple.com/documentation/AppIntents/AcceleratingAppInteractionsWithAppIntents)
- [Forum: Machine Learning and AI](https://developer.apple.com/forums/topics/machine-learning-and-ai?cid=vf-a-0010)
- [App Intents](https://developer.apple.com/documentation/AppIntents)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10134/4/E85B53EC-BD7E-4A59-BCB5-4CECA88B76DE/downloads/wwdc2024-10134_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10134/4/E85B53EC-BD7E-4A59-BCB5-4CECA88B76DE/downloads/wwdc2024-10134_sd.mp4?dl=1)

## Related Video Links

- **WWDC24**: [Bring your app to Siri](https://developer.apple.com/videos/play/wwdc2024/10133)
- **WWDC24**: [Bring your app’s core features to users with App Intents](https://developer.apple.com/videos/play/wwdc2024/10210)
- **WWDC24**: [Design App Intents for system experiences](https://developer.apple.com/videos/play/wwdc2024/10176)
- **WWDC24**: [Explore machine learning on Apple platforms](https://developer.apple.com/videos/play/wwdc2024/10223)
- **WWDC23**: [Explore enhancements to App Intents](https://developer.apple.com/videos/play/wwdc2023/10103)
- **WWDC22**: [Meet Transferable](https://developer.apple.com/videos/play/wwdc2022/10062)
- **WWDC21**: [Showcase app data in Spotlight](https://developer.apple.com/videos/play/wwdc2021/10098)

## Summary

Not available on page

## Transcript

[00:07] Hi, my name is Kenny and I’m an engineer on the App Intents team.
[00:11] App Intents has enabled you to bring amazing experiences to your apps
[00:14] with Shortcuts, Spotlight, Widgets
[00:18] and many other features including the Action Button
[00:20] and the new Apple Pencil squeeze.
[00:23] And this year, App Intents is core to building experiences
[00:26] for Apple Intelligence and for Controls.
[00:30] And the App Intents framework is providing new ways
[00:32] to help the system understand and use your app entities
[00:35] and making AppIntents even easier to use.
[00:39] We have a lot to cover today, so let's dive in.
[00:42] We’ll cover how you can index your app entities to Spotlight,
[00:45] providing Siri with a rich understanding of your content.
[00:49] Being able to convert your app entities to specific types of content
[00:52] or directly expose your documents as app entities.
[00:56] Exposing your App Intent types as universal links
[00:59] so the device can take you right to where you need to be in your app.
[01:04] And some developer experience improvements
[01:06] to make it even easier to work with App Intents.
[01:09] If you’re new to App Intents I’d recommend checking out the
[01:11] "Bring your app's core features to users with App Intents" video first.
[01:16] Spotlight is a great place to find content that is relevant to you.
[01:20] Spotlight knows the apps I use frequently and offers them as suggestions.
[01:25] And based on those apps it offers quick access to common actions
[01:30] It might also show the current weather conditions or recent search results.
[01:35] Spotlight also has powerful search functionality
[01:38] to help you find what you are looking for, like quickly finding a specific Note.
[01:44] Or App Shortcuts in Top Hits,
[01:46] which enable you to easily expose useful features of your App through AppIntents.
[01:51] This year we’re adding new APIs
[01:53] that allow you to index your app entities in Spotlight,
[01:55] bringing it’s new, powerful semantic search to app entities.
[01:59] Lets start with the new IndexedEntity protocol.
[02:02] CSSearchableIndex allows you to index information about your app
[02:06] to Spotlight using CSSearchableItem.
[02:08] Any CSSearchableItem has an attribute set to extend the information you provide.
[02:14] The new IndexedEntity
[02:16] provides an easy way to index your app entities to CSSearchableIndex,
[02:20] while still giving you the ability to customize the attribute set.
[02:23] This allows your entities to show in Spotlight search results
[02:26] and helps Siri understand and find them.
[02:29] My family and I love hiking,
[02:31] so I’ve been working on an app to keep track of the trails we like.
[02:34] It would be great if I could search for a trail in Spotlight
[02:37] without having to even open my app.
[02:39] To do this, I’m going to add support for IndexedEntity to my TrailEntity.
[02:44] First, I’ll add conformance to the new IndexedEntity protocol to my TrailEntity.
[02:50] Then in my app’s init method
[02:52] I’ll index all the Trail entities from my data manager
[02:54] by calling indexAppEntities on CSSearchableIndex.
[02:59] And that’s it. I’m now donating my TrailEntity content to Spotlight.
[03:03] Lets see it in action.
[03:05] First, I'll launch my app
[03:07] so my new entity indexing code has a chance to run.
[03:11] Now I'll search for one of my trails in Spotlight.
[03:14] We can see that my trail content is showing up as a search result.
[03:19] And because I have an OpenTrailIntent that accepts our TrailEntity as a parameter,
[03:23] I can tap on the result to go straight to it in the app.
[03:26] We’ll talk more about this later
[03:29] The default implementation of IndexedEntity
[03:31] only uses the DisplayRepresentation to populate the attribute set,
[03:35] but the attribute set allows you to specify
[03:37] all kinds of information that could be useful to Spotlight
[03:39] like location information or keywords.
[03:42] I’ll provide some more information to Spotlight
[03:44] by implementing attributeSet myself.
[03:47] First I’ll provide an implementation of attributeSet on my TrailEntity.
[03:52] I’ll customize the attributeSet
[03:54] to include some properties that might be relevant to my entity,
[03:57] like the city and state from the location of my trail.
[04:02] And setting the keywords to the activities the trail supports.
[04:06] Providing more information to Spotlight
[04:08] can help search and understanding return even more relevant results.
[04:12] And if your application is already indexing content in Spotlight
[04:14] via the CSSearchableItem API,
[04:17] you can use the new associateAppEntity method
[04:19] to associate an AppEntity with your searchable item before you index it.
[04:24] This allows the new semantic search to find information about your AppEntity.
[04:30] You can also set a priority with any of the IndexedEntity indexing APIs.
[04:34] The larger the value, the more important the item.
[04:36] For example, you could use this to give a favorite item
[04:39] a higher priority than a non favorite.
[04:43] On it's own, CSSearchableItem provides powerful search
[04:46] but it can’t take action on the content.
[04:49] By indexing your app entities,
[04:50] you can take advantage of your existing work on the entity
[04:53] and you will be able to help Siri find your entities and take action with them,
[04:57] like finding an email with your flight details and forwarding it to a friend
[05:01] Now let’s talk about how you can make entities meaningful to the device.
[05:05] An AppEntity allows you to define
[05:07] and expose concepts from your app like a Trail.
[05:11] But other apps can’t understand these concepts.
[05:13] Instead, I could represent my entity in a standardized format
[05:17] that any app can understand, like a PDF.
[05:20] And use Uniform Type Identifiers to label the file or data with a type.
[05:26] And there’s already an API available to help us do this.
[05:29] Transferable is a declarative way to describe how your models can be serialized
[05:33] and deserialized for sharing and data transfer.
[05:36] And now you can make your app entities Transferable.
[05:40] For example, you could use Transferable to convert and export your AppEntity
[05:44] as a PDF,
[05:46] an image,
[05:48] and rich text.
[05:49] With Transferable, Siri and Shortcuts can convert your AppEntity
[05:52] and pass the new value to other AppIntents.
[05:56] This could allow your content to be passed to Mail as an attachment,
[06:00] or converted to an image and imported into the Photo library.
[06:04] My trails app allows me to track activities I’ve completed
[06:07] and represents them as an Activity Statistic Summary entity.
[06:11] I’d like to make it meaningful to other apps
[06:13] so I’ll add support for Transferable.
[06:16] I’ll extend my entity with Transferable.
[06:19] And implement a static transferRepresentation method.
[06:23] I already have a method to convert Activity Summary to rich text,
[06:26] so I’ll add a DataRepresentation,
[06:29] and specify RTF, or rich text, as the exportedContentType.
[06:36] I also have a method to export my summary as a PNG file,
[06:39] so I’ll also add a FileRepresentation exported as a PNG.
[06:44] The order that your transferable representations are defined is important.
[06:48] Provide them from highest fidelity to the lowest.
[06:51] For example, my type’s private Codable representation is first,
[06:55] followed by more lossy formats like rich text and then plain text.
[07:00] Let’s see this in action in Shortcuts.
[07:02] I already have a Shortcut that takes the output of my Summarize Activities action
[07:06] and appends the Calories Burned property to my Activity Log note.
[07:11] Now that I’ve implemented Transferable,
[07:13] lets see what happens if I change the output to be the entity itself.
[07:17] After running the Shortcut, you can see that it converted the result
[07:20] of Summarize Activities to text and appended that to the note.
[07:26] And if I change the type to Image
[07:29] and run the Shortcut again,
[07:31] we can see that it used my PNG representation instead.
[07:35] Look at that, I think I have a future on our design team.
[07:38] At this time there are some limitations
[07:40] to how you can use the Transferable API in combination with AppEntity,
[07:44] because Xcode needs to understand your Transferable representation
[07:48] at compile time.
[07:50] And will provide feedback if it is unable to do so.
[07:53] Additionally, ProxyRepresentation can only be used if it references
[07:57] properties of your AppEntity with the @Property attribute.
[08:00] So in this example
[08:02] I can use the name property because it has an @Property attribute.
[08:06] But not description, because it does not have the attribute.
[08:11] If you want to learn more about Transferable,
[08:13] I highly recommend Julia’s amazing “Meet Transferable” talk from WWDC22.
[08:19] Now let’s talk about how to access content with improvements to IntentFile.
[08:24] We discussed how to convert an Entity to various content types with Transferable.
[08:28] Lets see how this works on the receiving side.
[08:30] Earlier, I showed appending my Activity Summary to a note.
[08:34] When an AppIntent like AppendToNote receives an IntentFile parameter,
[08:37] it can check what content types are available
[08:39] and request whichever types it needs.
[08:41] When it does this, App Intents will use the Transferable representation
[08:45] to convert the Entity into the requested content type.
[08:49] Here’s an example of what the AppendToNote might look like.
[08:52] Notice the attachment parameter
[08:53] declares what types of content it supports.
[08:56] This allows Siri and Shortcuts
[08:57] to automatically convert content when possible.
[09:01] To access the content of the IntentFile
[09:03] you can use one of the new APIs for extracting content.
[09:06] You can check what type of content the IntentFile represents.
[09:10] And get access to the URL to do conversion.
[09:14] Before we move on, let’s talk about one more way to represent your content.
[09:18] The FileEntity API is great for document based apps or apps that manage files.
[09:24] We discussed how Transferable allows you
[09:26] to convert your AppEntity to a file or data,
[09:28] which works great for cases where the Entity is representing
[09:31] an object from your database or server.
[09:34] What if your entity is itself a file,
[09:36] like a text document or an image?
[09:38] In these cases, the file is the canonical version of the entity.
[09:42] I have PhotoEntity in another app.
[09:44] The PhotoEntity represents an image file on disk.
[09:48] While my app can understand and use the Entity in my AppIntents,
[09:52] like my SetFavoritePhoto intent,
[09:54] other apps can’t understand my entity or use it in their AppIntents.
[09:58] But as we just discussed, other apps can understand files
[10:01] and access them through IntentFile.
[10:05] By using FileEntity, Siri and Shortcuts can facilitate
[10:08] secure access to your file in other apps,
[10:11] allowing them to directly access the file.
[10:14] For example, a RotateImageIntent in another app
[10:17] could securely access the file backing my PhotoEntity and rotate it in place.
[10:24] Here’s an example of how you would implement FileEntity.
[10:27] It works like any other AppEntity
[10:29] with the additional requirement that you provide a list of supported content types.
[10:35] And that the ID be a FileEntityIdentifier.
[10:40] FileEntityIdentifier can be created with a URL,
[10:43] or if the file doesn’t exist yet as a draft identifier.
[10:46] The FileEntityIdentifier uses the URL’s bookmark data,
[10:50] so if the file is moved or renamed the entity will still be valid.
[10:55] My app displays my PhotoEntity items in a grid.
[10:58] I just noticed that the most recent two items I added,
[11:01] showing at the bottom of the grid, are oriented incorrectly.
[11:04] I'll fix that with a Shortcut.
[11:06] I'll run a query on my photo entities,
[11:08] filtering on images with a date added of today,
[11:12] and then use the built in Shortcuts rotation action
[11:15] to apply a 90 degree rotation to the result of the query.
[11:19] When I run the shortcut, it was able to rotate the images files in my app.
[11:23] If I go back to the app,
[11:24] we see that the file changes were detected and the UI updated.
[11:29] These new APIs are powerful
[11:30] because they let your entities have meaning to other apps
[11:33] and let other apps’ entities have meaning to yours,
[11:36] opening up new possibilities with Siri and Shortcuts.
[11:41] Next, lets talk about universal links
[11:44] and how you can represent them with your App Intent types.
[11:47] Universal Links help people access your content,
[11:49] whether or not they have your app installed.
[11:52] My Trails app already has support for a universal link to open a specific trail.
[11:57] Here’s an example URL that links to the details for a specific trail.
[12:01] The 1 indicates the identifier of the trail to be opened.
[12:06] You can now express your AppEntity,
[12:08] AppEnum and AppIntent’s as having a URLRepresentation.
[12:12] This will allow Siri and Shortcuts to treat them
[12:14] like they are a link to specific content,
[12:17] allowing actions to open the URL or making them sharable.
[12:21] I want to be able to deep link to a specific Trail from Shortcuts,
[12:24] so I’ll extend my TrailEntity and add support for URLRepresentableEntity.
[12:30] I’ll provide a static URLRepresentation using my universal link as the template.
[12:36] Notice that I'm using the entity’s identifier as a interpolated value.
[12:40] You can use an entity’s ID or any of it’s properties with the @Property attribute
[12:45] as interpolations in the URL string.
[12:49] Now that TrailEntity supports URLRepresentableEntity,
[12:52] lets look how I can use this with the new URLRepresentableIntent.
[12:57] I’ll create an OpenTrailIntent conforming to OpenIntent that targets TrailEntity.
[13:04] And I’ll also add conformance to URLRepresentableIntent.
[13:09] And that’s it. I don’t even have to implement a perform.
[13:12] App Intents will take care of invoking my existing URL handling code.
[13:16] Let’s see what happens when I use this App Intent from Shortcuts.
[13:20] My daughter and I love biking, so I have a Shortcut that finds trails near a region
[13:24] and picks a random one for us to go ride.
[13:27] But all it does right now is show the name of the trail.
[13:30] It would be even better if it could take me right to the Trail in my app,
[13:34] so let's add our OpenTrailIntent.
[13:37] I'll add my Open Trail action to replace my Show Result action.
[13:42] Now when I run the shortcut, the URL representation for the TrailEntity is used
[13:47] to deep link right to the trail details.
[13:50] Another way you can use URLs with App Intents
[13:52] is by returning the new OpenURLIntent from your perform.
[13:56] When your AppIntent is performed by Siri and Shortcuts
[13:59] they can open the provided URL to link to relevant content.
[14:03] Or if I had a “CreateTrail” AppIntent,
[14:05] I could initialize an OpenURLIntent with a newly created TrailEntity
[14:09] allowing Shortcuts to open the app
[14:11] and navigate directly to the newly created Trail.
[14:15] Adopting URLRepresentable makes it easy to provide universal links
[14:18] for your AppIntent types, reusing your existing URL handling code
[14:22] and helping people access your content.
[14:24] This year, we’re also bringing some improvements to the developer experience,
[14:28] making it easier to create AppIntents.
[14:31] We’ll talk about a new type of parameter,
[14:33] as well as some improvements to how you can define and reuse your AppIntents.
[14:38] First up, UnionValue.
[14:40] Sometimes you have a parameter or a property
[14:43] that can be represented by one of a set of types.
[14:46] My Buy Day Pass AppIntent accepts a TrailEntity,
[14:49] but I would like to have an option to buy a day pass for either a single trail
[14:53] or for an entire park.
[14:55] I’ll use the new UnionValue macro to do this.
[14:59] First, I’ll create an enumeration and define my two purchase options.
[15:02] One taking a ParkEntity
[15:05] and the other taking a TrailEntity.
[15:09] And add the new UnionValue macro to my enumeration.
[15:14] Now I can update my parameter to use my new Day Pass Type enumeration.
[15:20] And in my perform method I can use a switch on the passType parameter,
[15:24] just like any other enumeration.
[15:27] It’s important to note that each case in the enumeration
[15:30] must have exactly one associated value.
[15:34] A case with no associated value is not valid.
[15:38] And each associated value must be distinct.
[15:41] For example, I already have a case with a TrailEntity, so I cannot add another.
[15:46] Use UnionValue when you have some existing types and you want to take one of them.
[15:50] You could think of this as an “or” parameter.
[15:54] If you’ve used AppIntents before you might have noticed
[15:57] that some of my AppIntent examples were missing a title
[15:59] in their @Parameter attributes.
[16:02] When building with Xcode 16.0 you no longer have to provide a title
[16:06] for your AppEntity Properties or AppIntent Parameters.
[16:10] So my SuggestedTrails intent can be condensed from this,
[16:14] to this.
[16:16] Xcode will intelligently generate a title string for you
[16:19] based on the name of the struct’s property.
[16:21] But in the case of TrailCollection,
[16:24] I want the title to display as “Featured Collection”.
[16:28] So I’ll manually specify a title, just like before.
[16:32] And last but not least,
[16:34] we’ve improved how you can use AppIntents in frameworks.
[16:37] Before, all your App Intent types had to be in the same module.
[16:40] You couldn’t have an AppIntent in your app
[16:43] use an AppEntity defined in one of your frameworks.
[16:46] The AppIntent had to be in the framework too.
[16:49] In Xcode 16,
[16:51] that limitation is gone allowing you to define app entities in a framework
[16:55] and reference them in your app and extension targets.
[16:59] Only frameworks are supported at this time.
[17:01] Libraries outside of a framework are not.
[17:05] These are just some of the great new features and improvements to AppIntents.
[17:09] To dive deeper, check out the AppIntents documentation.
[17:13] Turn off 2x speed for a moment and let's wrap this up.
[17:16] Index your app entities in Spotlight,
[17:18] helping Siri find and understand things it never could before.
[17:21] Provide meaningful representations of your app entities,
[17:24] allowing other apps to understand your content.
[17:27] Try out URLRepresentable and our new developer improvements
[17:30] and let us know what you think.
[17:32] And AppIntents is powering many other features across the device.
[17:36] I recommend you checkout these other great videos
[17:38] to see some of the other exciting features using AppIntents.
[17:44] We can’t wait to see how you intents-ify your apps.
[17:47] Thanks for watching.

## Code

Not available on page

<!-- CODEX_ANALYSIS_START -->
## Codex Analysis

## Purpose and Audience

- This video is for iOS, iPadOS, macOS, and cross-platform Apple developers who already expose app features through App Intents or plan to support Siri, Spotlight, Shortcuts, Controls, Action Button, Apple Pencil squeeze, and Apple Intelligence experiences.
- The core purpose is to show how app-specific concepts, such as trails, photos, documents, summaries, or records, can become understandable and actionable system-wide.
- The markdown’s Summary and Code sections are unavailable, so the practical analysis comes from the title, description, chapters, and transcript-described code patterns.

## Technologies and APIs

- `AppIntents` remains the central framework, with emphasis on `AppEntity`, `AppIntent`, `AppEnum`, `OpenIntent`, and entity queries.
- `IndexedEntity` lets app entities be indexed into Spotlight through `CSSearchableIndex`, enabling search results and stronger Siri understanding.
- `CSSearchableItem`, `CSSearchableAttributeSet`, `associateAppEntity`, and indexing priority support richer Spotlight metadata and ranking.
- `Transferable`, `DataRepresentation`, `FileRepresentation`, and Uniform Type Identifiers let app entities convert into standard formats like PDF, PNG, RTF, image, or text.
- `IntentFile` improvements help receiving intents inspect available content types and access file URLs for conversion or processing.
- `FileEntity` and `FileEntityIdentifier` represent file-backed entities, using bookmark-backed URLs so files can move or be renamed.
- `URLRepresentableEntity`, `URLRepresentableIntent`, and `OpenURLIntent` connect App Intents to universal links and deep links.
- `UnionValue` allows intent parameters to accept one of several distinct entity types, such as a park or a trail.
- Xcode 16 improves App Intents ergonomics with inferred parameter/property titles and looser framework-module restrictions.

## Developer Experience Impact

- App entity indexing becomes simpler because developers can conform entities to `IndexedEntity` and call `indexAppEntities` instead of manually constructing every Spotlight item.
- Existing Spotlight integrations can be upgraded incrementally by associating `AppEntity` values with existing `CSSearchableItem` records.
- Transferable support reduces glue code between App Intents, Shortcuts, drag/share-style workflows, and other apps because conversions are declared once on the model.
- URL representability lets developers reuse existing universal-link handling instead of duplicating navigation logic in every `perform` implementation.
- `UnionValue` makes multi-type parameters cleaner than creating parallel intents or overloading app-specific selector enums.
- Inferred titles and framework support reduce boilerplate and make it easier to share entity definitions across app and extension targets.

## User Experience or Product Impact

- Users can find app content directly in Spotlight and open the right in-app destination without first launching and navigating the app.
- Siri and Apple Intelligence gain more structured knowledge about app content, which can improve natural-language discovery and task execution.
- Shortcuts can pass app entities into other actions as files, images, text, or rich text, making automation flows more useful.
- File-backed entities allow secure cross-app workflows, such as rotating or editing files owned by another app, while preserving the app’s canonical data.
- Universal-link support makes entities and intents shareable, openable, and easier to route across Siri, Shortcuts, Spotlight, and the app itself.
- Product teams can expose more “core object” workflows: open a record, summarize content, convert it, attach it, share it, or modify it through automation.

## Code Review and Adoption Guidance

- Confirm every `IndexedEntity` has a meaningful `DisplayRepresentation`; then add custom `attributeSet` metadata for searchable fields such as location, keywords, dates, tags, or status.
- Review indexing timing carefully. Indexing all entities in app initialization is simple, but large datasets should use incremental indexing, deletion handling, and background-safe updates.
- When adopting `Transferable`, order representations from highest fidelity to lowest fidelity and verify that Xcode can statically understand the representation.
- For `ProxyRepresentation`, ensure referenced properties are marked with `@Property`; otherwise the App Intents compiler will reject the representation.
- Use `FileEntity` only when the file is the canonical entity. For database or server-backed records, prefer `Transferable` representations.
- For URL-representable entities, review universal-link templates, interpolation values, and routing behavior so generated URLs are stable and privacy-safe.
- For `UnionValue`, verify each enum case has exactly one associated value and that each associated value type is distinct.
- Keep manually supplied parameter titles where product language matters; rely on Xcode 16 inference only where property names produce clear user-facing labels.

## App Integration Ideas

- A notes app could index notes as `IndexedEntity`, expose rich metadata, and allow Siri to find, summarize, append to, or share specific notes.
- A fitness app could make workout summaries `Transferable` as text, RTF, image, and PDF so Shortcuts can log, email, save, or post them.
- A photo or drawing app could expose image files as `FileEntity` so other apps and Shortcuts actions can edit files directly.
- A project management app could make tasks, projects, and milestones URL-representable so automations can open exact records after creation or search.
- A travel app could index trips, reservations, and documents in Spotlight, then use intents to open, forward, export, or attach them.
- A commerce or ticketing app could use `UnionValue` for parameters that accept either a venue, event, ticket, pass, or account entity.

## Risks and Migration Notes

- Spotlight indexing can expose sensitive metadata if attribute sets include private content; review what is indexed and whether items should be searchable.
- Poor indexing hygiene can create stale results, duplicate entities, or incorrect deep links if entities are renamed, deleted, or merged.
- Transferable conversions may be lossy; users may receive plain text where rich formatting or structured data was expected if representation order is wrong.
- File-backed workflows require careful coordination with sandboxing, security-scoped access, file coordination, and external edits.
- Universal-link templates must remain backward-compatible because Shortcuts, Spotlight results, shared links, and Siri flows may store them.
- Framework support improves modularity in Xcode 16, but only frameworks are supported; non-framework libraries still have limitations.
- These APIs are tied to newer OS and Xcode capabilities, so apps with older deployment targets need availability checks and fallback behavior.

## Actionable Takeaways

- Identify your app’s core entities and decide which should be searchable, transferable, file-backed, URL-addressable, or accepted as flexible union parameters.
- Add `IndexedEntity` to high-value entities and enrich `attributeSet` beyond the default display representation.
- Adopt `Transferable` for entities users naturally share, export, attach, or convert.
- Use `IntentFile` support in receiving intents so your app can accept converted content from other apps and Shortcuts.
- Use `FileEntity` for document or media apps where the file itself is the source of truth.
- Add `URLRepresentableEntity` and `URLRepresentableIntent` where universal links already exist, especially for open-detail workflows.
- Use `UnionValue` for intent parameters that naturally accept one of several entity types.
- During review, test each intent in Shortcuts, Spotlight, Siri, and deep-link entry points, not only inside the app.
<!-- CODEX_ANALYSIS_END -->
