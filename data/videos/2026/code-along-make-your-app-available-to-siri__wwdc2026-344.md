---
source_url: "https://developer.apple.com/videos/play/wwdc2026/344/"
video_id: "wwdc2026-344"
title: "Code-along: Make your app available to Siri"
year: 2026
fetched_at: "2026-06-17T15:19:52+00:00"
---

# Code-along: Make your app available to Siri

## Title

Code-along: Make your app available to Siri

## Description

Dive deep into an Xcode project showing how you can make your app available to Siri. Learn how to adopt App Schemas to let people ask questions about calendar events and take natural language actions like scheduling. Discover best practices for making content available in the Spotlight semantic index and providing context for on-screen awareness.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/344/4/ee45cb19-e252-41f4-a2e0-e9b59238c7aa/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 103 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=0) |
| 1:43 | App Schemas and the plan | 103 | 224 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=103) |
| 3:44 | Build the CalendarEntity | 224 | 480 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=224) |
| 8:00 | Build the AttendeeEntity | 480 | 630 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=480) |
| 10:30 | Build the EventEntity | 630 | 874 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=630) |
| 14:34 | Open events with OpenIntent | 874 | 930 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=874) |
| 15:30 | Onscreen awareness | 930 | 1038 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=930) |
| 17:18 | Create events with Siri | 1038 | 1164 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=1038) |
| 19:24 | Update events | 1164 | 1290 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=1164) |
| 21:30 | Custom snippet views | 1290 | 1350 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=1290) |
| 22:30 | Delete events | 1350 | 1415 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=1350) |
| 23:35 | Next steps | 1415 | 1460 | [Open](https://developer.apple.com/videos/play/wwdc2026/344/?time=1415) |

## Resources

- [Integrating your calendar app with Apple Intelligence](https://developer.apple.com/documentation/AppIntents/integrating-your-calendar-app-with-apple-intelligence)
- [Donating your app’s data and actions to the system](https://developer.apple.com/documentation/AppIntents/donating-your-apps-data-and-actions-to-the-system)
- [Donations and discovery](https://developer.apple.com/documentation/AppIntents/donations-and-discovery)
- [Making app entities available in Spotlight](https://developer.apple.com/documentation/AppIntents/making-app-entities-available-in-spotlight)
- [Making actions and content discoverable by Apple Intelligence](https://developer.apple.com/documentation/AppIntents/making-actions-and-content-discoverable-by-apple-intelligence)
- [Providing contextual cues to Apple Intelligence and Siri](https://developer.apple.com/documentation/AppIntents/providing-contextual-cues-to-apple-intelligence-and-siri)
- [Apple Intelligence and Siri AI](https://developer.apple.com/documentation/AppIntents/apple-intelligence-and-siri-ai)
- [Calendar](https://developer.apple.com/documentation/AppIntents/app-schema-domain-calendar)
- [App schema domains](https://developer.apple.com/documentation/AppIntents/app-schema-domains)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/344/4/ee45cb19-e252-41f4-a2e0-e9b59238c7aa/downloads/wwdc2026-344_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/344/4/ee45cb19-e252-41f4-a2e0-e9b59238c7aa/downloads/wwdc2026-344_sd.mp4?dl=1)

## Related Video Links

- **WWDC26**: [Build intelligent Siri experiences with App Schemas](https://developer.apple.com/videos/play/wwdc2026/240)
- **WWDC26**: [Explore advanced App Intents features for Siri and Apple Intelligence](https://developer.apple.com/videos/play/wwdc2026/343)

## Summary

### 0:00 - Introduction

Justin Kang previews the goal: take an existing app and make it available to Siri. A picnic scenario shows Siri searching events, updating times with confirmation, texting attendees, and answering questions, all through conversation.

### 1:43 - App Schemas and the plan

Apps integrate with Apple Intelligence through App Intents, and App Schemas describe content and actions in terms Siri already understands, no training phrases or NLP. Schemas are organized into domains (here, the calendar domain). Introduces the CometCal sample app and the two goals: understand content, and perform actions.

### 3:44 - Build the CalendarEntity

Create a schematized @AppEntity from the calendar_calendar snippet, set the id to UUID, conform to IndexedEntity, wire a @Dependency and @MainActor query (EnumerableEntityQuery with allEntities()), set a display representation, and donate to Spotlight via indexAppEntities and deleteAppEntities.

### 8:00 - Build the AttendeeEntity

Built from calendar_attendee, but conforming to TransientAppEntity instead of IndexedEntity, attendees are accessed only through their event, so they need no identifier, query, or index. Introduces the IntentPerson type and two schematized @AppEnums (calendar_attendeeStatus, calendar_attendeeType).

### 10:30 - Build the EventEntity

The central IndexedEntity (from calendar_event), where the semantic index shines for title and note-content questions. Composes the CalendarEntity and [AttendeeEntity], handles recurrence (Calendar.RecurrenceRule), union values for location and alarms, and event status/span enums.

### 14:34 - Open events with OpenIntent

A small OpenEventIntent conforming to the system.open schema takes an EventEntity and tells the NavigationManager to navigate to it, so tapping an event in Spotlight or Siri opens straight to its detail view.

### 15:30 - Onscreen awareness

Two view modifiers connect the screen to entities: .appEntityIdentifier on the event list and .userActivity (with an EntityIdentifier) on the detail view, letting Siri resolve "this event" or "that third event" without naming the title.

### 17:18 - Create events with Siri

Build CreateEventIntent from calendar_createEvent: fill in parameter types, add a @MainActor @Dependency, and in perform() resolve the schema parameters (location union value, recurrence) into the data layer and return an EventEntity. Siri handles language, clarification, and confirmation.

### 19:24 - Update events

UpdateEventIntent (calendar_updateEvent) mostly mirrors create, but parameters are optional. The key subtlety: an IntentParameter's valueState distinguishes .set with a value (change it), .set with nil (explicitly clear it), and .unset (not part of the request).

### 21:30 - Custom snippet views

Replace Siri's default result card by adding ShowsSnippetView to the intent's return type and returning a custom SwiftUI EventSnippetView, bringing the app's visual personality (cosmic gradient, star icon) into Siri.

### 22:30 - Delete events

DeleteEventIntent is the simplest, just the event plus an optional span for recurring events, and Siri automatically handles confirmation and disambiguation before deleting.

### 23:35 - Next steps

Download the CometCal sample, browse the App Intents documentation for all schemas and domains, write tests with AppIntentsTesting, and watch "Explore advanced App Intents features for Siri and Apple Intelligence."

## Transcript

[00:07] Hi, I'm Justin, an engineer on the Swift Intelligence Frameworks team.
[00:11] Welcome to this code-along.
[00:13] In this video, I'll take an app and make it available to Siri, step by step.
[00:18] Imagine I start a conversation with Siri on my iPhone and ask:
[00:21] "Who's coming to my picnic?"
[00:23] Siri searches for the event, its attendees, and shows me the guest list.
[00:29] I realize it includes that one friend that's always late, so I say:
[00:33] "Move it to noon… actually 11:30 am".
[00:40] Siri asks to confirm the details, and I say:
[00:42] "sounds good, thanks".
[00:48] Siri makes the changes and renders a custom view.
[00:52] Now I need to update my friends:
[00:54] "Text everyone going to the picnic and let them know about the change using emojis".
[01:00] After double-checking the message, I say:
[01:02] "Send it".
[01:06] And just like that, Siri sends the message.
[01:09] Then I remember the event's note had a reminder
[01:11] to bring something important to the picnic.
[01:13] So I ask:
[01:14] "What did I need to bring to the picnic again?"
[01:18] Siri searches the event and finds a note to myself to bring a chocolate cake.
[01:22] I'm curious how much time I have to get ready, so I say:
[01:25] "How long will it take to drive there?"
[01:30] Siri finds the event's location, and gives me an estimate.
[01:34] This is how Siri can make everyday things effortless… simply with a conversation.
[01:39] That's the mission for today.
[01:41] I'll take an existing app and make it available to Siri.
[01:45] Siri is powered by Apple Intelligence, Apple's personal intelligence system.
[01:49] Developers integrate their apps with Apple Intelligence
[01:52] through the App Intents framework,
[01:54] so their app's content and actions become available within Siri
[01:57] and other system experiences.
[01:59] The companion video "Build intelligent Siri experiences with App Schemas"
[02:03] covers the concepts behind the framework
[02:05] and how Apple Intelligence and Siri work with your app's content and actions.
[02:10] If App Intents is new to you,
[02:12] the video "Get to know App Intents" covers the core fundamentals
[02:15] like intents, entities, and queries,
[02:17] and how they connect to system features like Siri and Shortcuts.
[02:21] I've been working on a sample project called CometCal.
[02:24] It's a SwiftUI calendar app with a fun cosmic twist,
[02:28] and the source code is available for download on the Apple Developer website
[02:31] for you to follow along.
[02:33] It does all the basics of a calendar app: showing today's events,
[02:37] viewing and editing them,
[02:39] creating more,
[02:41] and even managing different calendars.
[02:45] Right now, the only way to interact with it though is through the screen…
[02:49] but that's about to change!
[02:51] In this video, I'm going to update CometCal
[02:53] so that Siri can: understand the app's content and answer my questions.
[02:57] And take actions like updating an event… making Siri more helpful than ever.
[03:03] The first step is giving Siri an understanding of my app's content.
[03:07] Right now, Siri has no idea what a calendar
[03:09] or an event means inside CometCal.
[03:12] That's where App Schemas come in.
[03:13] App Schemas describe my app's content
[03:16] and actions in terms Siri can already understand.
[03:19] They define the structure of my entities, the parameters of my actions,
[03:22] and the outputs.
[03:24] No training phrases, no natural language processing on my end.
[03:28] App Schemas are organized into App Schema Domains.
[03:32] The calendar domain covers everything related to scheduling:
[03:35] events, calendars, attendees,
[03:38] and the actions that operate on them.
[03:40] Now that the groundwork is set… time to suit up, jump into Xcode,
[03:44] and start the countdown!
[03:46] CometCal already has a CalendarModel in its data layer,
[03:49] that's the SwiftData model for calendars,
[03:51] like the difference between a Personal calendar and a Work calendar.
[03:55] The goal is to create an app entity that represents it using App Schemas,
[03:59] so Siri can understand what a calendar is in this app.
[04:02] I'll create a new Swift file called CalendarEntity, and import AppIntents.
[04:11] Next, I'll type calendar_ in the editor.
[04:15] Xcode offers every schema in the Calendar domain, right in autocomplete.
[04:19] Since the goal is a calendar entity, I'll select calendar_calendar.
[04:25] The snippet fills in the structure:
[04:27] the @AppEntity macro, properties, DisplayRepresentation and query stubs.
[04:32] This is now a schematized entity, a type Siri can reason over.
[04:36] A few things to fill in.
[04:38] First, I'll set the id type to UUID to match the data model.
[04:44] To enable matching by meaning and not just text,
[04:46] I'll conform to the IndexedEntity protocol.
[04:49] Conforming to IndexedEntity allows my app
[04:52] to donate entities using the Spotlight index
[04:54] to get the benefits of semantic understanding.
[04:57] When an entity is donated, Siri can resolve it by name,
[05:00] by property, or by context,
[05:02] without requiring a custom property query.
[05:06] To keep things moving, I added ways to convert
[05:08] between the data model and the entity.
[05:11] The CalendarEntity's initializer maps from CalendarModel
[05:14] to pull out what the entity needs.
[05:16] And the convenience .entity property on CalendarModel
[05:19] produces a CalendarEntity using the initializer.
[05:23] I'll use this soon in places like the query to convert between the two.
[05:28] Next, I'll add a @Dependency property for the CalendarManager in the query.
[05:32] That's CometCal's data layer that handles all the SwiftData operations.
[05:37] The @Dependency property wrapper
[05:38] is how App Intents injects shared resources into intents and queries,
[05:42] so instead of creating new instances, it provides the same object I register once
[05:46] as I've done on the right.
[05:49] The CalendarManager is main-actor isolated,
[05:52] so I'll also annotate the query struct as @MainActor.
[05:55] I'll implement the method required by the EntityQuery protocol.
[05:59] This fetches calendars by ID using the CalendarManager dependency.
[06:04] Now, EntityQuery covers cases
[06:06] where the system already knows an entity's ID.
[06:09] But later, when creating events,
[06:11] the system will need to know which calendars are available
[06:13] so Siri can offer them as options.
[06:16] For that, I'll conform to EnumerableEntityQuery
[06:19] and add an allEntities method that returns all calendars.
[06:24] For the DisplayRepresentation,
[06:26] I'll set the title to the calendar title
[06:28] and the image to a system image of a calendar.
[06:31] Siri and Spotlight use this when displaying the entities.
[06:35] That's one entity ready for orbit… almost.
[06:38] There's one more piece that's easy to miss.
[06:40] IndexedEntity defines the shape of my indexed content,
[06:43] but entities still need to be donated.
[06:46] To do that, I'll open the CalendarManager file.
[06:49] Anytime calendars, or any indexed entity for that matter, are changed,
[06:53] the index needs to be updated.
[06:55] For that, I have a CSSearchableIndex instance
[06:58] initialized in the CalendarManager's initializer
[07:01] that uses a unique name for CometCal.
[07:04] In the createCalendar method, just before returning the new calendar,
[07:07] I'll donate the entity by calling indexAppEntities
[07:10] using the searchable index instance from before.
[07:14] Similarly, in the updateCalendar method, I'll index the updated calendar entity.
[07:21] And in the deleteCalendar method,
[07:23] I'll remove the entity from the index by calling deleteAppEntities,
[07:27] passing in the entity's id and type.
[07:32] I'll fire up the engines and give it a go…
[07:34] I'll open CometCal and create a new calendar called "Lunar Orbit Log"
[07:43] Then, I'll swipe down to search for "Lunar Orbit Log"…
[07:49] and there it is with the calendar icon and the title.
[07:52] With CalendarEntity working, the next two entities follow the same pattern,
[07:56] but each introduces something new and shiny.
[07:59] Here's a new file called AttendeeEntity with AppIntents already imported.
[08:03] Same pattern as before…
[08:05] type calendar_attendee and select the snippet.
[08:09] The familiar parts are the same…
[08:11] All of that is wired up off-camera so I can keep moving at light speed.
[08:14] Feel free to pause here and check the completed source code.
[08:17] Unlike CalendarEntity, AttendeeEntity conforms
[08:20] to the TransientAppEntity protocol instead of IndexedEntity.
[08:24] That's intentional.
[08:26] A transient app entity is one that represents a temporary entity
[08:29] that doesn't require a unique identifier and isn't meant to be queried.
[08:33] That's the right fit here.
[08:35] In CometCal, an attendee represents a person's participation in a specific event,
[08:39] not the person themselves.
[08:41] The same person can attend multiple events,
[08:43] and indexing each attendance separately
[08:45] would create duplicative results in Spotlight.
[08:48] Since attendees are always accessed through the event that holds them,
[08:51] there's no need for an independent look up path.
[08:54] TransientAppEntity makes that explicit… no query to write,
[08:58] no index to maintain.
[09:00] Attendees have properties that are required by the schema
[09:02] like the boolean property to tell whether this attendance is optional.
[09:07] One new item is the IntentPerson type…
[09:10] the system's standard way to represent a person
[09:12] with a name and contact information.
[09:15] This is useful when sharing this data between apps,
[09:18] like sending an attendee's email address to draft a message in the Mail app.
[09:22] The schema also includes two @AppEnum types.
[09:25] The schema defines the set of possible cases,
[09:28] and my app adopts the ones that apply.
[09:30] These are also schematized, so I'll create them quickly using code snippets.
[09:35] I'll use the calendar_attendeeStatus snippet for status.
[09:40] The snippet comes with all the cases the schema supports.
[09:43] CometCal's model already maps directly,
[09:45] so no changes are needed, but if an app uses different terminology,
[09:49] simply map the existing model to the schema's cases
[09:51] so Siri can recognize the shape.
[09:54] Similarly, I'll use calendar_attendeeType for the attendee type.
[09:59] The schema requires at least one case to describe what kind of attendee this is
[10:03] and since CometCal's attendees are all people, I'll add a person case.
[10:11] I'll fill in the types for status and type respectively.
[10:16] And that takes care of the AttendeeEntity.
[10:22] That's two entities in orbit. One more to launch.
[10:25] The calendar and attendee entities find their orbit with the next one…
[10:28] the gravitational center that pulls them all together...
[10:31] the EventEntity.
[10:33] The system's search index really shines for the event entity.
[10:36] When someone asks "When is my crew lunch?",
[10:38] Siri can search the title.
[10:40] When they ask "What events mention oxygen?",
[10:42] it can search the note content.
[10:45] People can ask questions about their data, and Siri answers directly.
[10:49] Here's EventEntity with the calendar_event snippet already applied.
[10:53] Just like CalendarEntity, the EventEntity conforms to the IndexedEntity protocol
[10:57] and includes the indexing in CalendarManager to take advantage of the semantic index.
[11:02] There's a lot here.
[11:04] The schema covers a wide range of properties.
[11:06] But don't panic, the same patterns from the previous entities apply.
[11:10] The main difference is the number and variety of parameters.
[11:14] To keep this mission on schedule,
[11:16] the familiar pieces are wired up off-camera.
[11:18] Feel free to pause and check the source code.
[11:21] The schema defines which properties are required and which are optional.
[11:25] The essentials like title or startDate are straightforward to wire up.
[11:29] Optional properties that my app doesn't use,
[11:31] like travelTime or virtualLocation,
[11:34] can simply stay unset.
[11:36] Properties that aren't part of the schema but exist on the data model,
[11:40] like isFavorite, can also be added to the entity.
[11:43] What makes this entity interesting is
[11:45] how it composes with the other entities built earlier.
[11:48] The calendar this event belongs to is a CalendarEntity…
[11:54] and the attendees is an array of AttendeeEntity.
[12:01] Siri understands these relationships with App Schemas.
[12:07] The recurrence property is also one worth quickly pointing out.
[12:12] It can be used to represent events that repeat,
[12:14] like a weekly workout or an important yearly anniversary.
[12:18] It uses Foundation's Calendar.RecurrenceRule type
[12:20] and converts to and from CometCal's simple frequency enum
[12:24] for cases like daily, weekly, monthly or yearly.
[12:30] As part of the schema,
[12:31] there are also union values for an event's location and alarms.
[12:36] A union value is a property that can hold one of several different types.
[12:40] For example, the location can be either a PlaceDescriptor
[12:44] from the GeoToolbox framework, or a String.
[12:47] Again, we can simply implement these via code snippets.
[12:53] Like so.
[12:54] For alarms, it can be either a Duration or a Date.
[12:58] Assign the properties to these types accordingly.
[13:06] Like the attendee, there are also schematized enums here
[13:09] like the EventEntityStatus.
[13:11] Both enums related to events come complete from the snippets,
[13:14] so I'll add those and wire them up.
[13:20] Lastly, assign the status property to the new status type.
[13:24] And with that, the content layer is fully fueled and ready for launch.
[13:29] Time to find out if this thing has liftoff!
[13:32] On the left is the detail view of the Meteor Shower Watch Party.
[13:36] The time, location, and note are all there on screen…
[13:40] But imagine I'm mid-conversation with Siri talking about meteors,
[13:43] and I suddenly remember about the party.
[13:46] Instead of leaving the conversation to open CometCal and find the details,
[13:50] I can just ask…
[13:51] "Is the Meteor Shower Party happening anytime soon?"
[13:59] "What's the weather like out there?"
[14:04] I can also switch to typing:
[14:07] "When is the peak viewing time?"
[14:14] I can also tap on the result to take me to CometCal.
[14:19] Siri answers every question using the app's content.
[14:22] No need for custom natural language... just entities and schemas.
[14:26] Now, you may have noticed
[14:27] that tapping the event from my conversation with Siri opens CometCal,
[14:31] but it just lands on the main screen.
[14:33] It doesn't navigate to the event like I would expect.
[14:36] Siri doesn't know how to open a specific event in the app yet.
[14:40] I'm going to take a short detour to make this experience even better.
[14:44] To get this working, here's an OpenEventIntent.
[14:48] It's a small intent that conforms to the system.open schema.
[14:51] It takes an EventEntity as its target
[14:54] and tells the NavigationManager to navigate to that event.
[14:57] The system calls this whenever someone taps an event result in Spotlight or Siri,
[15:02] or asks Siri to open one.
[15:08] And that's it!
[15:09] Now if I tap on an event…
[15:11] this time, CometCal opens straight to the detail view
[15:14] of my Meteor Shower Watch Party.
[15:16] That's the OpenIntent bridging the gap.
[15:19] Siri can now understand the app's content better than ever,
[15:23] so people can ask Siri about any of it.
[15:25] Not bad for three structs and filling out a few code snippets, right?
[15:29] There's one more thing I can do to make my conversation with Siri
[15:32] feel even more natural.
[15:33] When someone has a specific event on screen,
[15:36] they might want to say something like
[15:38] "email the people in this event" without having to say the event's title.
[15:42] That's onscreen awareness... and it takes just two view modifiers.
[15:46] In CometCal's CalendarListView, where it lists all of my events,
[15:50] I'll add an .appEntityIdentifier modifier to the list,
[15:53] passing in an EntityIdentifier for each of the event entities.
[15:57] This connects the list to its entities, so when someone is browsing the list,
[16:01] the system knows which events are on screen.
[16:04] In the event detail view, when a single event's details are on screen,
[16:08] I'll append a .userActivity modifier with an EntityIdentifier.
[16:12] This tells the system that one specific event is front and center
[16:16] so Siri can resolve this event to exactly the one being viewed.
[16:21] And that's it! Here's what it enables.
[16:24] Now that Siri can understand what's currently onscreen and open event entities,
[16:28] I'll ask Siri to open the event in a natural way:
[16:31] "Hey Siri, open that third event."
[16:37] Now that I am currently on the Meteor Shower Watch Party detail view,
[16:40] I'll try referring to this event rather than saying the entire title…
[16:44] "Hey Siri, email the people in this event
[16:47] and ask someone to bring chocolate and marshmallows."
[16:52] Siri can use it's understanding of the onscreen event
[16:54] to find the attendees and hand them off to Mail.
[16:58] Seriously… two modifiers…
[17:00] that's all it takes to connect what's on screen to the app's content.
[17:05] Siri can now talk about the content.
[17:07] But to truly take off, I'll give Siri the ability to act.
[17:11] Once again, App Schemas lead the way,
[17:13] and this is where things get really interesting.
[17:16] I'll start with creating events.
[17:18] Just like entities, intents use code snippets too.
[17:21] I'll find the calendar_createEvent snippet and select it.
[17:26] It scaffolds the intent with the @AppIntent macro,
[17:29] the schema, all the parameters the schema requires, and a perform stub.
[17:34] The parameters, from title to note,
[17:36] come from the schema and I can use them in the intent's perform logic.
[17:40] I'll start by filling in the types.
[17:43] Then I'll add a @Dependency
[17:45] for the CalendarManager to use in the perform method.
[17:48] In the perform method,
[17:49] I'll mark it @MainActor and set EventEntity as the return value type.
[17:55] The general pattern is straightforward:
[17:57] resolve the intent's parameters into something the data layer understands,
[18:01] perform the action, and return the result as an entity.
[18:05] For creating a calendar event,
[18:07] that means resolving the parameters
[18:08] like extracting the location from the union value,
[18:12] and converting recurrence if provided.
[18:15] I'll pass everything to calendarManager's createEvent method
[18:18] and return the result as an EventEntity.
[18:26] Here's what's remarkable.
[18:28] Because this conforms to an App Schema, Siri can handle all the heavy lifting.
[18:32] Interpreting language, asking for clarification, and confirming details…
[18:37] so people can just have a natural conversation with Siri.
[18:40] Time to take it for a launch…
[18:42] Imagine I want to create a new event,
[18:44] but I'm mid-spacewalk and my iPhone is floating just out of reach.
[18:48] Instead of grabbing it, I'll just ask Siri...
[18:51] "Hey Siri, create a new event in the Lunar Orbit Log."
[19:00] "Call it Zero Gravity Yoga for June 15th, 8am."
[19:05] Siri can resolve the title, the date, and the time of the new event.
[19:09] When it's done, the event is added to the calendar.
[19:14] Just like that, a few lines of code and the app works with Siri.
[19:18] That's the power of App Schemas.
[19:21] Now that events can be created with Siri,
[19:23] I'll keep the momentum going with updating events.
[19:26] Here's UpdateEventIntent,
[19:28] already filled out using the calendar_updateEvent snippet.
[19:32] The structure is similar to the create intent,
[19:34] but the key difference is that most parameters are optional
[19:37] since someone might only change one or two things.
[19:40] The event parameter is what Siri resolves; everything else is optional.
[19:44] The perform logic follows the same pattern: resolve each parameter if provided,
[19:49] then pass everything to the CalendarManager's updateEvent method
[19:52] and return the updated event.
[19:54] It might be more code than the create intent,
[19:56] but there's nothing completely new happening here.
[20:00] However, there's one important subtlety
[20:02] with optional parameters in update intents worth calling out.
[20:05] For example, when recurrence is nil,
[20:07] does that mean "don't change it" or "remove it"?
[20:11] A simple nil check doesn't tell me which case I'm dealing with.
[20:14] Zooming into the recurrence logic in the perform method,
[20:17] the @AppIntent macro wraps each property in an IntentParameter
[20:22] which exposes a valueState.
[20:23] This is how I tell the difference.
[20:26] .set with an actual value means a new value is provided.
[20:30] .set with a nil value means it's explicitly cleared.
[20:35] .unset means the parameter isn't part of the request.
[20:38] This pattern applies to any optional parameter
[20:41] where clearing the value is a meaningful action.
[20:44] Now that the update intent is wired up,
[20:46] I'll send a few commands into orbit:
[20:48] "Hey Siri, move this to 10 in the evening."
[20:55] "Yep, that's fine"
[21:00] "Also, change this to repeat weekly and move it to my Deep Space calendar"
[21:07] "Sounds good"
[21:11] "Actually, do not repeat this event"
[21:15] The detail view reflects every change.
[21:17] All from a few lines of code and an App Schema.
[21:21] That update works, but Siri displays a default result card.
[21:25] This is CometCal, it deserves something with more... atmosphere.
[21:30] By default, Siri builds the result card from the display representation.
[21:34] Snippet views let me replace that with a custom SwiftUI view.
[21:38] I've prepared a SwiftUI view that takes an EventEntity
[21:41] and lays out the details in a stellar way.
[21:44] You can get really creative here…
[21:45] but also remember to keep it simple and lightweight.
[21:49] To wire this all up, I'll open UpdateEventIntent.
[21:53] I'll add ShowsSnippetView to the perform method's return type.
[21:57] Then in the return statement, I'll pass the EventSnippetView.
[22:02] The same approach works for any other intent that returns a result,
[22:05] like the create intent.
[22:08] "Hey Siri, push the crew lunch out by an hour"
[22:17] I now get the new snippet!
[22:19] The cosmic gradient accent, dark blue background,
[22:22] the updated event details and a star icon…
[22:25] That's the app's personality shining through within Siri.
[22:29] That covers the update intent.
[22:30] The last action to wire up is delete, and it's the simplest of the three.
[22:35] Here's the DeleteEventIntent.
[22:37] This is pretty simple…
[22:38] just the event and an optional span for recurring events.
[22:42] The perform logic finds the event and deletes it.
[22:45] Siri automatically handles the confirmation dialog before anything is removed.
[22:53] Time to test the ejection sequence:
[22:56] "Siri, delete that party."
[23:03] "Yes, delete it."
[23:08] "Also, delete the event happening June 9th."
[23:14] "Oh… actually, never mind."
[23:19] Siri asks for confirmation before deleting any event,
[23:23] and also makes sure to disambiguate when more than one event matches.
[23:27] Three intents.
[23:28] Full event management with Siri.
[23:29] Mission accomplished!
[23:31] CometCal has gone from screen-bound to fully voice-piloted.
[23:35] A lot got built during this video.
[23:37] Here are some next steps for making your own apps work with Siri.
[23:41] Download the CometCal sample project and explore the full implementation.
[23:45] Browse the App Intents documentation
[23:47] to explore all the available App Schemas and domains
[23:51] For automated testing, check out this video to learn how to write tests for CometCal
[23:55] using the new AppIntentsTesting framework.
[23:58] And watch "Explore advanced App Intents features for Siri and Apple Intelligence"
[24:02] to go deeper into ways to refine how your app works with Siri
[24:05] that weren't covered in this video.
[24:07] You're now mission-ready to take your app to the final frontier.
[24:10] Thank you so much for following along!

## Code

Not available on page

<!-- CODEX_ANALYSIS_START -->
## Codex Analysis

## Purpose and Audience

This video is a practical code-along for making an existing SwiftUI app available to Siri through App Intents and App Schemas. The sample app, CometCal, is a calendar app, but the broader lesson applies to any app with structured content and actions that should be usable through Siri, Spotlight, and Apple Intelligence.

The intended audience is developers who already have app data models and user workflows, and want Siri to understand that data without building custom natural language parsing. It is especially relevant for productivity, scheduling, notes, task, CRM, health, travel, education, and enterprise apps where users naturally ask questions about app content or want to modify records by voice.

## Technologies and APIs

The core technology is the App Intents framework, specifically App Schemas. The video uses the Calendar schema domain to model calendars, events, attendees, and actions in terms Siri already understands.

Key APIs and concepts include:

- `@AppEntity` for exposing app data such as `CalendarEntity`, `AttendeeEntity`, and `EventEntity`.
- `@AppIntent` for exposing actions such as create, update, open, and delete event.
- `IndexedEntity` for durable entities that should be donated to the Spotlight semantic index.
- `TransientAppEntity` for nested or temporary values, such as attendees attached to an event.
- `EntityQuery` and `EnumerableEntityQuery` for fetching entities by ID and listing choices.
- `@Dependency` for injecting shared data-layer services like `CalendarManager`.
- `@MainActor` for safely calling main-actor-isolated app data APIs.
- `DisplayRepresentation` for how entities appear in Siri and Spotlight.
- `CSSearchableIndex`, `indexAppEntities`, and `deleteAppEntities` for keeping Spotlight indexed content current.
- `IntentPerson` for representing people in a system-readable way.
- `@AppEnum` for schema-aligned status, attendee type, event status, and recurring-event span values.
- `Calendar.RecurrenceRule` for repeat rules.
- Union values for schema properties such as location and alarms.
- `OpenIntent` / `system.open` for deep-linking from Siri or Spotlight results into app UI.
- `.appEntityIdentifier` and `.userActivity` with `EntityIdentifier` for onscreen awareness.
- `IntentParameter.valueState` for distinguishing unset optional parameters from explicit clearing.
- `ShowsSnippetView` and SwiftUI snippet views for custom Siri result cards.
- `AppIntentsTesting` as the suggested test framework.

The markdown’s `Code` section says code is not available on the page, so the code analysis is based on the transcript’s described snippets and implementation patterns rather than literal embedded source blocks.

## Developer Experience Impact

The main developer benefit is that App Schemas shift Siri integration from phrase design and NLP handling into typed Swift modeling. Developers describe their app’s entities and actions using schema-backed types, then Siri handles language interpretation, clarification, confirmation, disambiguation, and result presentation.

Xcode snippets are central to the workflow. Typing schema names such as `calendar_calendar`, `calendar_attendee`, `calendar_event`, `calendar_createEvent`, and `calendar_updateEvent` scaffolds the required structure. That reduces boilerplate and makes the implementation feel like mapping existing models into known system shapes.

The session also shows a maintainable architecture: keep the app’s real data logic in managers such as `CalendarManager`, expose App Entities as adapters over SwiftData models, and let intents resolve parameters before calling existing app methods. This avoids duplicating business logic inside Siri-specific code.

## User Experience or Product Impact

For users, the app moves from being screen-bound to conversational. Siri can answer questions like who is attending an event, what a note says, when something happens, or where an event is located. Users can also create, update, open, and delete events by speaking naturally.

Spotlight indexing improves discovery beyond exact title matching. Because entities are donated semantically, Siri can resolve entities by name, property, note content, or context. That enables questions like “What events mention oxygen?” or “What did I need to bring?”

Onscreen awareness improves conversational continuity. If an event is visible, users can say “this event” or “that third event” instead of repeating a full title. This is a meaningful UX improvement because it lets Siri operate in the same context the user is already viewing.

Custom snippet views let the app preserve brand and visual personality inside Siri responses while still returning structured results.

## Code Review and Adoption Guidance

Adopt the integration as a thin schema layer over existing models. The entity structs should map cleanly to the data model, while the intents should call existing create, update, delete, and navigation APIs rather than reimplementing persistence.

Be deliberate about `IndexedEntity` versus `TransientAppEntity`. Calendar and event records are durable, searchable entities, so indexing makes sense. Attendees in this sample are event-scoped participation records, so indexing them separately would create noisy or duplicate Spotlight results.

Review every indexed mutation path. If create and update call `indexAppEntities`, delete must call `deleteAppEntities`. Missing one path will cause stale Siri or Spotlight results.

For update intents, do not rely on simple optional checks. Use `IntentParameter.valueState` anywhere `nil` can mean either “leave unchanged” or “clear this value.” This is one of the most important correctness points in the session.

Keep snippet views lightweight. They should summarize intent results clearly and use app styling, but they should not become full app screens.

## App Integration Ideas

A calendar app can expose events, calendars, attendees, notes, recurrence, locations, alarms, and event management actions exactly as shown.

A task manager could expose tasks, projects, assignees, due dates, priorities, recurrence, and actions like create, reschedule, complete, reopen, or assign.

A CRM could expose contacts, companies, opportunities, meetings, notes, and actions like schedule follow-up, update deal stage, or summarize recent interactions.

A travel app could expose trips, reservations, passengers, places, departure times, and actions like open itinerary, change reminder, or answer “what hotel am I staying at?”

A health or fitness app could expose workouts, plans, appointments, metrics, and actions such as schedule session, update goal, or ask about recent activity.

Any app with detail pages should consider adding `OpenIntent`, `.appEntityIdentifier`, and `.userActivity` so Siri results and onscreen references resolve into the right in-app destination.

## Risks and Migration Notes

Schema adoption requires careful model mapping. App terminology may not match Apple’s schema terminology, so enum cases and properties need explicit translation.

Index maintenance is a source of bugs. Stale entities, deleted records still appearing in Spotlight, or incomplete indexed properties can produce confusing Siri answers.

Privacy and data sensitivity matter. Donating app content to system indexes should be limited to data that is appropriate for Siri and Spotlight discovery, especially for health, finance, enterprise, or private-note apps.

Concurrency must match the app’s data layer. The sample uses `@MainActor` because `CalendarManager` is main-actor isolated. Apps with background-safe stores should still be explicit about actor boundaries.

Optional update semantics need tests. Clearing recurrence, alarms, notes, locations, or attendees can be behaviorally different from omitting them.

The video is schema-domain specific. Apps outside the Calendar domain should first identify the closest available App Schema domain before creating custom shapes.

## Actionable Takeaways

Start by identifying your app’s durable entities and map them to App Schema entities.

Use `IndexedEntity` for searchable, persistent records and donate them through Spotlight on create and update.

Use `TransientAppEntity` for nested values that do not deserve independent search results.

Implement entity queries and display representations before adding actions.

Add an open intent so Siri and Spotlight results deep-link to the correct screen.

Add onscreen awareness with `.appEntityIdentifier` for lists and `.userActivity` for detail views.

Build create, update, and delete intents by resolving schema parameters into existing data-layer methods.

Use `valueState` for optional update parameters where clearing a value is meaningful.

Add custom snippet views only after the core entity and action behavior is correct.

Test Siri-facing behavior with `AppIntentsTesting`, especially entity resolution, indexing updates, optional parameter clearing, confirmation flows, and recurring-event behavior.
<!-- CODEX_ANALYSIS_END -->
