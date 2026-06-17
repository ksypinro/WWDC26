---
source_url: "https://developer.apple.com/videos/play/wwdc2025/293/"
video_id: "wwdc2025-293"
title: "Enhance child safety with PermissionKit"
year: 2025
fetched_at: "2026-06-17T14:41:42+00:00"
---

# Enhance child safety with PermissionKit

## Title

Enhance child safety with PermissionKit

## Description

Discover how PermissionKit helps you enhance communication safety for children in your app. We'll show you how to use this new framework to create age-appropriate communication experiences and leverage Family Sharing for parental approvals. You'll learn how to build permission requests that seamlessly integrate with Messages, handle parental responses, and adapt your UI for child users. To get the most out of this session, we recommend first watching “Deliver age-appropriate experiences in your app” from WWDC25.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/293/4/3d149cec-af19-46df-9916-67a21d041047/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 160 | [Open](https://developer.apple.com/videos/play/wwdc2025/293/?time=0) |
| 2:40 | Meet PermissionKit | 160 | 206 | [Open](https://developer.apple.com/videos/play/wwdc2025/293/?time=160) |
| 3:26 | Tailor your UI for children | 206 | 278 | [Open](https://developer.apple.com/videos/play/wwdc2025/293/?time=206) |
| 4:38 | Create an “ask” experience | 278 | 422 | [Open](https://developer.apple.com/videos/play/wwdc2025/293/?time=278) |
| 7:02 | Parent/guardian responses | 422 | 627 | [Open](https://developer.apple.com/videos/play/wwdc2025/293/?time=422) |
| 10:27 | More ways to keep kids safe | 627 | 697 | [Open](https://developer.apple.com/videos/play/wwdc2025/293/?time=627) |

## Resources

- [Design safe and age‑appropriate experiences for your apps and games](https://developer.apple.com/kids/)
- [Declared Age Range](https://developer.apple.com/documentation/DeclaredAgeRange)
- [PermissionKit](https://developer.apple.com/documentation/PermissionKit)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/293/4/3d149cec-af19-46df-9916-67a21d041047/downloads/wwdc2025-293_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/293/4/3d149cec-af19-46df-9916-67a21d041047/downloads/wwdc2025-293_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [Deliver age-appropriate experiences in your app](https://developer.apple.com/videos/play/wwdc2025/299)

## Summary

### 0:00 - Introduction

PermissionKit is a new framework for iOS, iPadOS, and macOS 26 that streamlines permission requests and facilitates Messages conversations between children and their parents or guardians for new communication approvals.

### 2:40 - Meet PermissionKit

With PermissionKit, children can request permission from their parents or guardians within the Messages app to communicate with new people online. The framework leverages Family Sharing groups and requires Communication Limits to be enabled. It's designed to help developers create safer communication experiences for children within their apps, by facilitating open conversations between kids and their parents about online interactions.

### 3:26 - Tailor your UI for children

PermissionKit helps make apps age-appropriate. For the Landmarks example app, a new chat feature hides content coming from unknown senders for children. Use the Communication Limits 'knownHandles(in:)' method to check if the system or your database recognizes the handles, and only show content to children from known handles.

### 4:38 - Create an “ask” experience

Create permission questions for children to send to parents. These questions include topics, such as communication, that detail the person the child wants to contact (handle, name, image) and the communication method (message, call, video). Initialize a 'PermissionQuestion' with a 'CommunicationTopic' and then create a 'CommunicationLimitsButton' to trigger a system prompt, enabling the child to send the request to their parents for approval via Messages. UIKit and AppKit apps can start the ask flow on the child's device with the Communication Limits singleton.

### 7:02 - Parent/guardian responses

Upon receiving a parental response within Messages, the app launches in the background on the child's device. The app then obtains an 'AsyncSequence' from the Communication Limits singleton to monitor permission updates. When the system receives a response, the app updates its UI or databases accordingly. In the Landmarks app example, the app hides message previews and content coming from unknown handles from children until parental permission is granted. Children can request permission to communicate with new contacts, and parents can review and approve or decline these requests from their Messages app. The child's app is then notified of the parent's decision, enabling the child to see and respond to messages if approved.

### 10:27 - More ways to keep kids safe

There are new APIs and frameworks to enhance child safety in apps by detecting nudity in live streams, verifying user ages, and enabling parental controls. Determine user ages, adapt app UIs, and implement PermissionKit to create age-appropriate and safe experiences for children.

## Transcript

[00:07] Hi, I’m Andrew, an engineer on the family team.
[00:10] Welcome to “Enhance child safety with PermissionKit.”
[00:14] A parent’s most important responsibility is to keep their children safe.
[00:19] In a digital environment, keeping children safe begins with a conversation
[00:22] between a child and their parents and guardians.
[00:25] That’s especially true when it comes to who the child communicates with online.
[00:30] Starting that conversation from an app can be difficult
[00:33] and involves a significant amount of technical overhead.
[00:36] The best place for parents to communicate with their child
[00:39] is somewhere they're already communicating: Messages.
[00:42] In iOS, iPadOS, and macOS 26, you can help start a conversation in Messages
[00:48] between a child and their parents using PermissionKit.
[00:52] With PermissionKit, children can ask their parents
[00:55] to communicate with someone new.
[00:58] In this video, I’ll start by introducing you to the new PermissionKit framework.
[01:02] Then, I’ll show you how you can adapt your app’s UI
[01:05] with child safety in mind by using this new API.
[01:09] Next, I’ll explain how to create a communication permission question
[01:12] that a child can ask their parents and guardians right in Messages.
[01:17] Finally, I’ll show you how to listen for and respond to answers
[01:21] from parents and guardians.
[01:23] This video assumes that your app has communication functionality,
[01:26] and that you already have a way to determine the age
[01:29] or age range of each of your users.
[01:32] The PermissionKit API I’m about to show should only be used
[01:35] when you know the current user is a child.
[01:38] If you don’t already have your own account systems
[01:40] to determine if the current user is a child,
[01:43] use the new declared age range API.
[01:46] Parents can allow their kids to share the age range
[01:48] associated with their child accounts,
[01:51] which can then be requested through the declared age range API.
[01:55] Watch “Deliver age appropriate experiences in your app” from WWDC25 for more details.
[02:02] Here are a few other things to consider
[02:05] when deciding if PermissionKit is right for your app.
[02:08] PermissionKit leverages users’ Family Sharing group to connect children
[02:13] with their parents and guardians.
[02:15] This means that users must be part of a Family Sharing group
[02:18] to realize the full potential of PermissionKit.
[02:22] If the child is not part of a Family Sharing group when a request is made,
[02:25] the API will return a default response.
[02:28] Additionally, the parents or guardians must
[02:30] enable Communication Limits for the child.
[02:33] The API will also return a default response
[02:35] if Communication Limits is not enabled.
[02:39] Let me start by introducing you to PermissionKit.
[02:43] PermissionKit is a new framework that provides you a quick and easy way
[02:48] to create consistent, first-class permission experiences,
[02:51] between a requester and permission authorities.
[02:55] In iOS, iPadOS, and macOS 26, you can help keep children safe online
[03:00] by adopting PermissionKit.
[03:03] PermissionKit can be used to start a conversation in Messages between
[03:07] a child and the parents and guardians in their Family Sharing group.
[03:11] In your app, children can request to communicate with someone new
[03:15] over Messages.
[03:17] Parents have the opportunity to approve or decline their child’s request to
[03:21] communicate directly within the resulting Messages conversation.
[03:26] Now I’ll talk about how to adopt PermissionKit,
[03:28] starting with how to make your UI age appropriate.
[03:31] Landmarks is an app for viewing and learning all about Landmarks.
[03:35] I’ll go over an example of adding a new chat feature to the app,
[03:38] so users can talk with each other about their favorites.
[03:42] Landmarks is an app made for all ages,
[03:44] So it’s a perfect fit for PermissionKit.
[03:48] For children, your app should hide content from unknown senders.
[03:52] Some examples include a preview for a message, profile pictures,
[03:57] and any other potentially sensitive content not suitable for children.
[04:03] One way this can be accomplished is by awaiting the knownHandles(in:) method
[04:07] of the CommunicationLimits singleton.
[04:10] Given a set of handles, this API will perform an optimized lookup
[04:14] and return a subset of those handles that are known by the system.
[04:17] This could be supplemented with information from your own databases.
[04:21] There’s no need to start fresh if this data is already
[04:23] available to you in your own systems.
[04:26] Then, determine if the handle or group of handles
[04:29] that the child is trying to interact with, contains only known handles.
[04:34] Only show the underlying content if the handles are known.
[04:39] Next, I’ll show you how to create and send a question
[04:41] so that the child can ask permission from their parents.
[04:44] PermissionKit provides a question abstraction,
[04:47] which contains all the details of a child’s permission request.
[04:51] Each question has with it a topic which further describes
[04:52] the question being asked.
[04:55] For example, a communication topic packages all the information about
[04:59] a person, or group of people, a child is trying to communicate with in some way.
[05:04] At a minimum, this information includes a handle for the person,
[05:08] specifically the person’s phone number, email address,
[05:11] or some other identifier, like a username.
[05:15] Now diving into the code.
[05:16] Create a permission question, passing in the unknown handles.
[05:23] You can also add metadata about specific handles.
[05:26] Prefer adding the most amount of metadata possible.
[05:29] Any metadata provided will be shown to parents and guardians by the system
[05:33] and can be used to help inform their decision
[05:35] to approve or deny their child’s request.
[05:39] To do this, create a CommunicationTopic.
[05:43] CommunicationTopic uses PersonInformation.
[05:46] PersonInformation has affordances for the handle, name, and an image.
[05:52] You can also optionally set actions on the topic.
[05:56] The chosen actions should correspond
[05:58] to how the child is attempting to communicate with the specified people.
[06:03] Depending on which actions you choose, the system will use specific verbiage
[06:07] when showing the request to the parent for review.
[06:11] In this example, I’m using message, but you can also provide call,
[06:15] video, and others.
[06:18] Finally,
[06:19] initialize your PermissionQuestion with your custom CommunicationTopic.
[06:24] Now, using the PermissionQuestion you created,
[06:27] initialize a CommunicationLimitsButton inside of your SwiftUI view.
[06:32] When the child taps your button, they’ll receive a system prompt,
[06:36] which allows them to choose to send the question
[06:38] to their parents and guardians in Messages.
[06:41] For UIKit apps, use the CommunicationLimits singleton
[06:44] to start the Ask Flow on the child’s device.
[06:47] You’ll need to pass in a UIViewController,
[06:50] which the system will use to present UI.
[06:53] You can also use the CommunicationLimits singleton to start the Ask Flow
[06:56] on the child’s device for AppKit apps.
[06:59] You'll just need to provide an NSWindow.
[07:02] And that's it for the asking experience.
[07:05] Now all that’s left is to handle the answers
[07:07] chosen by parents and guardians.
[07:09] When a parent responds inside Messages,
[07:12] your app will be launched in the background on the child’s devices.
[07:15] You’ll need to handle these responses as they’re received.
[07:19] Shortly after your app launches, obtain an AsyncSequence
[07:23] from the CommunicationLimits singleton and iterate over it on a background task
[07:27] so that your app is always informed of permission updates.
[07:31] When a response is received, this is an opportunity
[07:34] to update your UI or post new data to your own databases.
[07:39] And that’s it. Really.
[07:41] Now I’ll put it all together and go over how it works in Landmarks.
[07:46] The device on the left is the child’s device,
[07:48] and the device on the right is a parent’s device.
[07:51] Here in Landmarks on the child’s device, we’re on the new chats view that I added.
[07:56] The message previews for all of the unknown handles
[07:59] are hidden from the child by default.
[08:02] Tapping into one of the conversations shows that
[08:05] the message content is hidden from the child
[08:07] and that they’re unable to respond without first
[08:10] asking their parents and guardians for permission.
[08:14] When the child taps the communication limits button, an alert is shown.
[08:18] This alert allows them to confirm they’d like
[08:20] to send their parents and guardians a message.
[08:23] Alternatively, they can get approval from their parent or guardian in-person
[08:26] using the Screen Time passcode.
[08:29] If the child taps the Ask option in the alert,
[08:32] a Messages Compose window is presented,
[08:34] with the parents and guardians from the child’s Family
[08:36] Sharing group prefilled in the To field, and the question staged in the text view.
[08:43] The child can optionally add a name for this person
[08:45] by tapping the Add or Edit Name button.
[08:48] If you provide metadata for the person via the previously discussed
[08:52] PermissionQuestion API, that metadata will appear here.
[08:57] This metadata will be shown to parents and guardians
[08:59] when they review the request on their devices.
[09:02] Once the child taps the send button, the question will send to
[09:05] their parents and guardians just like any other iMessage.
[09:10] Now directing attention to the parent device,
[09:12] the parent received the question from their child in Messages.
[09:16] Parents can either decline directly from the bubble,
[09:18] or they can choose to review this ask.
[09:23] If they review, they’ll see additional context about this ask,
[09:26] and they can either choose to approve or decline.
[09:30] Regardless of what the parent chooses, the child will automatically
[09:33] receive a notification informing them of their parent's choice.
[09:37] At the time the notification is delivered to the child, the parent’s choice
[09:41] will also be delivered directly to your app in the background.
[09:45] Respond to this choice by, for example, updating your UI and local caches,
[09:50] or by posting information to your servers.
[09:53] Now that the parent has approved,
[09:55] the child can see and respond to messages from this person in Landmarks.
[10:00] Now that you know how to adopt PermissionKit, here are some other
[10:03] things to consider for enhancing child safety in your app.
[10:07] Use PermissionKit as a launchpad to add similar experiences
[10:10] outside of Apple’s platforms, like your app’s website, by persisting information
[10:15] obtained from PermissionKit to your own servers.
[10:18] And don’t stop at PermissionKit.
[10:20] Determine if your app is a good fit
[10:21] for our other family and child safety API offerings.
[10:26] For example, here are more ways to keep kids safe using our APIs.
[10:32] The new Sensitive Content Analysis API
[10:34] expands communication safety to protect kids by detecting
[10:37] and blocking nudity in live streaming video calls.
[10:40] The new Declared Age Range API allows you to build safe,
[10:44] age-appropriate experiences for kids.
[10:47] The Screen Time framework gives you the tools you need to help parents
[10:50] and guardians supervise their children’s web usage.
[10:53] And the Family Controls framework
[10:55] helps apps provide their own parental controls.
[10:59] Now that you know how to improve child safety in your app using PermissionKit,
[11:03] here’s what to do next.
[11:05] Start by determining the age range of each of your users,
[11:08] either by using data from your own servers
[11:11] or the new Declared Age Range API.
[11:13] Then, adapt your app’s UI with children in mind.
[11:17] From there, adopt PermissionKit.
[11:20] Create the questions to ask and respond to parent and guardian answers.
[11:25] Thanks for giving me permission to introduce you to PermissionKit.

## Code

### 4:03 - Tailor your UI for children

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/293/?time=243)

```swift
import PermissionKit

let knownHandles = await CommunicationLimits.current.knownHandles(in: conversation.participants)

if knownHandles.isSuperset(of: conversation.participants) {
    // Show content
} else {
    // Hide content
}
```

### 5:15 - Create a question

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/293/?time=315)

```swift
import PermissionKit

var question = PermissionQuestion(handles: [
    CommunicationHandle(value: "dragonslayer42", kind: .custom),
    CommunicationHandle(value: "progamer67", kind: .custom)
])
```

### 5:38 - Create a question - additional metadata

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/293/?time=338)

```swift
import PermissionKit

let people = [
    PersonInformation(
        handle: CommunicationHandle(value: "dragonslayer42", kind: .custom),
        nameComponents: nameComponents,
        avatarImage: profilePic
    ),
    PersonInformation(
        handle: CommunicationHandle(value: "progamer67", kind: .custom)
    )
]

var topic = CommunicationTopic(personInformation: people)
topic.actions = [.message]

var question = PermissionQuestion(communicationTopic: topic)
```

### 6:25 - Ask a question - SwiftUI

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/293/?time=385)

```swift
import PermissionKit
import SwiftUI

struct ContentView: View {
    let question: PermissionQuestion<CommunicationTopic>

    var body: some View {
        // ...
        CommunicationLimitsButton(question: question) {
            Label("Ask Permission", systemImage: "paperplane")
        }
    }
}
```

### 6:43 - Ask a question - UIKit

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/293/?time=403)

```swift
import PermissionKit
import UIKit

try await CommunicationLimits.current.ask(question, in: viewController)
```

### 6:54 - Ask a question - AppKit

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/293/?time=414)

```swift
import PermissionKit
import AppKit

try await CommunicationLimits.current.ask(question, in: window)
```

### 7:19 - Parent/guardian responses

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/293/?time=439)

```swift
import PermissionKit
import SwiftUI

struct ChatsView: View {
    @State var isShowingResponseAlert = false

    var body: some View {
        List {
           // ...
        }
        .task {
            let updates = CommunicationLimits.current.updates
            for await update in updates {
                // Received a response!
                self.isShowingResponseAlert = true
            }
        }
    }
}
```
