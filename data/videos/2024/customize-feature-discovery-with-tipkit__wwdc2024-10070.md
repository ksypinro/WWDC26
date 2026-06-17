---
source_url: "https://developer.apple.com/videos/play/wwdc2024/10070/"
video_id: "wwdc2024-10070"
title: "Customize feature discovery with TipKit"
year: 2024
fetched_at: "2026-06-17T14:50:04+00:00"
---

# Customize feature discovery with TipKit

## Title

Customize feature discovery with TipKit

## Description

Focused on feature discovery, the TipKit framework makes it easy to display tips in your app. Now you can group tips so features are discovered in the ideal order, make tips reusable with custom tip identifiers, match the look and feel to your app, and sync tips using CloudKit. Learn how you can use the latest advances in TipKit to help people discover everything your app has to offer.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2024/10070/5/8C64605E-ECD1-4D14-8B43-D7E3E751FAA3/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 78 | [Open](https://developer.apple.com/videos/play/wwdc2024/10070/?time=0) |
| 1:18 | Tip groups | 78 | 312 | [Open](https://developer.apple.com/videos/play/wwdc2024/10070/?time=78) |
| 5:12 | Reusable tips with custom identifiers | 312 | 505 | [Open](https://developer.apple.com/videos/play/wwdc2024/10070/?time=312) |
| 8:25 | Custom tip styles | 505 | 648 | [Open](https://developer.apple.com/videos/play/wwdc2024/10070/?time=505) |
| 10:48 | Sync tips with CloudKit | 648 | 885 | [Open](https://developer.apple.com/videos/play/wwdc2024/10070/?time=648) |

## Resources

- [Forum: App & System Services](https://developer.apple.com/forums/topics/app-and-system-services?cid=vf-a-0010)
- [TipKit](https://developer.apple.com/documentation/TipKit)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10070/5/8C64605E-ECD1-4D14-8B43-D7E3E751FAA3/downloads/wwdc2024-10070_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10070/5/8C64605E-ECD1-4D14-8B43-D7E3E751FAA3/downloads/wwdc2024-10070_sd.mp4?dl=1)

## Related Video Links

- **WWDC23**: [Make features discoverable with TipKit](https://developer.apple.com/videos/play/wwdc2023/10229)

## Summary

Not available on page

## Transcript

[00:06] Hi,
[00:07] my name is Jake
[00:08] and I am really excited to share some of the new ways
[00:11] you can customize TipKit
[00:13] to help people learn about your app's new and undiscovered features.
[00:17] TipKit is a framework that makes it easy to show tips in your app.
[00:21] It can teach someone about a brand-new feature
[00:23] or show a faster way to accomplish a task.
[00:26] TipKit lets you easily create tips
[00:28] and automatically manages their display states and history
[00:32] to ensure they are only shown in the right moments.
[00:35] TipKit also lets you control who should see your tips and when
[00:38] with eligibility rules and display frequency.
[00:41] And TipKit provides different presentation styles
[00:44] to best fit your app's UI
[00:45] and it's available on every platform.
[00:48] And now you can do even more
[00:50] to customize feature discovery
[00:51] so your tips feel integrated and seamless.
[00:55] In this video, I'll cover how to group tips together
[00:58] so features are discovered in the ideal order,
[01:01] show how to make tips reusable with custom tip identifiers,
[01:06] match tips to your app's look and feel with TipViewStyle,
[01:10] and sync the TipKit datastore using CloudKit
[01:13] so tip display states are shared across devices.
[01:17] But first,
[01:19] tip groups.
[01:20] Tip groups allow you to specify multiple tips
[01:23] and present them one at a time,
[01:24] either in a specific order
[01:26] or using the first tip eligible for display.
[01:30] We're going to update our app
[01:31] that helps backcountry hikers discover and navigate new trails.
[01:36] I recently added a compass control to our map
[01:38] with two features we're going to let people know about using tips.
[01:42] The first tip we want to create is about tapping the compass
[01:45] to show the current location on the map.
[01:48] So we'll make a new tip struct
[01:50] with a title, message, and image that describe the feature.
[01:55] Our second tip is for a gesture that is a little more hidden;
[01:59] our compass control can also be long pressed
[02:02] to rotate the map back to 0 degrees North,
[02:05] so we're going to add a tip about that feature too.
[02:09] And to display them,
[02:10] we're going to make two calls from the compass
[02:13] to TipKit's popoverTip view modifier.
[02:16] One for the showLocationTip,
[02:20] and another for the rotateMapTip.
[02:23] These popovers work great, but there's just one problem.
[02:27] Right now, we don't have control over the order our tips are presented in
[02:31] and we really want someone to know about the tap compass feature
[02:34] before showing a tip about long pressing the compass.
[02:37] So let's update this code to use a TipGroup.
[02:41] To control their display,
[02:43] we're going to add both of our compass tips to a TipGroup.
[02:47] We'll initialize it with an ordered priority.
[02:49] Using an ordered priority ensures that our RotateMapTip won't be displayed
[02:54] until the ShowLocationTip has been invalidated,
[02:57] either by the ShowLocationTip view being dismissed,
[03:00] or someone performing the show location tap gesture.
[03:04] And now we just need to update the compass's popoverTip view modifier
[03:08] to use the currentTip property
[03:10] to display our group's currently available tip.
[03:15] TipGroup's currentTip property can also be cast as a specific type
[03:19] to customize where a tip is presented.
[03:22] If we had separate buttons for both of our compass features,
[03:25] we could use currentTip as? ShowLocationTip
[03:29] to ensure that that tip's popover
[03:31] will only be presented from the first control.
[03:34] And the RotateMapTip popover will only be presented from the second.
[03:40] Now that we have both of our compass tips appearing in the correct order,
[03:44] there is only one thing left to add.
[03:47] We need to invalidate both of our tips
[03:49] when the features they describe are used.
[03:52] Invalidating a tip ensures that it will not be shown to someone
[03:55] that has already discovered its feature.
[03:58] Additionally, for TipGroups that use an ordered priority,
[04:01] a tip can only be displayed when all of the preceding tips
[04:04] have been invalidated.
[04:07] TipGroups can be configured with either an ordered or firstAvailable priority.
[04:12] An ordered priority,
[04:13] like the one used for our compassTips,
[04:15] is great for progressively teaching people about related features.
[04:20] The firstAvailable priority
[04:21] displays the first tip that has its display rules satisfied.
[04:25] This is useful if you have a view with multiple unrelated tips,
[04:29] but only want one to appear at a time.
[04:32] And TipGroups also work great with displayFrequency.
[04:35] Our backcountry trails app configures tips with a weekly displayFrequency.
[04:40] This allows trail seekers time to discover our compass's features on their own
[04:44] before showing them tips about it.
[04:47] TipKit's displayFrequency is an excellent way
[04:49] to avoid overwhelming people with too many tips
[04:52] the first time they launch your app.
[04:54] Tip groups are the perfect way to show tips one at a time
[04:58] and in the exact order you want them to be displayed.
[05:02] By using tip groups
[05:03] alongside display rules and display frequency
[05:06] you can progressively call out functionality
[05:08] without overburdening your app with too many tips.
[05:12] Now let's talk about making tips reusable with custom identifiers.
[05:17] A tip's status and rules are unique based on its identifier.
[05:22] Overriding a tip's default identifier
[05:24] allows you to reuse the same tip struct based on its content.
[05:29] Our backcountry trails app was recently updated
[05:31] with support for a new trail
[05:33] that we'd like to let people know about using tips.
[05:36] We'll start by creating a tip for the newly added Butler Fork trailhead
[05:40] with a message about where it's located.
[05:43] We're also going to include an action button
[05:45] so people can easily navigate to the new trail on our map.
[05:49] And because we only want this tip to appear
[05:51] for hikers that will find it most useful,
[05:53] we're going to add an event rule so the tip is only displayed
[05:56] if someone has visited the trail's region 3 or more times.
[06:01] And to show the tip,
[06:03] we just need to add an instance of it to our TrailList
[06:05] and display it using a TipView.
[06:08] We're also going to add an action handler,
[06:10] so the new trail can be highlighted when the Go there now button is tapped.
[06:16] But how well will this work if we add support
[06:19] for more new trails in the future?
[06:21] Uh-oh!
[06:22] Our TrailList code is going to be mostly tips
[06:25] if we continue adding new trails to our app.
[06:28] Also multiple tip views could appear at the same time,
[06:31] which would make it difficult for people to access the actual trail list.
[06:35] This approach isn't very scalable
[06:37] so let's update our code
[06:39] to make a reusable tip with a custom identifier.
[06:44] We'll start by defining a new tip
[06:46] that is created with a specific trail object
[06:48] and give it a message based on that trail's name and region.
[06:53] Next, let's add a custom ID for the tip based on the trail used to initialize it.
[06:59] By customizing that ID,
[07:00] each instance of our NewTrailTip will have a unique status
[07:04] and rules based on the trail they're describing.
[07:07] This will allow our tip to be re-displayed with a new trail
[07:10] even if it has been previously invalidated for a different trail.
[07:14] And to ensure these tips still only appear for hikers
[07:17] interested in the areas they describe,
[07:19] we're going to update our didVisit display rule
[07:22] so it's based on the region of the newly added trail.
[07:26] Now we just need to change our TrailList code
[07:28] to create a new tip based on the latest trail.
[07:32] This allows us to automatically display a tip
[07:34] anytime we add a new trail to our app.
[07:37] And because we're only creating a single instance of our tip
[07:40] we don't have to worry about
[07:41] multiple NewTrailTips appearing at the same time.
[07:45] Every tip has a persistent record based on its identifier,
[07:49] even if its never displayed.
[07:52] This allows TipKit to make tips eligible
[07:55] based on events that happen across multiple launches of your app.
[07:59] That's why when you specify a custom identifier
[08:01] it's important to base it on something concrete
[08:03] like a user ID or a trail name.
[08:07] By default, a tip's identifier will be the type name used to initialize it.
[08:11] Overriding that ID allows your tips to be reused based on their content.
[08:17] Custom identifiers are a great way to have TipKit reuse
[08:21] the same tip model for different tips.
[08:25] Next, let's talk about customizing the appearance of tip views.
[08:31] Tips have a great default presentation,
[08:33] but in some cases you may need deeper customization
[08:36] to better match your app's UI.
[08:39] For these tips,
[08:40] you can customize their appearance and behavior using TipViewStyle.
[08:45] We have these really beautiful photos for every trail we add to our hiking app
[08:49] and I think we should use the NewTrailTip to showcase them.
[08:53] So let's make a custom TipViewStyle
[08:55] and use each trail's hero image as the background
[08:58] and have the tip's title and message displayed in an overlay.
[09:03] For the title and message, we're going to use the properties
[09:06] from the makeBody function's configuration argument
[09:09] instead of the tip's instance values.
[09:12] This will allow any modifiers we apply to our TipView
[09:15] to work with the message and title in our custom style.
[09:20] And to apply it, we just need to call the tipViewStyle modifier.
[09:24] Now, our tip displays with the trail's gorgeous photo as its background.
[09:29] But our NewTrailTip also includes an action
[09:32] for quickly highlighting the trail on our map
[09:35] and I don't think we want to put a button on top of that photo.
[09:39] Instead, lets update our custom style to make the entire tip view tappable.
[09:46] We'll start by getting the NewTrailTip's action
[09:48] from the configuration argument.
[09:50] Now we just need to call the action handler
[09:52] when the tip view is tapped.
[09:54] Using the actions property from the configuration argument
[09:57] ensures the handler we created as part of our TipView
[10:00] will still be called when the action is performed.
[10:04] When creating a custom TipViewStyle,
[10:06] it's important to favor the properties from its configuration argument
[10:10] over the tip's instance values whenever possible.
[10:14] This allows the closures and modifiers applied to your TipViews
[10:17] to still be evaluated when using a custom style.
[10:21] Custom TipViewStyles also work great alongside other tip view modifiers
[10:25] like tipCornerRadius and tipBackground.
[10:28] And for apps that use UIKit or AppKit,
[10:31] there is a viewStyle property that can be set
[10:33] to change the style of TipUI and TipNSViews.
[10:37] By creating a TipViewStyle
[10:39] you can easily show tips with custom appearances and behaviors
[10:43] while still allowing TipKit's rules engine to handle their display and dismissal.
[10:49] And now, let's turn to CloudKit syncing.
[10:53] CloudKit improves your app's user experience
[10:55] by syncing the display states for tips
[10:58] and ensuring someone doesn't need to dismiss the same tip
[11:01] on more than one of their devices.
[11:03] Now that we've added some great tips to our backcountry trails app
[11:07] we should setup CloudKit syncing
[11:08] so our tips's statuses and rules can be shared.
[11:12] We'll start by adding iCloud
[11:13] to the Signing and Capabilities of our Xcode project.
[11:17] From there we'll turn on CloudKit under iCloud Services
[11:21] and create a new container for syncing our tips.
[11:24] We also need to add Background Modes
[11:26] and enable its Remote Notifications capability.
[11:29] This will allow TipKit to process remote changes in the background
[11:33] to ensure our app's trail tips
[11:35] always have the correct status and display state.
[11:39] For the last step,
[11:40] we just need to update our Tips configuration call
[11:44] to include the cloudKitContainer option and pass in our new container's ID.
[11:50] And that's it.
[11:51] Now our trail tips will stay in sync across devices
[11:54] so the same tip won't need to be dismissed multiple times.
[11:58] And because TipKit also syncs event and parameter values,
[12:01] the donations that allow our NewTrailTip to appear on one device
[12:05] will be shared,
[12:06] allowing it to be displayed on other devices.
[12:09] Tips in your app may only appear a few times
[12:11] before being invalidated.
[12:14] By persisting your tips,
[12:15] TipKit avoids loading their models into memory
[12:18] until they are ready to be displayed.
[12:20] And with CloudKit syncing, a tip's status and rules are shared
[12:24] so tips are not re-displayed on one device after being dismissed from another.
[12:29] TipKit also syncs events and parameters allowing you to create display rules
[12:33] based on event donations across multiple devices.
[12:37] And display count and duration values are also synced
[12:40] so tips that specify a MaxDisplayCount
[12:43] can be invalidated based on their total number of shared appearances.
[12:48] In some cases, you may want to use CloudKit syncing
[12:51] but still have certain tips that are unique on different platforms.
[12:55] For those, you can use UIDevice to create platform specific tip IDs
[13:00] that allow the same tip to be re-displayed on multiple devices.
[13:05] And for testing,
[13:07] TipKit's resetDatastore function will clear the local datastore
[13:11] as well as the CloudKit records for all of your tips.
[13:15] TipKit is built on top of the powerful persistence of SwiftData.
[13:20] This lets tip statuses, rules, parameters,
[13:23] and events retain their values across app launches.
[13:27] And with CloudKit syncing it's even easier to share these values between devices.
[13:33] TipKit has powerful tools to ensure your app's tips
[13:36] are only shown at the perfect time
[13:39] and to the audience that will find them most useful.
[13:42] Use TipGroup to allow your features to be discovered one at a time
[13:46] and in the ideal order.
[13:48] Tip groups work great alongside display rules and display frequency
[13:52] for customizing feature discovery in your app.
[13:55] And to learn more about creating display rules
[13:57] check out last year's WWDC video "Make features discoverable with TipKit".
[14:04] Custom identifiers provide an easy way to make reusable tip models
[14:08] so tips can be re-displayed based on their content.
[14:11] TipViewStyle can be used to create custom layouts
[14:14] and interactions for your tips so they always match your app's UI.
[14:18] And CloudKit can be used to sync TipKit's datastore across devices
[14:22] so your tips don't get re-displayed unnecessarily.
[14:26] On behalf of the entire TipKit team,
[14:28] I'd like to say thank you so much for joining me today
[14:31] and we can't wait to see how TipKit can help people discover your apps'
[14:35] great new features!

## Code

### 1:43 - Create new tips

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=103)

```swift
// Create new tips

struct ShowLocationTip: Tip {
    var title: Text {
        Text("Show your location")
    }

    var message: Text? {
        Text("Tap the compass to highlight your current location on the map.")
    }

    var image: Image? {
        Image(systemName: "location.circle")
    }
}
```

### 1:54 - Create new tips

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=114)

```swift
// Create new tips

struct ShowLocationTip: Tip {
    var title: Text {
        Text("Show your location")
    }

    var message: Text? {
        Text("Tap the compass to highlight your current location on the map.")
    }

    var image: Image? {
        Image(systemName: "location.circle")
    }
}

struct RotateMapTip: Tip {
    var title: Text {
        Text("Reorient the map")
    }

    var message: Text? {
        Text("Tap and hold on the compass to rotate the map back to 0° North.")
    }

    var image: Image? {
        Image(systemName: "hand.tap")
    }
}
```

### 2:09 - Show popover tips

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=129)

```swift
// Show popover tips

struct MapCompassControl: View {
    let showLocationTip = ShowLocationTip()
    let rotateMapTip = RotateMapTip()

    var body: some View {
        CompassDial()
            .popoverTip(showLocationTip)
            .popoverTip(rotateMapTip)
            .onTapGesture {
                showCurrentLocation()
            }
            .onLongPressGesture(minimumDuration: 0.1) {
                reorientMapHeading()
            }
    }
}
```

### 2:41 - Create a TipGroup

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=161)

```swift
// Create a TipGroup

struct MapCompassControl: View {
    @State
    var compassTips: TipGroup(.ordered) {
        ShowLocationTip()
        RotateMapTip()
    }

    var body: some View {
        CompassDial()
            .popoverTip(compassTips.currentTip)
            .onTapGesture {
                showCurrentLocation()
            }
            .onLongPressGesture(minimumDuration: 0.1) {
                reorientMapHeading()
            }
    }
}
```

### 3:15 - Show TipGroup tips on different views

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=195)

```swift
// Show TipGroup tips on different views

struct MapControlsStack: View {
    @State
    var compassTips: TipGroup(.ordered) {
        ShowLocationTip()
        RotateMapTip()
    }

    var body: some View {
        VStack {
            ShowLocationButton()
                .popoverTip(compassTips.currentTip as? ShowLocationTip)
            RotateMapButton()
                .popoverTip(compassTips.currentTip as? RotateMapTip)
        }
    }
}
```

### 3:50 - Invalidate tips

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=230)

```swift
// Invalidate tips

struct MapCompassControl: View {
    @State
    var compassTips: TipGroup(.ordered) {
        showLocationTip
        rotateMapTip
    }

    var body: some View {
        CompassDial()
            .popoverTip(compassTips.currentTip)
            .onTapGesture {
                showLocationTip.invalidate(reason: .actionPerformed)
                showCurrentLocation()
            }
            .onLongPressGesture(minimumDuration: 0.1) {
                rotateMapTip.invalidate(reason: .actionPerformed)
                reorientMapHeading()
            }
    }
}
```

### 5:37 - Create a tip

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=337)

```swift
// Create a tip

struct ButlerForkTip: Tip {
    var title: Text {
        Text("Butler Fork is now available")
    }

    var message: Text? {
        Text("To see key trail info, tap Big Cottonwood Canyon on the map.")
    }
  
    var actions: [Action] {
        Action(title: "Go there now")
    }
  
    var rules: [Rule] {
        #Rule(Region.bigCottonwoodCanyon.didVisitEvent) {
            $0.donations.count > 3
        }
    }
}
```

### 6:01 - Show a TipView

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=361)

