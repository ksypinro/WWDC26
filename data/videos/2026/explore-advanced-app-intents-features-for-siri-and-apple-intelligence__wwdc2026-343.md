---
source_url: "https://developer.apple.com/videos/play/wwdc2026/343/"
video_id: "wwdc2026-343"
title: "Explore advanced App Intents features for Siri and Apple Intelligence"
year: 2026
fetched_at: "2026-06-17T15:19:52+00:00"
---

# Explore advanced App Intents features for Siri and Apple Intelligence

## Title

Explore advanced App Intents features for Siri and Apple Intelligence

## Description

Polish how your app works with Siri using advanced App Intents APIs. Learn techniques that let people accomplish more with just their voice, help Apple Intelligence find your content, and provide context for on-screen awareness so Siri understands what's happening in your app.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/343/4/00190d1d-55b6-4eb2-9ee3-e09f3d8d1c7d/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 119 | [Open](https://developer.apple.com/videos/play/wwdc2026/343/?time=0) |
| 1:59 | Customize how Siri responds | 119 | 260 | [Open](https://developer.apple.com/videos/play/wwdc2026/343/?time=119) |
| 4:20 | Visual responses | 260 | 382 | [Open](https://developer.apple.com/videos/play/wwdc2026/343/?time=260) |
| 6:22 | Interaction donations | 382 | 586 | [Open](https://developer.apple.com/videos/play/wwdc2026/343/?time=382) |
| 9:46 | Confirmations and entity ownership | 586 | 719 | [Open](https://developer.apple.com/videos/play/wwdc2026/343/?time=586) |
| 11:59 | Semantic index with IndexedEntity | 719 | 812 | [Open](https://developer.apple.com/videos/play/wwdc2026/343/?time=719) |
| 13:32 | Structured search with IntentValueQuery | 812 | 927 | [Open](https://developer.apple.com/videos/play/wwdc2026/343/?time=812) |
| 15:27 | In-app search | 927 | 982 | [Open](https://developer.apple.com/videos/play/wwdc2026/343/?time=927) |
| 16:22 | Onscreen awareness | 982 | 1251 | [Open](https://developer.apple.com/videos/play/wwdc2026/343/?time=982) |
| 20:51 | Leverage existing integrations | 1251 | 1410 | [Open](https://developer.apple.com/videos/play/wwdc2026/343/?time=1251) |
| 23:30 | Next steps | 1410 | 1448 | [Open](https://developer.apple.com/videos/play/wwdc2026/343/?time=1410) |

## Resources

- [App Intents Testing](https://developer.apple.com/documentation/AppIntentsTesting)
- [Donating your app’s data and actions to the system](https://developer.apple.com/documentation/AppIntents/donating-your-apps-data-and-actions-to-the-system)
- [Donations and discovery](https://developer.apple.com/documentation/AppIntents/donations-and-discovery)
- [Making app entities available in Spotlight](https://developer.apple.com/documentation/AppIntents/making-app-entities-available-in-spotlight)
- [Making actions and content discoverable by Apple Intelligence](https://developer.apple.com/documentation/AppIntents/making-actions-and-content-discoverable-by-apple-intelligence)
- [Providing contextual cues to Apple Intelligence and Siri](https://developer.apple.com/documentation/AppIntents/providing-contextual-cues-to-apple-intelligence-and-siri)
- [Apple Intelligence and Siri AI](https://developer.apple.com/documentation/AppIntents/apple-intelligence-and-siri-ai)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/343/4/00190d1d-55b6-4eb2-9ee3-e09f3d8d1c7d/downloads/wwdc2026-343_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/343/4/00190d1d-55b6-4eb2-9ee3-e09f3d8d1c7d/downloads/wwdc2026-343_sd.mp4?dl=1)

## Related Video Links

- **WWDC26**: [Build intelligent Siri experiences with App Schemas](https://developer.apple.com/videos/play/wwdc2026/240)
- **WWDC26**: [Code-along: Make your app available to Siri](https://developer.apple.com/videos/play/wwdc2026/344)

## Summary

### 0:00 - Introduction

Advanced App Intents techniques to make your app's Siri and Apple Intelligence experience feel polished and personal. Agenda: shape the Siri conversation, improve content discovery, and leverage existing integrations, demoed with the CosmoTunes, UnicornChat, and CometCal sample apps.

### 1:59 - Customize how Siri responds

Shape Siri's responses to match your app's voice: return an empty result to let Siri respond, or adopt ProvidesDialog and return an IntentDialog with full and supporting strings. Ask clarifying questions mid-intent with a dialog request (such as requesting an optional timer label).

### 4:20 - Visual responses

Give Siri your app's look: an entity's DisplayRepresentation (title, subtitle, image) is used across responses, disambiguation, Spotlight, and Shortcuts, while a custom SwiftUI snippet view (ShowsSnippetView) styles specific actions. Customize only where it helps, and account for voice-only devices.

### 6:22 - Interaction donations

System interactions are known automatically, but UI interactions aren't, so donate them via IntentDonationManager (using schema-conforming intents) so Apple Intelligence learns app preferences and stays aware of ongoing activities (such as Maps navigation or Clock stopwatches). Donate accurately; excessive donations are ignored.

### 9:46 - Confirmations and entity ownership

Siri auto-confirms intents with meaningful side effects, especially on shared or public content. Conform shareable entities to the new OwnershipProvidingEntity protocol and keep the ownership state current so Siri confirms appropriately, using your display representations as the confirmation visuals.

### 11:59 - Semantic index with IndexedEntity

Make local content discoverable: adopt IndexedEntity and index entities in Spotlight via indexAppEntities for meaning-based search. Keep the index fresh (add, update, delete), and support re-indexing with the new IndexedEntityQuery.

### 13:32 - Structured search with IntentValueQuery

For content too large, server-side, or fast-changing to index, use IntentValueQuery: the system passes a structured search input and you can return multiple entity types. CosmoTunes maps an AudioSearch (query, unspecified, or URL criteria) to a UnionValue of songs and playlists.

### 15:27 - In-app search

Adopt the system searchInApp schema (formerly system.search) so "Show me running playlists in CosmoTunes" re-runs Siri's search inside your own crafted search UI, regardless of which domains you adopt or whether you index entities.

### 16:22 - Onscreen awareness

Connect what's visible to entities so Siri resolves "play the third one." Start with NSUserActivity (single primary item) and View Entity annotations (appEntityIdentifier, one of many); scale up with collection annotations (forSelectionType:) and custom canvas annotations, all supported in UIKit and AppKit. Enable display-representation queries so Siri resolves on-screen entities fast.

### 20:51 - Leverage existing integrations

Attach entities to system integrations you already use: appEntityIdentifiers on UNMutableNotificationContent (reply to announced notifications), on Now Playing via MediaSessionRepresentable (for example "play the live version"), and appEntityIdentifier on AlarmKit's AlarmConfiguration ("snooze it"). Persistent entities only, no transient entities.

### 23:30 - Next steps

Start by customizing entity display representations, then index entities and keep the index current, add IntentValueQuery and in-app search, annotate views and existing integrations, and finally donate UI interactions. See the sample projects and "Code-along: Make your app available to Siri."

## Transcript

[00:07] Hi, I'm Antonio Cancio,
[00:09] a software engineer on the App Intents team.
[00:12] Let's "Explore advanced App Intents features for Siri and Apple Intelligence."
[00:18] Today, you'll learn techniques
[00:19] to take the experience of your app in Siri and Apple Intelligence
[00:22] beyond the basics, so it feels polished, personal, and unmistakably yours.
[00:28] This talk assumes a basic understanding of App Intents and App Schemas.
[00:32] If they're new to you, I recommend starting with these sessions
[00:36] which cover the fundamentals.
[00:38] Let's go through today's plan.
[00:40] First, we'll explore how you can make people's conversations
[00:44] with your app through Siri more intuitive and familiar.
[00:47] You'll learn how to build custom responses that match your app's look and feel,
[00:51] and how to set up interaction donations
[00:53] that help Apple Intelligence feel more personal.
[00:57] Then, we'll discuss how you can make your content more widely available.
[01:01] From semantic index integration to structured search, in-app search,
[01:06] and onscreen awareness, you'll come away knowing how to help Siri find your content
[01:10] and connect what's visible on screen to actions it can understand.
[01:15] Finally, people can use Siri from anywhere in the system.
[01:20] We'll cover how to add entity annotations
[01:22] to existing integrations with notifications,
[01:24] Now Playing, and alarms,
[01:27] so people can act on your content wherever they encounter it.
[01:31] To show this in practice,
[01:32] I wanna share a few apps that my colleagues and I have been building:
[01:36] CosmoTunes, which lets me play music,
[01:38] and create alarms and timers with my favorite songs;
[01:42] UnicornChat, a messaging app to stay in touch with friends;
[01:46] and CometCal to manage my calendar.
[01:49] Hm.
[01:50] Hey, there's something about App Intents that encourages celestial symbolism.
[01:55] You can download these samples from the links below and follow along.
[02:00] Let's start with shaping the Siri conversation using custom responses.
[02:05] Siri does the heavy lifting.
[02:07] It understands natural language, picks the right action,
[02:10] and crafts a helpful response.
[02:13] The App Intents framework gives you the tools to shape what Siri does,
[02:17] and refine how it responds.
[02:19] By tailoring how it responds,
[02:21] you can let your app's unique personality shine through.
[02:24] Let me illustrate this with some code.
[02:27] In CosmoTunes, .addToPlaylistIntent lets people add songs to a playlist.
[02:32] To start, I want Siri to handle the response.
[02:35] In the perform method of the intent, I'll add the song to the playlist,
[02:38] and return an empty IntentResult.
[02:41] This tells Siri to take care of the response when the intent runs.
[02:45] After trying that out, I want the response to better match the app's personality.
[02:50] I call songs tracks and playlists mix tapes.
[02:54] To customize this, I mark the perform method as providing a dialog response
[02:58] by adding the ProvidesDialog protocol.
[03:01] I'll also change the IntentResult by passing an IntentDialog
[03:05] containing both full and supporting strings.
[03:08] Siri can show the supporting string with UI,
[03:10] and read the full dialog on voice-only devices like AirPods.
[03:14] Because of this, the full string should describe what happened on its own.
[03:18] That covers responses when your intent has finished.
[03:22] But what if you want to ask people a question while your intent is running?
[03:26] A well-placed clarifying question lets people finish the action
[03:29] they meant to take.
[03:31] To ask a question before your intent result,
[03:33] use a dialog request within your perform method.
[03:37] People can create timers in CosmoTunes that start or stop audio playback
[03:41] after a set amount of time.
[03:43] This intent adopts a schema with required and optional parameters.
[03:47] If there's a timer already running,
[03:49] I want to ask the person to name this new timer to avoid confusion.
[03:54] I'll request a value for the optional label parameter
[03:56] when one hasn't been provided.
[03:59] If you want to ask people to choose from a list of items,
[04:01] or ask for a confirmation,
[04:03] check out the sample app and documentation
[04:05] to learn about other kinds of dialog requests.
[04:08] Next, I want Siri's visuals to match the app's look and feel.
[04:12] Entity display representation and custom views in intent responses
[04:16] are a great opportunity to visually present information
[04:19] and surface your app's identity alongside the dialog.
[04:24] Defining an entity's DisplayRepresentation can tell Siri
[04:26] how your entity should look and read when showing your content.
[04:30] Entity display representation can be used in responses,
[04:33] like when an entity has been created or updated.
[04:36] They are also used when asking someone to choose between similar entities,
[04:40] or when answering questions about content in your app.
[04:43] Spotlight and Shortcuts can use them, too.
[04:47] To define a basic DisplayRepresentation, provide a title.
[04:51] You can make these even richer by providing a subtitle and an image.
[04:57] I'll provide an image associated with my songs that Siri can show
[05:00] when people ask about their songs in the app.
[05:03] Entity DisplayRepresentation lets you refine the visual identity
[05:07] of your entities across the system.
[05:10] To define the visual responses of some specific actions,
[05:14] you can use custom view snippets.
[05:16] Back in AddToPlaylistIntent,
[05:18] Siri already responds automatically using the entity display representation.
[05:23] To use a custom view,
[05:25] I add the ShowsSnippetView return type to my perform method.
[05:29] This lets me return an IntentResult with a SwiftUI view,
[05:32] like my PlaylistSnippetView which displays the playlist details in familiar colors.
[05:38] When approaching customization, test your intents and decide
[05:41] where customization actually makes sense for your app.
[05:45] Make sure your responses are accurate and sound natural across all platforms,
[05:49] including voice-only devices like AirPods.
[05:52] Remember to ask clarifying questions sparingly to avoid friction.
[05:56] Finally, use custom visuals to bring your app's identity to Siri,
[06:01] keeping in mind how they'll scale across the ecosystem.
[06:05] Your intent responses typically come at the end of a Siri interaction.
[06:09] But, Siri can ask additional questions before even calling your intent.
[06:14] For example, if I ask to message someone,
[06:17] Siri may ask me to choose from a list of similarly named contacts,
[06:20] because the system isn't sure which one I mean.
[06:24] That brings us to Interaction Donations,
[06:26] an API you can adopt to help Apple Intelligence be even smarter
[06:30] in handling those kinds of requests.
[06:33] Here's the good news.
[06:35] When people interact with your app through Siri or Shortcuts,
[06:37] the system already knows about it.
[06:40] But, Apple Intelligence can't learn from actions
[06:42] people take through your app's UI without your help.
[06:45] That's where donations come in.
[06:47] Each donation is a hint that a person took a specific action in your app's UI.
[06:53] The system stores these as schema-conforming App Intents
[06:55] in a temporary transcript,
[06:57] giving Siri the context it needs to make smarter decisions.
[07:01] The transcript contains UI interaction donations over time.
[07:05] Say someone opens UnicornChat and sends a message from the compose view.
[07:10] Right then, the app donates the send message action to the system,
[07:13] using the SendMessageIntent schema.
[07:16] After messaging them frequently in the app,
[07:19] eventually, when someone says:
[07:21] "Send a message to a contact from the Home Screen,"
[07:24] Siri might infer the right app to use for that contact.
[07:27] To adopt interaction donations for message sending,
[07:30] I started by looking at the ConversationView in UnicornChat.
[07:34] The ConversationView and the sendMessage intent
[07:37] both call the same helper to send the message.
[07:40] That looks like a good place to start donating the sendMessage intent.
[07:44] I'll add a donateIntent parameter
[07:45] so I know whether the helper was called from the intent or from the UI.
[07:50] Apple Intelligence already learns from Siri interactions,
[07:53] so I only need to donate UI interactions.
[07:57] Then, I'll create the intent, populate its parameters and the intent result,
[08:02] and donate it via the IntentDonationManager API.
[08:06] Now when a person opens the app and sends a message,
[08:09] the system can learn when they prefer to use UnicornChat.
[08:13] Beyond learning preferences,
[08:14] Interaction Donations also keep Siri aware of ongoing activities in your app.
[08:19] This is especially useful for activities people might start or stop with Siri.
[08:24] In an app in the Maps domain,
[08:26] a person could start a NavigationSession with the app's UI
[08:29] which donates that interaction.
[08:31] Then, the person gets in the car, and asks Siri to add a stop on their way.
[08:36] Thanks to the Interaction Donation,
[08:39] Siri can know what NavigationSession is active in the app,
[08:42] and help the person with their request.
[08:45] This pattern applies to intents that start
[08:47] or stop NavigationSessions in the Maps domain,
[08:49] and stop, start, pause, or lap stopwatches in the Clock domain.
[08:55] Your interaction donations should accurately represent
[08:58] real user behavior in your app.
[09:00] If your app donates excessively, the system may ignore those donations.
[09:05] Once Siri has gathered all the parameter values
[09:07] and is ready to call your App Intent, there is one final step: confirmation.
[09:14] Asking people to confirm that the action looks right
[09:16] keeps them informed and protects them from unintended side effects,
[09:20] which are a known risk with Large Language Models.
[09:23] This matters most for intents that could have meaningful side effects on your data,
[09:26] or the outside world.
[09:29] That's why Siri can automatically confirm these kinds of intents.
[09:32] For example, it can confirm when I say:
[09:35] "Cancel my expedition next week in CometCal."
[09:39] This matters even more for intents that update app content
[09:43] which a person has made public or shared with others.
[09:46] For example, Siri may not confirm when I update a personal event,
[09:51] but it may confirm when I ask it to update Crew Lunch
[09:53] since I'm updating an event with attendees.
[09:56] By default, Siri assumes your entities are private to the person,
[10:00] and may skip confirmations for them.
[10:03] To tell Siri the owner has made an entity public or shared it with others,
[10:07] conform the relevant entities to the new OwnershipProvidingEntity protocol.
[10:12] Only add the protocol to entities
[10:14] that people can share or make public in your app.
[10:17] Then, provide the ownership state.
[10:20] Keep the ownership state up to date
[10:22] whenever the system requests an entity from your app.
[10:25] This ensures Siri has the necessary information when deciding to confirm.
[10:31] Remember those entity display representations
[10:33] we customized earlier?
[10:35] Siri can use them as visuals in these intent confirmations, too.
[10:39] Giving people a chance to confirm actions when appropriate
[10:42] builds trust in your app's experience with Siri.
[10:46] To learn more about other ways to establish trust and mitigate risks,
[10:50] check out "Secure your app: Mitigate risks to agentic features."
[10:56] So far, I've defined how the actions in these apps work with Siri,
[11:00] given Apple Intelligence context about how people use my apps,
[11:03] and helped Siri protect people from unintended side effects.
[11:07] Next, let's talk about how Siri finds content in the first place.
[11:12] There are three paths I want to cover:
[11:14] the semantic index, structured search, and in-app search.
[11:19] Playlists in CosmoTunes are all available locally on device.
[11:23] To help Apple Intelligence find them,
[11:25] I'll adopt IndexedEntity and index those entities in Spotlight.
[11:30] I'll use the .indexAppEntities method on CSSearchableIndex,
[11:34] which populates the Spotlight semantic index.
[11:38] Now I can ask Siri: "Play my WWDC playlist in CosmoTunes."
[11:45] I can also search for my playlists in the Spotlight search UI.
[11:49] And depending on the App Intents domain,
[11:51] indexing entities in Spotlight provides semantic search capabilities.
[11:55] This means Apple Intelligence and Siri can understand your entities based on meaning,
[12:00] not just exact keywords.
[12:03] Adding to the index is the first step.
[12:05] Keeping it up to date is key to helping Siri find your content.
[12:10] Index new entities as people add content to your app.
[12:13] Update existing entries when key properties change,
[12:16] especially those used in your display representation.
[12:19] When people remove content, delete those index entries too.
[12:24] Spotlight may need your app to reindex its entities.
[12:27] Your app can support reindexing by adopting the new IndexedEntityQuery.
[12:32] Check out IndexedEntityQuery in the sample project.
[12:35] If your project already supports reindexing with Core Spotlight-level APIs,
[12:39] you do not need to define an IndexedEntityQuery.
[12:43] However, you might not index your entities if your content dataset is large,
[12:47] lives on a server, or changes too frequently to index ahead of time.
[12:51] For example, I decided to index all the app's playlists, but not songs.
[12:56] To still give people the flexibility in playing songs with Siri,
[12:59] I reached for an IntentValueQuery.
[13:03] IntentValueQuery is suitable if you don't index all your entities ahead of time.
[13:08] This is very similar to EntityQuery.
[13:10] The key differences are that
[13:12] your app receives a structured search input from the system,
[13:15] and you can return more than one entity type.
[13:18] Siri needs an entity for the audioEntity parameter
[13:21] on the PlayAudioIntent in CosmoTunes.
[13:24] To find the entity, Siri calls the IntentValueQuery with an AudioSearch.
[13:29] The query maps the structured properties of that search input
[13:32] to audio entities in the app.
[13:35] In the IntentValueQuery, I implemented the values for method
[13:38] to handle the AudioSearch input, and return an AudioEntity.
[13:43] AudioEntity is a UnionValue type that includes both songs and playlists.
[13:48] The AudioSearch value has a .criteria property
[13:50] that describes the person's query.
[13:53] The .searchQuery case contains the relevant part of what the person said,
[13:56] and I use that to find matching entities.
[13:59] The app also supports an unspecified search.
[14:02] For example: "Play CosmoTunes"
[14:05] which isn't specific about what I want to play.
[14:08] In that case, the app jumps straight into playing songs I've previously liked.
[14:13] There's also a URL case for when someone references a link from your app.
[14:17] Like: "Play that playlist Glow sent me."
[14:21] Check out the documentation for the full set of AudioSearch criteria.
[14:27] Sometimes people aren't asking Siri to take action,
[14:30] they just want to find something.
[14:32] When I ask: "Show me running playlists in CosmoTunes."
[14:35] Siri can display a list of entity search results.
[14:38] That's a nice default.
[14:40] But I spent a lot of time crafting the app's own search experience,
[14:43] and I'd love to show these results there.
[14:46] To do this, I'll adopt the system .searchInApp schema.
[14:50] The .system search schema introduced in iOS 17 is now named .system.searchInApp.
[14:56] It is part of the System App Schema domain,
[14:59] and it lets people search in your app with Siri,
[15:01] no matter which other domains you adopt, and even if you don't index your entities.
[15:08] Siri calls this intent with the same string it searched for,
[15:11] and the intent's perform method finds and shows those results in the app.
[15:15] Spotlight and structured search let Siri reason about your content.
[15:19] That's great if people ask Siri to play content in the app by name
[15:23] but just like in everyday conversations, people often refer to what they see.
[15:28] That's why I want to allow people to interact with the audio content
[15:31] they're looking at on their screen.
[15:34] Onscreen awareness is how your app connects what's visible on screen
[15:37] to structured information and actions the system understands.
[15:42] Siri can then resolve references like: "Play the third one" or "that conversation"
[15:49] without the person naming them explicitly.
[15:52] When people start a Siri request, Siri has an understanding of text on screen,
[15:57] but it's limited to exactly what's in the pixels.
[16:01] For example, Siri can't act on the tracks shown,
[16:04] and it may not be able to tell you about the artist
[16:07] because the artist isn't currently shown on screen.
[16:10] Adopting onscreen awareness APIs
[16:13] provides Siri with additional context of what entities are on screen,
[16:16] and where they are on screen.
[16:18] This onscreen context means Siri can answer detailed questions
[16:22] about those entities, and take action on them.
[16:25] When adopting onscreen awareness, the NSUserActivity and View Annotation APIs
[16:30] are where you should start.
[16:32] With NSUserActivity, attach .userActivity to the view
[16:36] representing your primary onscreen content.
[16:39] Use the View Entity annotation
[16:41] when the entity is one item among many on screen.
[16:45] Attach .appEntityIdentifier to each view that represents an entity.
[16:49] In CosmoTunes, AlbumView uses a View Entity annotation
[16:53] because both the album and the containing tracks are visible.
[16:56] NowPlayingView uses NSUserActivity
[16:59] because the screen is dedicated to the currently playing item.
[17:03] NSUserActivity and View Entity annotations
[17:06] are enough when a screen has a handful of entities.
[17:09] But there are two more onscreen awareness APIs.
[17:12] The first is for lists and collections, where you display many entities at once.
[17:18] Tracks in CosmoTunes are displayed in lists in a few views of the app.
[17:22] Collection annotations help me avoid the overhead
[17:25] of attaching an annotation to every single row.
[17:29] Instead, the system fetches identifiers lazily, as it needs them.
[17:34] Collection annotations also let Siri discover entities that have been selected
[17:38] and scrolled off screen.
[17:40] Per row annotations disappear as soon as the view leaves the view hierarchy.
[17:44] In SwiftUI, use the .appEntityIdentifier (forSelectionType:) modifier on a List,
[17:51] returning the EntityIdentifier for each item's selection ID.
[17:56] The second API is the custom canvas view annotation.
[17:59] I built this custom canvas view that looks like a piano roll.
[18:03] It illustrates the notes in the current track
[18:05] and brings the unique retro look CosmoTunes is known for.
[18:09] I want people to be able to act on the associated song
[18:12] using Siri whenever this canvas is visible.
[18:15] To help the system understand this non-standard subview,
[18:18] I used the custom canvas view annotation.
[18:21] If you're using SwiftUI, check out how I adopted this in the PianoRollView
[18:25] in the CosmoTunes sample code.
[18:28] UIKit and AppKit also support all of the onscreen awareness APIs.
[18:33] Check out the documentation for: AppEntityAnnotatable,
[18:37] UICollectionViewAppIntentsDataSource, and appEntityUIElementProvider.
[18:42] And to learn more
[18:43] about how these entity annotations help power contextual menu items in UIKit apps,
[18:49] check out, "Modernize your UIKit app."
[18:53] After adopting onscreen awareness,
[18:54] some of the app's views show many entities at once.
[18:59] Siri needs to quickly understand
[19:01] if the on-screen entities relate to a request.
[19:04] For example, someone asks Siri to play the third one.
[19:08] If Siri can't understand my on-screen entities quickly enough,
[19:12] it may ask to clarify or play something else entirely.
[19:16] People can abandon the request when that happens.
[19:19] The entity display representations you customized earlier can help.
[19:23] In CosmoTunes, I enabled display representation querying
[19:26] on the playlist entity query
[19:29] by implementing the displayRepresentations method.
[19:33] Now, when Siri is trying to understand the content on screen,
[19:36] it can query just the text representation of the entity
[19:40] and skip the overhead of fetching the full content from the database.
[19:44] Onscreen awareness provides Siri with additional context
[19:47] when people are looking at your app.
[19:49] Beyond the UI, your app already integrates closely with other parts of the system.
[19:55] To give Siri even more context,
[19:57] you can connect entities to integrations that you already adopt,
[20:00] like user notifications.
[20:02] With this added context, your app entities act as a universal language.
[20:08] They let Siri understand not just what's on screen,
[20:11] but how other system integrations
[20:13] and time-sensitive events relate to your content.
[20:17] I'll add entities to three integrations the apps already use:
[20:21] UserNotifications, NowPlaying, and AlarmKit.
[20:25] When I'm done, I'll be able to say: "Play the live version"
[20:29] letting me easily switch to a different version of the currently playing song.
[20:34] When a UnicornChat notification is announced on AirPods
[20:44] I can say: "Reply, 'ok,
[20:47] I'll swing by the unicorn supply store and pick those up.'"
[20:52] And Snooze it to snooze an alarm from CosmoTunes.
[20:56] All three use the same pattern, and we call these entity annotations.
[21:03] Annotating notifications with entities gives Siri concrete entity context
[21:07] when announcing a notification on AirPods.
[21:10] When listening to the announced notification,
[21:13] the person might want to act on the entity behind it,
[21:16] like replying to a message or checking off a reminder.
[21:20] To give the additional context to Siri
[21:22] about what entity is associated with the UnicornChat notification,
[21:26] I'll update the posting flow.
[21:28] After importing AppIntents I assign the persistent message EntityIdentifier
[21:33] to the .appEntityIdentifiers property on UNMutableNotificationContent.
[21:38] Note, that with the three entity annotation APIs I'm describing,
[21:42] you can't use TransientAppEntity.
[21:45] Transient entities are temporary model objects,
[21:47] so they don't have persistent identifiers.
[21:50] To add entity annotations to NowPlaying in CosmoTunes,
[21:53] I followed the same pattern.
[21:55] I'm already providing song attributes using MusicContent
[21:57] in the app's MediaSessionRepresentable conformance.
[22:01] To enhance this state, I'll take the existing song,
[22:04] artist, and playlist entities, and add them to the appEntityIdentifiers property
[22:10] in order of most specific to least specific.
[22:14] This enables contextual requests like: "Play the live version."
[22:19] With AlarmKit, I add a single EntityIdentifier
[22:21] to the appEntityIdentifier parameter on AlarmConfiguration
[22:25] when creating an alarm or a timer.
[22:28] With this, people can act on firing alarms and timers.
[22:32] That's all it takes
[22:33] to connect your entities to notifications, Now Playing, and alarms.
[22:39] We've covered several advanced ways to make your app work even better with Siri.
[22:43] As you think about next steps,
[22:45] a great place to start is by customizing your entity display representations.
[22:50] They are used to display your entities across the system.
[22:53] From there, add your entities to the semantic index,
[22:56] and keep the index up to date, so Siri can always find your freshest content.
[23:02] You might also consider making your entities accessible through Siri
[23:04] with an IntentValueQuery and in-app search.
[23:08] And annotating your views, activities,
[23:10] and your existing system integrations with entities
[23:13] can give Apple Intelligence even more context to work with.
[23:17] When you're ready, look into donating UI interactions to help Apple Intelligence
[23:21] understand how people use your app, making for a more personalized experience.
[23:27] To see any of these concepts applied, take a look at the sample projects.
[23:32] For a hands-on look at adopting App Schemas,
[23:35] check out the "Code-Along: Make your app available to Siri."
[23:39] With the 27 releases, Apple Intelligence is transforming what Siri can do,
[23:44] and App Intents puts that transformative power directly in your hands.
[23:49] You now have everything you need to build delightful, elevated experiences
[23:54] that feel like a natural extension of the system.
[23:56] I can't wait to see what you create.
[23:59] Until next time.

## Code

### 2:42 - Custom dialog response

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=162)

```swift
@AppIntent(schema: .audio.addToPlaylist)
  struct AddToPlaylistIntent {

      func perform() async throws -> some IntentResult & ProvidesDialog {
          // Adds song to playlist and responds
          return .result(
              dialog: IntentDialog(
                  full: """
                        Added \(song.title) to the \
                        \(playlist.title) mix tape.
                        """,
                  supporting: "Added"
              )
          )
      }
  }
```

### 3:42 - Ask a clarifying question within an inten

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=222)

```swift
@AppIntent(schema: .clock.createTimer)
  struct CreateTimerIntent {
      // MARK: Schema Parameters
      var duration: Duration
      var label: String?
      var isSleepTimer: Bool

      func perform() async throws -> some ReturnsValue<TimerEntity> {
          // Checks active timers and requests label parameter
          label = try await $label.requestValue(
              """
              You already have a timer running. \
              What should we call this one?
              """
          )
          return .result(value: timerEntity)
      }
  }
```

### 4:26 - Enhanced DisplayRepresentation

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=266)

```swift
// Enhanced DisplayRepresentation
  @AppEntity(schema: .audio.song)
  struct SongEntity {

      var displayRepresentation: DisplayRepresentation {
          DisplayRepresentation(
              title: "\(title)",
              subtitle: "\(artistName)",
              image: artworkImage
          )
      }
  }
```

### 5:05 - Return a custom snippet view

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=305)

```swift
@AppIntent(schema: .audio.addToPlaylist)
  struct AddToPlaylistIntent {

      var audioEntity: AudioEntity
      var playlist: PlaylistEntity

      func perform() async throws -> some IntentResult & ProvidesDialog & ShowsSnippetView {
          // Adds to playlist and shows dialog and snippet
          let view = PlaylistSnippetView(
              playlist: updatedEntity,
              tracks: updated.tracks
          )
          return .result(dialog: dialog, view: view)
      }
  }
```

### 7:44 - Donate a UI interaction

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=464)

```swift
@ModelActor
  actor ModelManager {
      func sendMessage(_ /* ... */, donateIntent: Bool = false) async throws -> [Message.ID] {

          // Donate intent with parameters and result so Siri can learn user preferences
          if donateIntent {
              let intent = SendMessageIntent()
              intent.destination = .recipients(conversation.recipients.map(\.entity))

              let result = messages.map(\.entity)
              Task {
                  try await IntentDonationManager.shared.donate(
                      intent: intent,
                      result: .result(value: result)
                  )
              }
          }
      }
  }
```

### 10:03 - Declare entity ownership for confirmations

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=603)

```swift
// Informs system if entity is public or shared with others
  @AppEntity(schema: .calendar.event)
  struct EventEntity: OwnershipProvidingEntity {

      var ownership: EntityOwnership {
          // isShared used to compute ownership state: .shared, .public, or .unknown
          attendees.isEmpty ? .unknown : .shared
      }
  }
```

### 11:30 - Index entities with IndexedEntity

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=690)

```swift
// Indexing IndexedEntity with CSSearchableIndex
  struct EntityIndexingHelper {
      // Indexes playlist entities
      func indexPlaylist(_ playlist: Playlist) async throws {
          let entity = PlaylistEntity(playlist: playlist)
          try await CSSearchableIndex(name: indexName)
              .indexAppEntities([entity])
      }
  }
```

### 13:38 - Structured search with IntentValueQuer

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=818)

```swift
// Structured search of songs and playlists
  struct AudioIntentValueQuery: IntentValueQuery {

      // AudioSearch, IntentPerson, and other system types may be supported as input
      func values(for input: AudioSearch) async throws -> [AudioEntity] {
          switch input.criteria {
          case .searchQuery(let query):
              return try await searchResults(for: query)
          case .unspecified:
              return try await likedSongResults()
          // ... also a .url case
          }
      }
  }
```

### 14:49 - Re-run Siri search in your app

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=889)

```swift
// Intent that re-runs the Siri search in app
  @AppIntent(schema: .system.searchInApp)
  struct SearchAudioLibraryIntent {

      var criteria: StringSearchCriteria

      func perform() async throws -> some IntentResult {
          // Perform in-app search with Siri search string
          navigation.searchText = criteria.term
          navigation.selectedTab = .library
          return .result()
      }
  }
```

### 16:27 - Onscreen awareness annotations

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=987)

```swift
// (a) Single primary entity on screen — NSUserActivity
  struct NowPlayingView: View {
      @Environment(PlaybackController.self) private var playback

      var body: some View {
          VStack {
              // Player UI
          }
          .userActivity("cosmotunes.nowPlaying", isActive: playback.currentTrack) { activity in
              activity.title = playback.currentTrack?.title
              activity.appEntityIdentifier = EntityIdentifier(
                  for: SongEntity.self,
                  identifier: playback.currentTrack.id
              )
          }
      }
  }

  // (b) One entity among many — View Entity annotation
  struct AlbumView: View {
      private var header: some View {
          VStack(alignment: .leading, spacing: 6) {
              // ...
          }
          .appEntityIdentifier(
              EntityIdentifier(for: AlbumEntity.self, identifier: session.id.uuidString)
          )
      }
  }
  
  // (c) Lists and collections — Collection annotation
  struct PlaylistDetailView: View {
      var body: some View {
          List {
              ForEach(playlist.tracks) { track in
                  PlaylistTrackRow(track: track)
              }
          }
          .appEntityIdentifier(forSelectionType: GeneratedTrack.ID.self) { trackID in
              EntityIdentifier(for: SongEntity.self, identifier: trackID)
          }
      }
  }
```

### 17:23 - Component-based display representation query

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=1043)

```swift
// Component-based display representation queries
  extension PlaylistQuery {
      func displayRepresentations(
          for identifiers: [PlaylistEntity.ID],
          requestedComponents: DisplayRepresentation.Components = .text
      ) async throws -> [PlaylistEntity.ID: DisplayRepresentation] {
          let entities = try await model.playlistEntities(for: identifiers)

          // Fetch display representations for fetched entities
          var result: [PlaylistEntity.ID: DisplayRepresentation] = [:]
          for entity in entities {
              result[entity.id] = await entity.displayRepresentation(with: requestedComponents)
          }
          return result
      }
  }
```

### 21:07 - Entity annotations on system integrations

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/343/?time=1267)

```swift
// (a) User notifications
  import AppIntents
  import UserNotifications

  func scheduleNotification(message: Message, author: Contact, conversation: Conversation) {
      let content = UNMutableNotificationContent()
      content.title = author.name
      content.body = message.body

      // Annotate with entity identifier
      content.appEntityIdentifiers = [
          EntityIdentifier(for: MessageEntity.self, identifier: message.id)
      ]
      // Schedule the notification
  }

  // (b) Now Playing — most specific to least specific
  import NowPlaying

  final class CosmoTunesMediaSession: MediaSessionRepresentable {
      var content: (any MediaContentRepresentable)? {
          var content = MusicContent(id: track.id.uuidString, songTitle: track.title /* ... */)
          content.appEntityIdentifiers = [
              EntityIdentifier(for: SongEntity.self, identifier: track.id),
              EntityIdentifier(for: ArtistEntity.self, identifier: track.session.artistName),
              EntityIdentifier(for: PlaylistEntity.self, identifier: currentPlaylist.id),
          ]
          return content
      }
  }

  // (c) AlarmKit
  import AlarmKit

  func scheduleAlarm(_ alarm: Alarm) async throws {
      let configuration = AlarmManager.AlarmConfiguration<CosmoTunesAlarmMetadata>.alarm(
          schedule: schedule,
          attributes: attributes,
          appEntityIdentifier: EntityIdentifier(for: AlarmEntity.self, identifier: alarm.id),
          stopIntent: DismissAlarmIntent(),
          secondaryIntent: SnoozeAlarmIntent(),
          sound: sound
      )
      // Schedule alarm
  }
```

<!-- CODEX_ANALYSIS_START -->
## Codex Analysis

## Purpose and Audience

This video is for app developers who already understand basic App Intents and App Schemas and want to make their Siri and Apple Intelligence integrations feel production-grade. It focuses on advanced polish: richer Siri responses, better entity discovery, contextual understanding of visible UI, and connecting existing system integrations to app entities.

The likely audience is iOS, iPadOS, macOS, and cross-Apple-platform developers building apps with meaningful user content or actions, such as media, messaging, calendars, navigation, timers, reminders, documents, or productivity tools.

## Technologies and APIs

The central technology is App Intents, especially schema-backed intents that let Siri and Apple Intelligence understand app actions and entities.

Key APIs and concepts include:

- `@AppIntent(schema:)` and `@AppEntity(schema:)` for schema-aligned actions and entities.
- `IntentResult`, `ProvidesDialog`, `IntentDialog`, and parameter `$requestValue(...)` for spoken and visual Siri conversation flow.
- `DisplayRepresentation` with title, subtitle, and image for system-wide entity presentation.
- `ShowsSnippetView` for returning custom SwiftUI snippets in Siri responses.
- `IntentDonationManager.shared.donate(...)` for donating real UI interactions.
- `OwnershipProvidingEntity` and `EntityOwnership` for confirmation behavior on shared or public content.
- `IndexedEntity`, `CSSearchableIndex.indexAppEntities(...)`, and `IndexedEntityQuery` for Spotlight semantic indexing.
- `IntentValueQuery`, `AudioSearch`, and union-like entity values for structured search over large or server-backed datasets.
- `.system.searchInApp` for routing Siri searches into the app’s own search UI.
- `NSUserActivity.appEntityIdentifier`, `.appEntityIdentifier(...)`, and collection annotations for onscreen awareness.
- `displayRepresentations(for:requestedComponents:)` for efficient display representation lookup.
- `UNMutableNotificationContent.appEntityIdentifiers`, `MediaSessionRepresentable`, Now Playing `MusicContent`, and AlarmKit `AlarmConfiguration` entity identifiers.

## Developer Experience Impact

The video shows a clear progression from basic intent execution to a richer integration model where the same app entities power Siri, Spotlight, Shortcuts, notifications, Now Playing, alarms, and onscreen context.

The biggest developer experience improvement is reuse. Once entities have stable identifiers, display representations, queries, ownership state, and indexing behavior, they become a shared semantic layer across the system. Developers do not need separate one-off integrations for every Siri surface.

The code snippets are also deliberately incremental. A developer can start by returning a custom dialog from `perform()`, then add display representations, then index entities, then layer on onscreen awareness and donations. This makes adoption practical for existing apps rather than requiring a full redesign.

## User Experience or Product Impact

For users, the main benefit is that Siri becomes more natural and context-aware. People can say things like “play the third one,” “reply,” “snooze it,” or “play the live version” without repeating full object names. That is a major product improvement because it makes voice interaction feel connected to what the user is seeing, hearing, or being notified about.

The session also improves trust. Automatic confirmations for meaningful side effects, especially on shared or public content, reduce the risk of Siri making unintended changes. Custom display representations and snippet views help users visually verify what Siri is acting on.

Personalization is another major theme. Interaction donations teach Apple Intelligence which app and entities a user prefers in specific contexts, while semantic indexing and structured search help Siri find the right content even when the user’s wording does not exactly match app data.

## Code Review and Adoption Guidance

Review intent responses for correctness across both screen and voice-only devices. The `full` dialog string should stand alone when read aloud, while `supporting` text can be shorter for visual UI. Avoid overusing clarifying questions because they add friction.

For donations, only donate real user actions from the app UI. Do not donate actions already performed through Siri or Shortcuts, and avoid noisy or speculative donations because the system may ignore excessive ones.

For entity ownership, keep `ownership` accurate whenever entities are fetched. Shared, public, private, and unknown states affect whether Siri asks for confirmation, so stale ownership data can create either unnecessary friction or unsafe automation.

For indexing, treat Spotlight as a lifecycle integration. Add entities when created, update them when important properties change, and delete them when removed. Stable identifiers and accurate `DisplayRepresentation` data are critical.

For `IntentValueQuery`, handle all relevant criteria cases, including unspecified and URL-based searches where applicable. Since this can touch server-backed or large datasets, review latency, cancellation, privacy, and authorization behavior.

For onscreen awareness, prefer the lightest annotation that matches the UI: `NSUserActivity` for one primary entity, direct view annotations for a few visible entities, collection annotations for large lists, and custom canvas annotations for non-standard rendering.

## App Integration Ideas

Media apps can expose songs, playlists, albums, artists, playback sessions, Now Playing context, timers, and alarms so users can act on audio naturally.

Messaging apps can annotate notifications with message or conversation entities so announced notifications support contextual replies.

Calendar and collaboration apps can use `OwnershipProvidingEntity` to distinguish private events from shared events before Siri performs edits.

Productivity apps can index local documents, notes, tasks, projects, or saved searches, while using `IntentValueQuery` for cloud content that changes too often to pre-index.

Commerce, travel, delivery, and fitness apps can use onscreen awareness so Siri understands visible orders, trips, workouts, routes, or recommendations without the user naming them exactly.

## Risks and Migration Notes

The video notes that the old `.system.search` schema from iOS 17 is now named `.system.searchInApp`, so existing integrations should be checked for naming changes.

Entity annotations for notifications, Now Playing, and AlarmKit require persistent entities. They cannot use `TransientAppEntity`, because transient entities do not have stable identifiers.

Indexing everything is not always appropriate. Large, fast-changing, or server-only datasets may be better served by `IntentValueQuery` rather than Spotlight indexing.

Custom snippets and display representations should be tested across platforms. A visual response that works well on iPhone may not help on AirPods, and a heavy display query can slow Siri’s ability to resolve onscreen references.

The donation model has privacy and quality implications. Donations should represent real behavior, use schema-conforming intents, and avoid leaking unnecessary context.

## Actionable Takeaways

Start by improving entity `DisplayRepresentation`; it affects Siri responses, disambiguation, Spotlight, Shortcuts, confirmations, and onscreen resolution.

Add custom dialog only where Siri’s default response does not match the app’s language or product voice.

Use `ShowsSnippetView` for high-value visual responses, especially when users need to confirm the result of an action.

Index stable local entities with `IndexedEntity` and keep the index current.

Use `IntentValueQuery` for large, server-backed, link-based, or frequently changing content.

Adopt `.system.searchInApp` so Siri can hand searches back to the app’s own search experience.

Annotate views, lists, activities, notifications, Now Playing state, and alarms with persistent app entity identifiers.

Donate only meaningful UI interactions after the user actually performs them.
<!-- CODEX_ANALYSIS_END -->
