---
source_url: "https://developer.apple.com/videos/play/wwdc2025/260/"
video_id: "wwdc2025-260"
title: "Develop for Shortcuts and Spotlight with App Intents"
year: 2025
fetched_at: "2026-06-17T15:19:52+00:00"
---

# Develop for Shortcuts and Spotlight with App Intents

## Title

Develop for Shortcuts and Spotlight with App Intents

## Description

Learn about how building App Intents that make actions available and work best with the new features in Shortcuts and Spotlight on Mac. We'll show you how your actions combine in powerful ways with the new Apple Intelligence actions available in the Shortcuts app. We'll deep-dive into how the new “Use Model” action works, and how it interacts with your app's entities. And we'll discuss how to use the App Intents APIs to make your actions available in Spotlight.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/260/8/8d3b0b9e-3bdb-4661-b333-069c3612b565/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 76 | [Open](https://developer.apple.com/videos/play/wwdc2025/260/?time=0) |
| 1:16 | Use Model | 76 | 700 | [Open](https://developer.apple.com/videos/play/wwdc2025/260/?time=76) |
| 11:40 | Spotlight on Mac | 700 | 1038 | [Open](https://developer.apple.com/videos/play/wwdc2025/260/?time=700) |
| 17:18 | Automations on Mac | 1038 | 1136 | [Open](https://developer.apple.com/videos/play/wwdc2025/260/?time=1038) |

## Resources

- [Human Interface Guidelines: App Shortcuts](https://developer.apple.com/design/human-interface-guidelines/app-shortcuts)
- [App Shortcuts](https://developer.apple.com/documentation/AppIntents/app-shortcuts)
- [App Intents](https://developer.apple.com/documentation/AppIntents)
- [Soup Chef: Accelerating App Interactions with Shortcuts](https://developer.apple.com/documentation/SiriKit/soup-chef-accelerating-app-interactions-with-shortcuts)
- [Donating Shortcuts](https://developer.apple.com/documentation/SiriKit/donating-shortcuts)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/260/8/8d3b0b9e-3bdb-4661-b333-069c3612b565/downloads/wwdc2025-260_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/260/8/8d3b0b9e-3bdb-4661-b333-069c3612b565/downloads/wwdc2025-260_sd.mp4?dl=1)

## Related Video Links

- **WWDC23**: [Design Shortcuts for Spotlight](https://developer.apple.com/videos/play/wwdc2023/10193)
- **WWDC23**: [Spotlight your app with App Shortcuts](https://developer.apple.com/videos/play/wwdc2023/10102)

## Summary

### 0:00 - Introduction

The App Intents framework enhances app visibility across Apple platforms, enabling people to integrate app features into Shortcuts and Spotlight. The Shortcuts app automates tasks by connecting apps, and Apple Intelligence is now integrated to simplify shortcut creation. You can adopt App Intents to make your apps work with Shortcuts and Spotlight; new features include running Shortcuts from Spotlight on Mac and utilizing Apple Intelligence models in shortcuts.

### 1:16 - Use Model

The new Use Model action in Shortcuts streamlines complex tasks using language models. People can choose from server-based, on-device, or ChatGPT models for various requests, such as filtering calendar events, summarizing web content, or organizing notes. The action can generate different output types, including Text, Dictionary, and Content from apps. Text output can be rich, so ensure your apps support attributed strings to preserve formatting. Dictionary output is useful for structured data, enabling tasks like extracting information from invoices and adding it to spreadsheets. Content from apps allows people to work with app entities defined using the App Intents Framework, facilitating seamless integration between different apps and the language models. The Shortcuts app's 'Find' action is commonly used to retrieve entities based on their properties. You can implement 'Find' actions by conforming to specific protocols or by associating app entity properties with Core Spotlight attribute keys. The 'Use Model' action allows people to interact with the model's output. For example, someone can extract ingredients from a recipe, then use the 'Follow Up' feature to modify the request, such as doubling the recipe, before saving the ingredients to a grocery list app.

### 11:40 - Spotlight on Mac

Spotlight on Mac is a powerful search feature that enables people to locate apps and documents across their system. This update introduces the ability to run actions directly from Spotlight, enhancing user efficiency. You can achieve this in your apps by adopting App Intents, which allow apps to display actions in Spotlight. To optimize the user experience, follow these best practices: Provide suggestions for filling in parameters. Implement search functionality. Support both background and foreground running options. Pair background intents with foreground intents to provide a seamless user flow.

### 17:18 - Automations on Mac

This Mac update introduces personal automations, enabling people to create shortcuts triggered by specific events like folder changes or Bluetooth connections. These automations can use existing iOS shortcuts and intents from macOS apps, enhancing system-wide efficiency. Optimize your apps for Spotlight and Shortcuts, allowing for richer text integration and more intelligent actions.

## Transcript

[00:06] Hi, I’m Ayaka and I’m a member of the Shortcuts team.
[00:10] Welcome to Develop for Shortcuts and Spotlight with App Intents.
[00:15] The App Intents framework gives your app’s features more visibility
[00:18] across our platforms, by letting people use core functionality
[00:22] from your app in places like Shortcuts and Spotlight.
[00:25] The Shortcuts app lets people connect different apps and their actions together,
[00:29] to make the everyday a bit more fast and fluid.
[00:33] You can use Shortcuts to automate repetitive tasks
[00:35] and connect to other functionality from different apps.
[00:38] For example, to save a recipe from Safari to a note in the Notes app.
[00:43] This year, we’re bringing the power of Apple Intelligence into Shortcuts
[00:46] to make weaving these actions together easier, and even a bit more fun.
[00:50] You can also now run Shortcuts actions, including your app’s actions,
[00:54] right from Spotlight on Mac.
[00:57] Today, we’ll cover how you can adopt App Intents to make your app work great
[01:01] with both Shortcuts and Spotlight.
[01:04] We’ll start by introducing the new Use Model action,
[01:07] which allows people to use Apple Intelligence models
[01:09] in their shortcuts.
[01:11] We’ll then do a deep dive into how this action works,
[01:14] along with new ways to run Shortcuts from Spotlight and Automations on Mac.
[01:18] Let's get started.
[01:20] This is the new Use Model action.
[01:23] It’s one of the many new Intelligent actions
[01:25] we added to Shortcuts this year.
[01:27] Alongside actions for Image Playground, Writing Tools, and more.
[01:31] With this new action, tasks that used to be tedious,
[01:35] like parsing text or formatting data,
[01:37] are now as simple as writing just a few words.
[01:40] You can choose a large server-based model on Private Cloud Compute
[01:43] to handle complex requests while protecting your privacy,
[01:47] or the on-device model to handle simple requests
[01:49] without the need for a network connection.
[01:52] You can also choose ChatGPT if you want to tap into
[01:55] its broad world knowledge and expertise.
[01:58] For example, you can use a model to filter calendar events
[02:02] for the ones that are related to a specific trip,
[02:04] summarize content on the web, for example, to get the Word of the Day,
[02:08] and even keep you up to date on San Francisco’s food scene
[02:11] by asking ChatGPT what’s the latest.
[02:14] Here’s an example shortcut that uses a model.
[02:17] It’s a simple one that helps me organize the notes I take at work every day.
[02:21] It first gets the notes that I’ve created today,
[02:23] loops through them, and uses the model with the request,
[02:26] “Is this note related to developing features for the Shortcuts app?”
[02:30] If the response is yes,
[02:31] it adds it to my Shortcuts Projects folder.
[02:34] Here, because I’m using the output from the model and an if action,
[02:38] which expects a Boolean input,
[02:39] the runtime will automatically generate a Boolean output type.
[02:43] Instead of returning text like,
[02:46] “Yes, this note seems to be about developing features for the Shortcuts app”
[02:49] which is helpful but a bit verbose and of the wrong type,
[02:52] the model returns a yes or no Boolean response,
[02:55] which I can then pass into the If action.
[02:59] If you need more control, you can always explicitly choose
[03:01] one of these built-in output types.
[03:04] For example, you might want to do this when testing out the action
[03:07] for a flow you have in mind
[03:09] before you know what action you want to connect the output into.
[03:12] Today, I want us to take a closer look at Text, Dictionary,
[03:16] and Content from your apps,
[03:17] and go over what you as a developer should do to make sure
[03:20] that the output from the model connects well with what your app accepts as input.
[03:25] Let’s start with Text.
[03:27] Text is the bread and butter of language models.
[03:30] At the surface, it might seem like the simplest and most humble option,
[03:34] but there’s actually a lot of complexity and richness to it.
[03:38] Literally.
[03:39] That’s because models often respond with Rich Text.
[03:43] For example, some portions of the response may be Bold or Italic.
[03:47] It might even contain a list or a table like this.
[03:51] If your app supports Rich Text content, now is the time to make sure
[03:55] your app intents use the attributed string type
[03:57] for text parameters where appropriate.
[04:00] An attributed string is a combination of characters, ranges, and a dictionary,
[04:04] that together define how the text should be rendered.
[04:08] By supporting Attributed string input,
[04:10] the output from the model can connect seamlessly and losslessly into your app.
[04:14] Let's see that in action.
[04:16] I have a shortcut here that uses ChatGPT to create a diary entry template
[04:20] for me to use in the Bear app.
[04:22] I’m asking the model to include a mood logging table
[04:24] for the morning, afternoon, and evening,
[04:26] and some space for reflecting on that day’s highlights.
[04:29] The shortcut then takes the output from the model and passes it
[04:32] to the Create Note action from the Bear app.
[04:34] Let me show you how this works by running it.
[04:42] And there is my new diary entry for today.
[04:45] It includes rich text formatting, like bolding important info,
[04:48] and it also includes the mood logging table like I requested.
[04:52] Highlights for today?
[04:53] How about “Recorded WWDC talk!”?
[04:59] Anyway, I’ll finish this journaling session later.
[05:02] Because the Bear app’s Create Note app intent supports Attributed string,
[05:07] it was able to take the Rich Text output from the model
[05:09] and present it losslessly in their app.
[05:13] If you want to learn more about supporting Attributed strings in your app,
[05:16] you’ll want to check out the “What’s New in Foundation” video
[05:18] and the Rich Text “Code-along” session.
[05:22] Next, let's take a look at Dictionary.
[05:24] The Dictionary output type is useful when you need multiple pieces of data returned
[05:29] from a single request in a structured format.
[05:32] For example, I might want to create a shortcut that looks
[05:34] at all the files in my invoices folder,
[05:37] extracts information like vendor, amount, and date from each item
[05:41] and adds it as a row to a spreadsheet so I can better track my finances.
[05:45] To do this, I can use the model to extract that info
[05:48] and tell exactly how I want the output Dictionary to be formatted.
[05:53] I can then use the values from the Dictionary in subsequent actions,
[05:56] like adding a row to a spreadsheet.
[05:59] Thanks to language models, I’m able to take unstructured data
[06:02] like the contents of a PDF, and transform it into exactly the structure I need
[06:06] to connect it to another action.
[06:09] Finally, let’s take a look at Content from your apps.
[06:12] Content from your apps are represented as app entities, defined by you,
[06:16] using the App Intents Framework.
[06:18] For example, a Calendar app might provide entities for Calendars and Events.
[06:23] If App Intents are the actions or verbs from your app,
[06:26] App Entities are the nouns.
[06:29] You can pass App Entities into the model too.
[06:33] If you pass in a list of entities like calendar events into the request,
[06:37] you’ll be presented with an extra option: The app entity type that you passed in.
[06:42] For example, if I pass in a list of calendar events,
[06:45] I can ask the model to filter the calendar events
[06:47] to only the ones related to a specific trip.
[06:51] Under the hood, the action passes a JSON representation
[06:54] of your entity to the model,
[06:56] so you’ll want to make sure to expose any information
[06:58] you want it to be able to reason over, in the entity definition.
[07:04] First, all entity properties exposed to Shortcuts will be converted to a string,
[07:08] and included in the JSON representation.
[07:11] The name provided in the type display representation
[07:14] will also be included, to hint to the model what this entity represents,
[07:18] like a Calendar Event.
[07:20] Lastly, the title and subtitle provided in the entity’s display representation
[07:24] will be included.
[07:26] Let's take a look at an example.
[07:30] In the simplified representation of a Calendar Event,
[07:33] the title of the event, start date, and end date will be included,
[07:36] as well as the type name provided by the type display representation,
[07:40] and the title and subtitle provided in the display representation.
[07:45] These strings defined on your entities are also displayed in the Shortcuts app
[07:48] when inspecting the properties of an entity
[07:50] that’s being passed into another action,
[07:52] so you’ll want to verify that they look good there too.
[07:56] Now that we know how to structure the entities,
[07:58] let’s make sure there’s a way to get these entities to pass into the model.
[08:02] In this case, the calendar entities to filter.
[08:06] In Shortcuts, the most common way to get entities is through a Find action.
[08:10] This type of action allows people to get entities from your app
[08:13] by using their properties as filters, like the start date of an event,
[08:16] or the calendar that it belongs to.
[08:19] You can create a Find action by implementing your own queries
[08:22] that conform to the Enumerable Entity Query
[08:25] and Entity Property Query protocols.
[08:28] Or, if you already donate your app entities to Core Spotlight
[08:31] by adopting the Indexed Entity protocol,
[08:33] you can adopt new APIs to associate your App Entity’s properties
[08:37] to their corresponding Spotlight attribute keys
[08:39] for the system to automatically generate a Find action.
[08:43] Let’s take a look at our Event Entity example from earlier.
[08:48] Here, I’ve already conformed Event Entity to the Indexed Entity protocol.
[08:53] The title, subtitle, and image from the display representation
[08:57] will automatically be associated with their respective Spotlight attribute keys.
[09:02] In order to associate properties from your entity
[09:05] to the corresponding attribute key on the Spotlight Entity,
[09:08] you can use the new indexing key parameter.
[09:11] Here, the event title property is being associated
[09:14] with the event title Spotlight attribute key.
[09:19] There are some cases where
[09:20] there isn’t an existing, corresponding attribute key.
[09:23] In those cases, you can use the custom indexing key parameter
[09:27] on the property to specify a custom key, like I did here with the notes property.
[09:32] And this is the Find action that will be available
[09:35] in the Shortcuts app, based on that Indexed Entity.
[09:38] You can also check out the App Intents Travel Tracking App
[09:41] available on “developer.apple.com” for another example.
[09:45] That’s everything you need to know about how to structure your app entities
[09:48] and provide them to the model.
[09:50] Now, let’s take a look at another thing people can do with the Use Model action.
[09:55] This action provides an option to “follow up” on the request
[09:58] so they can go back and forth with the model to get the output just right
[10:01] before passing it to the next action.
[10:04] Let me show you how I've been using this.
[10:06] As someone who’s been trying to cook more,
[10:08] I have a shortcut that lets me quickly extract the list of ingredients
[10:11] from a recipe using a model, and put it in my Grocery List in the Things app.
[10:16] By turning on the Follow Up toggle,
[10:18] I get the option to follow up on my initial request and make adjustments.
[10:22] For example, I can ask the model to make modifications
[10:25] to the recipe before saving the ingredients.
[10:28] Now, let’s go take a look at a pizza recipe
[10:30] I’ve had my eyes on in Safari.
[10:34] Here’s a recipe for some Neapolitan style pizza
[10:36] that a friend shared with me.
[10:38] This looks really good.
[10:40] So let me run my shortcut to save the ingredients in my Grocery List.
[10:49] Alright, so it looks like I’ll need 400g of zero zero flour,
[10:53] 100g of whole wheat flour, some yeast, salt.
[10:56] Okay, this looks great.
[10:58] I’m actually having a pizza party, so I’m going to want to make some extra.
[11:03] Here because I had Follow Up enabled,
[11:05] I’m presented with a text field to follow up.
[11:08] I’m going to request: “Double the recipe”.
[11:20] All right, so now I need;
[11:21] 800g of zero zero flour, 200g of whole wheat flour.
[11:25] Okay, this looks perfect!
[11:33] And here are the ingredients for my pizza party, in the Things app.
[11:37] And that’s your new Use Model action.
[11:40] Now let’s take a look at Spotlight on Mac.
[11:44] Spotlight lets you search for apps and documents across the system.
[11:48] This year, you can now run actions from your app
[11:50] directly from Spotlight on Mac!
[11:53] Your apps can show actions in Spotlight by adopting App Intents,
[11:56] just like what you do for Shortcuts.
[11:59] The best practices for how to design app intents for Shortcuts
[12:02] applies directly to Spotlight, including writing a great parameter summary.
[12:08] A parameter summary is a short, natural language representation
[12:11] of what the app intent does, including the parameters it needs to run.
[12:16] That same parameter summary is shown in the Shortcuts Editor
[12:19] when you create a shortcut.
[12:21] Spotlight is all about running things quickly.
[12:24] To do that, people need to be able to provide all the information
[12:28] your intent needs to run directly in Spotlight.
[12:31] Let me go over how to do that.
[12:34] First, the parameter summary,
[12:36] which is what people will see in Spotlight UI,
[12:38] must contain all required parameters that don’t have a default value.
[12:43] If you have an intent that doesn’t have any parameters like that,
[12:46] you don’t need to provide a parameter summary.
[12:48] Spotlight can fall back to showing the title of the intent instead.
[12:52] Secondly, you’ll want to make sure
[12:54] that the intent is not hidden from Shortcuts in Spotlight.
[12:57] For example by setting “is discoverable” to false
[12:59] or setting “assistant only” to true
[13:01] in your intent implementation.
[13:04] If you already adopted an intent for widget configuration
[13:06] that doesn’t have a perform method,
[13:08] that will also not show up in Spotlight.
[13:10] Let's take a look at a few examples.
[13:14] I have an intent here called Create Event Intent
[13:16] that people can use to create a new calendar event.
[13:19] It currently has three parameters, a title, start date, and end date.
[13:24] This intent will show up in Spotlight because all of its required parameters
[13:28] are present in the parameter summary.
[13:31] However, if I add a new Notes parameter as a required parameter
[13:35] without a default value and don’t add it to the parameter summary,
[13:38] the intent will no longer show up in Spotlight.
[13:42] But if I update the notes parameter to be optional,
[13:45] the intent will again show up in Spotlight.
[13:51] Alternatively, I could keep the parameter required
[13:53] and provide a default value, like an empty string in this case.
[13:59] For best practices on designing parameter summaries,
[14:01] like choosing which parameters to make optional,
[14:03] be sure to check out the Design App Intents
[14:05] for system experiences video.
[14:09] Once you’ve gotten your intent to show up in Spotlight,
[14:11] you’ll now want to optimize the user experience.
[14:15] This includes supporting suggestions, search by typing,
[14:18] and providing background and foreground running options.
[14:21] Let's take a look.
[14:23] When someone searches for and selects your intent in Spotlight,
[14:26] they need to fill out the required parameters before running the intent.
[14:30] In order to make this interaction quick,
[14:32] you should provide suggestions for how to fill in these parameters.
[14:36] There are a couple of protocols you can implement to do this.
[14:40] You can implement Suggested Entities as a part of the Entity Query protocol,
[14:44] or all entities as a part of the Enumerable Entity Query protocol.
[14:50] You should use suggested entities when there is a subset of a large
[14:53] or otherwise unbounded list of entities you want to suggest,
[14:56] for example, a list of calendar events in the coming day,
[14:59] instead of all events, past and present.
[15:02] All entities is great if the list of entities is smaller and bounded,
[15:06] for example, a list of timezones.
[15:09] You can also tag on-screen content by setting
[15:12] the App Entity Identifier property
[15:13] on NS user Activity
[15:15] to provide suggestions based on what content
[15:17] or entity that is currently active.
[15:19] For example, the detail view of a specific calendar event.
[15:23] For more details on that API, check out the session;
[15:26] “Exploring New Advances in App Intents.”
[15:30] Lastly, your intent can also adopt the Predictable Intent protocol
[15:34] so Spotlight can surface suggestions based on how that intent is used.
[15:38] Next, let's consider the experience
[15:40] when someone starts typing into a parameter field.
[15:43] If you already implemented suggestions, you’ll automatically get
[15:46] basic search and filtering functionality for the suggestions you provide.
[15:50] But in cases where there are more entities beyond the suggestions
[15:53] that someone might want to select,
[15:54] you should add deeper search support by implementing queries.
[15:59] You can implement the Entity String Query protocol
[16:01] or implement Indexed Entity as we walked through earlier.
[16:05] You can find an example implementation of Entity String Query
[16:08] in the App Intents Sample Code app available on “developer.apple.com”.
[16:13] And for details on how to implement Indexed Entity,
[16:15] check out the “What’s new in App Intents” talk from 2024.
[16:20] Next, let’s consider the experience of running the action.
[16:23] In the example of creating an event, sometimes people want the action
[16:27] to run entirely in the background for a quick in and out,
[16:29] but in other cases, it’s nice to see the created event in the app itself.
[16:34] To support both types of experiences,
[16:36] you can separate your intents where appropriate
[16:38] into background and foreground intents.
[16:41] For example,
[16:42] we could have a “create event” intent be a background intent,
[16:45] so that people can create calendar events in the background without opening the app.
[16:50] We can also have an “open event” intent that takes the app into the foreground
[16:54] by opening a specific event, which is a useful action on its own.
[16:58] We can then pair these two intents together
[17:00] by having the background intent return the foreground intent as an Opens Intent.
[17:05] In this case, the Create Event Intent
[17:07] can return an Open Event Intent as an Opens Intent.
[17:11] For more details on this, check out the “Dive into App Intents” video.
[17:16] And that's Spotlight on Mac.
[17:18] Now let’s put the spotlight on Automations.
[17:21] This year, we’re bringing personal automations to the Mac,
[17:25] with new automation types like folder and external drive automations
[17:29] built specifically for Mac,
[17:30] along with automation types you might already be familiar with from iOS,
[17:34] like Time of Day and Bluetooth.
[17:37] For example,
[17:38] I can now make it so that my invoice processing shortcut from earlier,
[17:41] runs every time I add a new invoice to a specific folder
[17:45] instead of having to run it manually.
[17:47] As long as your intent is available on macOS,
[17:50] they will also be available to use in Shortcuts to run
[17:53] as a part of Automations on Mac.
[17:55] This includes iOS apps that are installable on macOS.
[18:00] That adds Spotlight and Automations on Mac
[18:02] to the many ways you can run Shortcuts,
[18:04] including action button, control center, and much more.
[18:09] And with the addition of new intelligent actions like Use Model,
[18:12] the possibilities for how your app’s actions can be used
[18:15] across the system are endless.
[18:17] Let's wrap up with some next steps.
[18:19] First, expose content from your app as entities that work great in Shortcuts,
[18:24] including the new Use Model action.
[18:26] That means exposing find actions
[18:28] and making sure the entities expose key properties that you would want
[18:31] a model to be able to reason over.
[18:33] Next, use attributed strings to allow Rich Text to be passed into your apps,
[18:38] like what we saw with the Bear app demo.
[18:41] Last but not least, optimize your intents for Spotlight on Mac
[18:44] and make sure they look great in Shortcuts too.
[18:47] Thanks for watching.

## Code

Not available on page

<!-- CODEX_ANALYSIS_START -->
## Codex Analysis

## Purpose and Audience

This video is for app developers who want their app’s actions and content to work better across Shortcuts, Spotlight on Mac, and Mac automations through App Intents.

The core message is that App Intents are no longer just a Shortcuts integration point. They now make app functionality available to Apple Intelligence-powered shortcuts, direct Spotlight execution on Mac, and personal automations. The intended audience is developers who already expose or plan to expose app actions, entities, searchable content, or automation workflows.

## Technologies and APIs

The main technology is the App Intents framework, especially:

- `AppIntent` for exposing app actions.
- `AppEntity` for exposing app content as model-readable “nouns.”
- `EntityQuery`, `EnumerableEntityQuery`, `EntityPropertyQuery`, and `EntityStringQuery` for Find actions and search.
- `IndexedEntity` for Core Spotlight-backed entity indexing.
- Core Spotlight attribute key mapping through indexing keys and custom indexing keys.
- `AttributedString` for accepting rich text from model output.
- `PredictableIntent` for Spotlight suggestions.
- `NSUserActivity` app entity identifiers for suggesting currently visible content.
- `OpensIntent` patterns for pairing background actions with foreground follow-up actions.

The video also covers the new Shortcuts **Use Model** action, which can use Apple Intelligence models, Private Cloud Compute, on-device models, or ChatGPT. It supports inferred and explicit output types such as Boolean, Text, Dictionary, and app content represented by App Entities.

## Developer Experience Impact

The biggest developer-facing change is that well-modeled App Intents become useful in more system surfaces with limited additional work. A single strong App Intent implementation can serve Shortcuts, Spotlight, Apple Intelligence workflows, and Mac automations.

The Use Model action raises the value of good entity modeling. Developers need to expose enough entity properties for a language model to reason over them, because the system passes a JSON-like string representation of entity properties, type display names, titles, and subtitles to the model.

The transcript-described code examples focus on practical implementation details rather than a full embedded code section. The markdown’s `## Code` section says “Not available on page,” but the talk describes code patterns for:

- Conforming an event entity to `IndexedEntity`.
- Mapping entity properties to Spotlight attribute keys.
- Using custom indexing keys when no built-in Spotlight attribute matches.
- Ensuring required intent parameters appear in the parameter summary.
- Making parameters optional or giving defaults so Spotlight can show the intent.

## User Experience or Product Impact

For users, the feature set makes app actions faster to discover and run. Spotlight on Mac becomes an action launcher, not just a search UI. Users can create events, find content, process documents, or run app workflows without first opening the app.

The Use Model action improves product workflows by letting users bridge messy input and structured app actions. Examples include extracting invoice fields into a spreadsheet, turning recipe text into grocery items, filtering calendar events for a trip, summarizing web content, and creating rich diary templates.

Supporting `AttributedString` matters because model-generated text may include bold, italic, lists, or tables. Apps that only accept plain strings will lose formatting, while apps that accept attributed strings can preserve rich model output.

## Code Review and Adoption Guidance

Review App Intents with Spotlight eligibility in mind:

- Required parameters without defaults must appear in the parameter summary.
- Intents hidden from Shortcuts or marked assistant-only will not appear in Spotlight.
- Widget configuration intents without `perform` are not sufficient for Spotlight actions.
- Parameter summaries should read naturally and include the information needed to run quickly.

Review entity definitions with model use in mind:

- Expose only properties that are useful, accurate, and safe for model reasoning.
- Give entities clear type display representations.
- Make display titles and subtitles understandable in Shortcuts.
- Add Find actions through explicit entity queries or `IndexedEntity`.
- Use Core Spotlight mappings where possible, and custom indexing keys only when needed.

Review text parameters:

- Use `AttributedString` for note, document, message, journal, task description, or other rich text destinations.
- Keep plain `String` only where formatting would be irrelevant or harmful.

## App Integration Ideas

Calendar apps can expose events and calendars as entities, then support model-powered filtering such as “events related to my Tokyo trip” or “meetings that need follow-up.”

Notes and writing apps can accept rich model output as attributed strings for templates, summaries, outlines, tables, and formatted drafts.

Finance, scanning, or document apps can use Dictionary output workflows for invoice parsing, receipt extraction, expense categorization, and spreadsheet entry.

Task managers and grocery apps can accept structured content extracted from recipes, emails, web pages, or meeting notes.

Media, travel, CRM, and project management apps can expose searchable entities and Find actions so users can combine app data with model reasoning inside Shortcuts.

Mac productivity apps can add folder-triggered automations, such as processing dropped files, importing assets, tagging documents, or generating summaries when content appears in a watched directory.

## Risks and Migration Notes

The main risk is exposing weak or incomplete entity metadata. If key properties are missing, the model cannot reason well over app content. If too much sensitive data is exposed, shortcuts may pass unnecessary information into model workflows.

Spotlight eligibility can silently fail from intent design choices: missing required parameters in summaries, hidden intents, assistant-only configuration, or no `perform` implementation.

Rich text support may require migration from `String` to `AttributedString` in selected App Intent parameters. That should be done intentionally, especially where existing app logic assumes plain text.

Core Spotlight mappings need care. Built-in attribute keys should be preferred where they fit; custom keys should be stable and documented so generated Find actions remain predictable.

Foreground and background behavior should be separated deliberately. A quick background intent should not unexpectedly open the app, but a foreground intent should exist when users need to inspect or continue with created content.

## Actionable Takeaways

Audit your App Intents for Spotlight readiness on Mac.

Add or improve App Entities for core app content, with clear display representations and useful exposed properties.

Implement Find actions through entity query protocols or `IndexedEntity` plus Core Spotlight property mappings.

Use `AttributedString` for App Intent parameters that should accept rich model-generated text.

Provide suggested entities, all-entity lists, string search, or indexed search so Spotlight parameter entry feels fast.

Adopt `PredictableIntent` and `NSUserActivity` entity identifiers where contextual suggestions would improve action discovery.

Pair background intents with foreground `OpensIntent` flows when users may want both quick execution and a way to continue in the app.

Test your intents in Shortcuts, Spotlight on Mac, and Mac automations, because the same App Intent can now appear in all three contexts.
<!-- CODEX_ANALYSIS_END -->