```swift
// Show a TipView

struct ButlerForkTip: Tip {
    var title: Text {
        Text("Butler Fork is now available")
    }

    var message: Text? {
        Text("To see key trail info, tap Big Cottonwood Canyon on the map.")
    }
  
    var actions: [Action] {
        Action(title: "Go there now")
    }
  
    var rules: [Rule] {
        #Rule(Region.bigCottonwoodCanyon.didVisitEvent) {
            $0.donations.count > 3
        }
    }
}

struct TrailList: View {
    var trails: [Trail]

    var body: some View {
        ScrollView {
            let butlerForkTip = ButlerForkTip()
            TipView(butlerForkTip) { _ in
                highlightButlerForkTrail()
            }

            ListSection(title: "Trails", trails: trails)
        }
    }
}
```

### 6:45 - Create a reusable tip

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=405)

```swift
// Create a reusable tip

struct NewTrailTip: Tip {
    let newTrail: Trail

    var title: Text {
        Text("\(newTrail.name) is now available")
    }

    var message: Text? {
        Text("To see key trail info, tap \(newTrail.region) on the map.")
    }

    var actions: [Action] {
        Action(title: "Go there now")
    }
  
    var id: String {
        "NewTrailTip-\(newTrail.id)"
    }
  
    var rules: [Rule] {
        #Rule(newTrail.region.didVisitEvent) {
            $0.donations.count > 3
        }
    }
}
```

