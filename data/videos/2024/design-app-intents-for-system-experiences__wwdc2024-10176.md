---
source_url: "https://developer.apple.com/videos/play/wwdc2024/10176/"
video_id: "wwdc2024-10176"
title: "Design App Intents for system experiences"
year: 2024
fetched_at: "2026-06-17T15:19:52+00:00"
---

# Design App Intents for system experiences

## Title

Design App Intents for system experiences

## Description

App Intents power system experiences in controls, Spotlight, Siri, and more. Find out how to identify the functionality that's best for App Intents, and how to use parameters to make these intents flexible. Learn how to use App Intents to allow people to take action outside your app, and see examples of when to navigate into your app to show contextual information.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2024/10176/4/A71031F6-5E78-4CA6-87CC-F203DCA5A133/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Intro | 0 | 110 | [Open](https://developer.apple.com/videos/play/wwdc2024/10176/?time=0) |
| 1:50 | Which App Intents to make | 110 | 233 | [Open](https://developer.apple.com/videos/play/wwdc2024/10176/?time=110) |
| 3:53 | Structuring App Intents | 233 | 559 | [Open](https://developer.apple.com/videos/play/wwdc2024/10176/?time=233) |

## Resources

- [Accelerating app interactions with App Intents](https://developer.apple.com/documentation/AppIntents/AcceleratingAppInteractionsWithAppIntents)
- [Creating your first app intent](https://developer.apple.com/documentation/AppIntents/Creating-your-first-app-intent)
- [Forum: Design](https://developer.apple.com/forums/topics/design?cid=vf-a-0010)
- [App Intents](https://developer.apple.com/documentation/AppIntents)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10176/4/A71031F6-5E78-4CA6-87CC-F203DCA5A133/downloads/wwdc2024-10176_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10176/4/A71031F6-5E78-4CA6-87CC-F203DCA5A133/downloads/wwdc2024-10176_sd.mp4?dl=1)

## Related Video Links

- **WWDC24**: [Bring your app to Siri](https://developer.apple.com/videos/play/wwdc2024/10133)
- **WWDC24**: [Bring your app’s core features to users with App Intents](https://developer.apple.com/videos/play/wwdc2024/10210)
- **WWDC24**: [What’s new in App Intents](https://developer.apple.com/videos/play/wwdc2024/10134)

## Summary

Not available on page

## Transcript

[00:07] Hi, my name is Ray and I'm a designer on the Apple design team.
[00:11] Today we'll cover how you can design great app intents.
[00:15] From setting a 5 minute timer in spotlight,
[00:18] to running a shortcut to create a new freeform board.
[00:22] App intents surface app functionality to the system outside of your app.
[00:27] In addition to spotlight, app intents open your app to system experiences,
[00:33] Including
[00:34] the action button,
[00:36] squeeze,
[00:37] widgets,
[00:39] controls,
[00:41] and Siri.
[00:43] App intents also appear as actions in the Shortcuts app,
[00:46] where people can explore, remix,
[00:48] and add them to create their custom shortcuts.
[00:52] There are currently hundreds of app intents from many apps,
[00:55] and here are just a few
[00:56] that have unlocked new experiences in the system beyond their app.
[01:01] With these app intents, you can create experiences across the Apple ecosystem
[01:05] that do more than ever before.
[01:07] But what does an app intent look like?
[01:10] Let's take a look at a finder app intent in shortcuts.
[01:14] An app intent consists of a summary of what it does, which starts with the app,
[01:19] followed by a verb, and includes the parameters
[01:22] that people need to fill out before the intent is run.
[01:26] App intents can be combined with other intents into shortcuts in novel ways,
[01:31] to create powerful new flows that they could not do alone.
[01:35] And with that, we have updated guidance on how you should design
[01:38] your app intents to work well across all of these experiences.
[01:42] We'll start with which functionality you should surface from your app.
[01:46] Then we'll get into the details on how to structure your app intents.
[01:50] Let's start with which app intents to make.
[01:53] Previously, app intents were meant to be the most habitual tasks in your app
[01:57] that could be useful outside of your app.
[01:59] This meant an app was expected to only have a few app intents.
[02:03] In iOS 18, we're changing this guidance to go beyond common functionality.
[02:08] Now, anything your app does should be an app intent.
[02:12] If you're creating app intents for the first time,
[02:15] you can still prioritize the most common habitual functionality in your app.
[02:20] However, it's important to keep in mind
[02:22] that there is a balance between a rich set of flexible app intents
[02:26] and unclear brittle app intents.
[02:29] To start,
[02:30] here are a few distinct types of intents.
[02:32] You'll find in the shortcuts app.
[02:35] Intents that start with these verbs are fundamental types of intents
[02:39] that you should start with
[02:40] when you're deciding which types of functionality in your app
[02:43] to surface in app intents.
[02:46] Next, avoid making several different intents for the same task.
[02:50] For example, if you're thinking about creating several app intents
[02:54] for opening different reminders,
[02:56] don't make one for each type of the same functionality.
[03:00] Instead, structure your app's functionality into a flexible intent,
[03:04] where the reminders are contained in the parameter.
[03:08] Another point to keep in mind
[03:09] is to avoid making app intents for specific UI elements.
[03:14] App intents should not exclusively trigger specific UI elements,
[03:18] such as tapping a cancel button, or swiping down on a platter.
[03:22] This is not expected, because it hides the task of the intent,
[03:26] resulting in unexpected behavior.
[03:28] Instead, make app intents that represent the underlying task people normally access
[03:33] using these UI elements, such as saving a draft or deleting a draft.
[03:39] Additionally, if your app supports live activities, audio playback, or recording,
[03:44] read app intents that make it possible to do these things from the background.
[03:48] This is great for simple intents that don't require further in app action.
[03:52] Now let's talk about how to structure your app intents,
[03:55] starting with parameter types.
[03:58] As we saw earlier, an app intent contains a parameter summary,
[04:01] which contains the inputs that your intent uses to run the task.
[04:06] For example, this camera intent opens your camera to a specific camera mode.
[04:12] Since the parameter can be changed to any of these camera modes,
[04:16] it's important to make sure the summary is always readable
[04:19] as a sentence, regardless of which mode you select.
[04:23] Parameter summaries are essential
[04:26] for people to understand what your app intent does
[04:29] when exploring in a shortcut store,
[04:31] while also maintaining readability when they configure the parameter.
[04:35] If your intent needs input,
[04:37] such as picking a number or entering text,
[04:39] choose from our library of built-in parameters.
[04:42] These are best for simple tasks, such as adding a date to a reminder.
[04:48] And if your parameter needs to contain options,
[04:50] that are not covered by the basics.
[04:52] Such as opening one of the tabs in your app.
[04:55] Use a static parameter to contain those tab options.
[04:58] The tab parameter now contains each of these tabs.
[05:02] If you have a parameter with options that change over time,
[05:06] such as including more notes folders, when someone adds them to the app.
[05:10] Create an app entity as a dynamic parameter
[05:13] to ensure this is updated with new options over time.
[05:17] When a parameter is optional,
[05:19] the intent will not ask follow up questions
[05:22] if you don't specify them up front.
[05:24] This behavior is preferred.
[05:26] For example, let's look at this notes app intent.
[05:30] It shows a folder in notes that you select.
[05:34] If you ran this intent, but you did not set a folder to open to,
[05:38] it will just open your notes to the folder's view,
[05:40] providing the full folder picking experience,
[05:43] instead of asking you which folder you want to open
[05:45] every time you run the intent.
[05:48] Optional parameters are great,
[05:50] because they allow your app intent to take action immediately,
[05:53] even if someone has not configured the parameter.
[05:56] However, if you feel your app intent is not helpful at all,
[05:59] unless the parameter is asked for every time, you can set it to "required."
[06:04] For example, a search mail intent requires the text input to be of any use.
[06:10] In this case, the text parameter is required.
[06:14] This means that every time someone runs your app intent,
[06:17] they will be asked a follow up question that you write.
[06:21] Keep these questions concise and clear, like the one you see here.
[06:25] Now, let's take a look at how you should structure an intent
[06:28] that changes the state that only has two states.
[06:32] For example, flashlight has an app intent called set flashlight,
[06:36] which is an intent that sets the flashlight on or off.
[06:40] Because the intent would only change between these two states,
[06:43] the intent should also support toggle as the default parameter.
[06:48] If you did not support toggle as a default parameter,
[06:51] every time someone runs the intent,
[06:53] they'll be asked to choose between turning the flashlight on or off.
[06:58] Instead, providing the toggle as default
[07:00] allows the intent to turn on or off the flashlight without needing to ask.
[07:06] Next, let's talk about when to open your app as part of your intent.
[07:10] Previously, app intent avoided opening apps into the foreground unless necessary.
[07:16] In iOS 18, opening your app is now a common behavior
[07:20] to show people that the intent has made a change in the app.
[07:24] Returning an open as part of your app intent
[07:27] gives people the option to see the change.
[07:30] There are two ways your app is opened as part of using an app intent.
[07:34] The first is if your app intent inherently functions to open to a particular view.
[07:40] For example, this clock app intent opens the stopwatch.
[07:45] When the intent is run, it opens the clock app to the stopwatch.
[07:49] If this is the case, you should conform your app intent
[07:52] to open intent as it inherently functions to open your app.
[07:56] The second case is if your app intent completes
[07:59] with a change in the app UI or shows search results.
[08:03] For example, if you have a create freeform board intent,
[08:06] it should finish running by opening the app
[08:09] to show that the new board was created.
[08:12] By opening the app directly to the new board in the app
[08:15] without any additional in app animations,
[08:18] you can quickly get started on your new freeform board.
[08:21] This behavior appears in the intent
[08:23] as an open when run toggle, which is default on.
[08:27] This gives people the choice to toggle off this behavior
[08:30] if they want to use your intent as part of a shortcut that does several things
[08:35] where they might want several intents to run
[08:37] without opening each app in the flow.
[08:40] Now you know the latest guidance on making great app intents.
[08:44] To recap,
[08:45] design powerful app intents that contain tasks that your app can do.
[08:50] Structure intents to be flexible and readable
[08:53] across many configurations and use cases.
[08:57] And lastly, give the option to toggle binary parameters
[09:01] or open your app when appropriate.
[09:04] To learn more about app intents, check out these talks.
[09:08] Thank you. And we can't wait to see your app intents.

## Code

Not available on page

<!-- CODEX_ANALYSIS_START -->
## Codex Analysis

## Purpose and Audience

This video teaches app teams how to design App Intents that work well across system experiences outside the app itself, including Spotlight, Siri, Shortcuts, widgets, controls, the Action Button, and squeeze interactions.

The audience is primarily iOS, iPadOS, and macOS app developers, plus product designers defining which app features should become reusable system actions. The key shift in iOS 18 is that App Intents are no longer only for a few habitual workflows. Apple’s guidance is now broader: anything meaningful your app can do should be considered for an App Intent, starting with the most common tasks.

## Technologies and APIs

The central technology is the App Intents framework. The video discusses:

- App Intents as system-visible actions for app functionality.
- Shortcuts integration, where intents can be discovered, configured, combined, and remixed.
- Parameter summaries, which make intents readable as natural sentences.
- Built-in parameter types for simple inputs like text, numbers, dates, and similar values.
- Static parameters for fixed app-defined options, such as app tabs or modes.
- App Entity parameters for dynamic values that change over time, such as folders, documents, boards, reminders, or app content.
- Optional parameters, which let an intent run immediately without follow-up questions.
- Required parameters, which force the system to ask a concise follow-up question before running.
- Toggle-style defaults for binary state changes, such as turning something on or off.
- App-opening behavior for intents that navigate to a specific view or show the result of a completed action.

The markdown file does not include code snippets, so the technical guidance is conceptual rather than implementation-specific.

## Developer Experience Impact

The biggest developer experience change is clearer prioritization. Instead of guessing which few workflows deserve App Intents, teams can model their app’s functional surface area as a set of reusable actions.

The video also improves implementation decision-making by separating intent design into practical choices:

- Use one flexible intent with parameters instead of many narrow duplicate intents.
- Model app content as dynamic entities when the available options can change.
- Prefer optional parameters when the app can provide a useful default or fallback UI.
- Use required parameters only when the intent cannot perform a meaningful action without input.
- Add foreground navigation when the result benefits from visible app context.

This makes App Intent design feel less like a Siri-only feature and more like a reusable app automation layer.

## User Experience or Product Impact

Well-designed App Intents let people act on app functionality without manually opening and navigating the app. This affects product experience across the system: users can run actions from Spotlight, Siri, Shortcuts, widgets, controls, hardware buttons, and other surfaces.

The transcript strongly emphasizes predictability. An intent should describe the underlying task, not mimic a UI gesture or button tap. For example, the intent should be “Delete Draft” or “Save Draft,” not “Tap Cancel.” This keeps system actions understandable when removed from the original app interface.

Flexible parameters also improve user experience. A single “Open Reminder” or “Show Folder” intent with a parameter scales better than many hardcoded variants. Optional parameters can also reduce friction by opening a reasonable app view instead of repeatedly asking the user for information.

## Code Review and Adoption Guidance

When reviewing App Intent additions, check whether each intent represents a real user task rather than a UI implementation detail. Reject intents that only expose gestures, buttons, or internal navigation mechanics.

Review parameter design carefully:

- The parameter summary should remain readable for every valid parameter value.
- Fixed option sets should use static parameters.
- User-created or changing app data should use App Entity-style dynamic parameters.
- Optional parameters should provide useful behavior when unset.
- Required parameters should have short, clear prompts.
- Binary actions should support a toggle-style default where appropriate.

Also check for duplicate intent sprawl. If multiple intents differ only by object, mode, tab, or destination, they probably belong as one parameterized intent.

## App Integration Ideas

A notes app could expose intents such as create note, append to note, open folder, search notes, pin note, or create checklist, using folders and notes as dynamic entities.

A task manager could expose create task, complete task, reschedule task, show list, assign tag, or search tasks. Lists, tags, projects, and saved filters should be dynamic parameters.

A media app could expose play playlist, start station, resume playback, search library, or toggle playback. Background-capable playback intents would be especially useful.

A productivity canvas app could expose create board, open board, duplicate board, add item, or search boards, then optionally open the app to the created or selected board.

A camera or creative app could expose open camera mode, start recording, create project, export item, or open recent project. Fixed modes can be static parameters, while projects and albums should be dynamic entities.

## Risks and Migration Notes

The main risk is creating brittle or confusing intents. Too many overly specific intents can make Shortcuts and system search harder to use. Too few intents can hide useful app functionality from system experiences.

Another risk is exposing UI mechanics instead of meaningful actions. Intents should survive UI redesigns because they represent app capabilities, not button locations or gestures.

Required parameters can also degrade the experience if overused. If an intent can reasonably open a picker, default view, recent item, or contextual destination, optional parameters may provide a smoother flow.

Foreground app opening should be intentional. It is appropriate when the intent’s purpose is navigation or when the user benefits from seeing the result, but users should retain control through “open when run” behavior when intents are part of larger shortcuts.

## Actionable Takeaways

Start by inventorying the real tasks your app performs, then prioritize common and habitual ones first.

Design flexible App Intents with parameters instead of creating many near-duplicate actions.

Make every parameter summary read naturally as a sentence across all supported values.

Use dynamic entities for user-created app content that changes over time.

Prefer optional parameters when the app can still do something useful without asking.

Use required parameters only when the intent cannot work without input.

Support toggle defaults for binary state changes.

Open the app when the intent is inherently navigational or when showing the result adds value.
<!-- CODEX_ANALYSIS_END -->