### 7:26 - Show a TipView

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=446)

```swift
// Show a TipView

struct NewTrailTip: Tip {
    let newTrail: Trail

    var title: Text {
        Text("\(newTrail.name) is now available")
    }

    var message: Text? {
        Text("To see key trail info, tap \(newTrail.region) on the map.")
    }

    var actions: [Action] {
        Action(title: "Go there now")
    }
  
    var id: String {
        "NewTrailTip-\(newTrail.id)"
    }
  
    var rules: [Rule] {
        #Rule(newTrail.region.didVisitEvent) {
            $0.donations.count > 3
        }
    }
}

struct TrailList: View {
    var trails: [Trail]
    let newTrail: Trail

    var body: some View {
        ScrollView {
            let newTrailTip = NewTrailTip(newTrail: newTrail)
            TipView(newTrailTip) { _ in
                highlightTrail(newTrailTip)
            }

            ListSection(title: "Trails", trails: trails)
        }
    }
}
```

### 8:55 - Create a custom TipViewStyle

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=535)

```swift
// Create a custom TipViewStyle

struct NewTrailTipViewStyle: TipViewStyle {
    func makeBody(configuration: Configuration) -> some View {
        let tip = configuration.tip as! NewTrailTip

        TrailImage(imageName: tip.newTrail.heroImage)
            .frame(maxHeight: 150)
            .overlay {
                VStack {
                    configuration.title.font(.title)
                    configuration.message.font(.subheadline)
                }
            }
    }
}

extension NewTrailTipViewStyle {
    struct TrailImage: View {
        let imageName: String

        var body: some View {
            Image(imageName)
                .resizable()
                .aspectRatio(contentMode: .fill)
        }
    }
}
```

### 9:20 - Apply a TipViewStyle

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=560)

```swift
// Apply a TipViewStyle

struct NewTrailTipViewStyle: TipViewStyle {
    func makeBody(configuration: Configuration) -> some View {
        let tip = configuration.tip as! NewTrailTip

        TrailImage(imageName: tip.newTrail.heroImage)
            .frame(maxHeight: 150)
            .overlay {
                VStack {
                    configuration.title.font(.title)
                    configuration.message.font(.subheadline)
                }
            }
    }
}

extension NewTrailTipViewStyle {
    struct TrailImage: View {
        let imageName: String

        var body: some View {
            Image(imageName)
                .resizable()
                .aspectRatio(contentMode: .fill)
        }
    }
}

struct TrailList: View {
    var trails: [Trail]
    let newTrail: Trail

    var body: some View {
        ScrollView {
            let newTrailTip = NewTrailTip(newTrail: newTrail)
            TipView(newTrailTip) { _ in
                highlightTrail(newTrailTip)
            }
            .tipViewStyle(NewTrailTipViewStyle())

            ListSection(title: "Trails", trails: trails)
        }
    }
}
```

### 9:45 - Add the tip's action handler

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=585)

```swift
// Apply a TipViewStyle

struct NewTrailTipViewStyle: TipViewStyle {
    func makeBody(configuration: Configuration) -> some View {
        let tip = configuration.tip as! NewTrailTip
        let highlightTrailAction = configuration.actions.first!

        TrailImage(imageName: tip.newTrail.heroImage)
            .frame(maxHeight: 150)
            .onTapGesture { highlightTrailAction.handler() }
            .overlay {
                VStack {
                    configuration.title.font(.title)
                    HStack {
                        configuration.message.font(.subheadline)
                        Spacer()
                        Image(systemName: "chevron.forward.circle")
                            .foregroundStyle(.white)
                    }
                }
            }
    }
}

extension NewTrailTipViewStyle {
    struct TrailImage: View {
        let imageName: String

        var body: some View {
            Image(imageName)
                .resizable()
                .aspectRatio(contentMode: .fill)
        }
    }
}

struct TrailList: View {
    var trails: [Trail]
    let newTrail: Trail

    var body: some View {
        ScrollView {
            let newTrailTip = NewTrailTip(newTrail: newTrail)
            TipView(newTrailTip) { _ in
                highlightTrail(newTrailTip)
            }
            .tipViewStyle(NewTrailTipViewStyle())

            ListSection(title: "Trails", trails: trails)
        }
    }
}
```

### 11:38 - Add CloudKit sync for tips

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10070/?time=698)

```swift
// Add CloudKit sync for tips

@main
struct TipKitTrails: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
                .task {
                    await configureTips()
                }
        }
    }

    func configureTips() async {
        do {
            try Tips.configure([
                .cloudKitContainer(.named("iCloud.com.apple.TipKitTrails.tips")),
                .displayFrequency(.weekly)
            ])
        }
        catch {
            print("Unable to configure tips: \(error)")
        }
    }
}
```
