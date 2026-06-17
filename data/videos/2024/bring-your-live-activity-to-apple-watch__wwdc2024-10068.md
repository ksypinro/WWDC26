---
source_url: "https://developer.apple.com/videos/play/wwdc2024/10068/"
video_id: "wwdc2024-10068"
title: "Bring your Live Activity to Apple Watch"
year: 2024
fetched_at: "2026-06-17T14:50:35+00:00"
---

# Bring your Live Activity to Apple Watch

## Title

Bring your Live Activity to Apple Watch

## Description

Bring Live Activities into the Smart Stack on Apple Watch with iOS 18 and watchOS 11. We'll cover how Live Activities are presented on Apple Watch, as well as how you can enhance their presentation for the Smart Stack. We'll also explore additional considerations to ensure Live Activities on Apple Watch always present up-to-date information.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2024/10068/4/C621DA91-3F64-481C-8D10-25A5C5FCD587/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 67 | [Open](https://developer.apple.com/videos/play/wwdc2024/10068/?time=0) |
| 1:07 | Review your Live Activity | 67 | 202 | [Open](https://developer.apple.com/videos/play/wwdc2024/10068/?time=67) |
| 3:22 | Customize for Apple Watch | 202 | 362 | [Open](https://developer.apple.com/videos/play/wwdc2024/10068/?time=202) |
| 6:02 | Keep it live | 362 | 627 | [Open](https://developer.apple.com/videos/play/wwdc2024/10068/?time=362) |

## Resources

- [Forum: App & System Services](https://developer.apple.com/forums/topics/app-and-system-services?cid=vf-a-0010)
- [Starting and updating Live Activities with ActivityKit push notifications](https://developer.apple.com/documentation/ActivityKit/starting-and-updating-live-activities-with-activitykit-push-notifications)
- [Displaying live data with Live Activities](https://developer.apple.com/documentation/ActivityKit/displaying-live-data-with-live-activities)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10068/4/C621DA91-3F64-481C-8D10-25A5C5FCD587/downloads/wwdc2024-10068_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10068/4/C621DA91-3F64-481C-8D10-25A5C5FCD587/downloads/wwdc2024-10068_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

Not available on page

## Transcript

[00:07] Hi, I'm Anne, and I’m a Frameworks engineer working on watchOS.
[00:12] I’m delighted to show you how to deliver a great experience on Apple Watch
[00:17] for your existing iOS Live Activity.
[00:21] Live Activities provide a way for you to show up-to-date information about
[00:25] an activity or event from your app in glanceable locations
[00:29] like the Lock Screen, in StandBy, and in the Dynamic Island.
[00:35] Now, in iOS 18 and watchOS 11, your iOS Live Activity will appear
[00:41] in the Smart Stack on Apple Watch automatically.
[00:46] I’ll start by talking about how your Live Activity appears on Apple Watch
[00:50] after updating to watchOS 11.
[00:53] Then I’ll show you how you can customize your Live Activity view
[00:57] for the SmartStack.
[00:59] And I’ll fill you in on some details about Activity updates for watchOS
[01:03] and how to keep your Live Activity up-to-date.
[01:08] Let’s get started by reviewing how your existing iOS Live Activity
[01:12] appears on Apple Watch in watchOS 11.
[01:17] When people leave the Lock Screen on iPhone with a Dynamic Island,
[01:21] your Live Activity shifts to showing the compact leading and trailing views
[01:25] in the Dynamic Island.
[01:28] The views in the Dynamic Island come from the “compact leading”
[01:31] and “compact trailing” view builders.
[01:35] On Apple Watch, these same views are automatically shown in the Smart Stack,
[01:40] along with a title indicating that they were provided by your app.
[01:45] This is a great opportunity for you to consider whether your compact views
[01:49] are making the best use of the space available to keep people up to date.
[01:54] Here, my app is showing the estimated time until my delivery in the leading view,
[01:59] and the current status of my order in the trailing view.
[02:04] Updates to your Live Activity on iOS are automatically sent to Apple Watch.
[02:09] On iOS, alerting updates animate to display your
[02:13] Dynamic Island Expanded Views.
[02:16] When the alerting update is received on Apple Watch,
[02:19] if it’s currently at the watch face, the system automatically launches
[02:24] the Smart Stack, displays your alert, and then shows your Live Activity.
[02:30] If an app is in the foreground, a banner is displayed at the bottom
[02:34] of the screen with your Dynamic Island compact views.
[02:39] Tapping a Live Activity shows a full-screen presentation
[02:43] with an option to open the app on iPhone.
[02:48] The Dynamic Island compact views for your iOS Live Activity
[02:51] will appear in the Smart Stack automatically.
[02:55] Review your current views to ensure that you’re showing dynamically-updating
[02:59] information to keep people informed about the state of the activity.
[03:04] This will benefit people who have updated to iOS 18 and watchOS 11,
[03:10] and your existing iPhone customers.
[03:14] So far, I’ve talked about what will happen automatically when people
[03:18] update to iOS 18 and watchOS 11.
[03:22] You also have an opportunity to provide a custom
[03:25] Live Activity view for Apple Watch.
[03:28] My app lets people order local produce to their door,
[03:31] and see the status of their deliveries using a Live Activity.
[03:36] Let’s modify it to customize the Live Activity view for Apple Watch.
[03:41] Currently my Live Activity uses the default presentation
[03:45] in the Smart Stack and shows the compact Dynamic Island views.
[03:50] I can see how that will appear in Xcode using a Preview.
[03:54] In the Canvas Device Settings, I can see all the View Styles
[03:58] in the Canvas together by selecting All Variants.
[04:03] Or I can go to Select mode and update the Canvas Device Settings
[04:08] to show the Content Smart Stack to focus on my Smart Stack view.
[04:14] To customize for the watchOS Smart Stack,
[04:17] I’ll add the supplementalActivityFamilies modifier to the WidgetConfiguration
[04:22] for my Live Activity.
[04:24] I’ll use .small to indicate support for the Smart Stack.
[04:28] Now my iOS Lock Screen View from my activity content is displayed
[04:32] in the Smart Stack instead of the compact views.
[04:36] Since I designed my lock screen content for a larger view,
[04:39] the text is being truncated on Apple Watch.
[04:42] I’m going to customize this for the Smart Stack.
[04:47] I’ll get the activityFamily Environment value.
[04:51] Then provide a new layout for my content when the activityFamily is small.
[04:57] When the activity family is medium, for the iOS Lock Screen,
[05:00] I’ll use my original content view layout.
[05:05] I can preview how my view will appear in the Smart Stack
[05:08] using the Xcode Preview for my Live Activity.
[05:12] By adding the supplementalActivityFamilies modifier,
[05:16] my Live Activity now provides a custom view when presented on Apple Watch.
[05:22] Live Activities work on Apple Watch even if you don’t have a Watch App.
[05:27] But if you do have a Watch App, you can also opt-in to open it
[05:30] from a tap on the Live Activity in the Smart Stack.
[05:35] In the Build Settings for your Watch app target,
[05:38] add a value for the Supports Launch for Live Activity Attribute Types key
[05:44] in the Info.plist section.
[05:47] To launch your Watch app for all your Live Activities, leave the value empty.
[05:52] To launch for only specific Live Activities, add an item for each
[05:56] ActivityAttributes conforming type that should launch the Watch app.
[06:02] With just a few lines of code, I’ve been able to update
[06:05] how my Live Activity appears,
[06:07] and I’ve been able to preview how this will be displayed.
[06:11] On Apple Watch, there are a few additional things you should know
[06:15] to make sure your Live Activity is showing the most up-to-date information possible
[06:19] and works just how you intended.
[06:23] I’ll cover update frequency and budgeting, handling limited connectivity,
[06:29] and adapting your Live Activity view for Always On Display.
[06:34] There are a few differences in the update frequency and budget between
[06:38] iPhone and Apple Watch.
[06:41] Live Activity updates are synchronized automatically to Apple Watch.
[06:46] You don't have to manage separate push tokens or add any code.
[06:51] To protect battery life, update synchronization is budgeted.
[06:56] The budget threshold is similar to iOS.
[07:00] If you use push updates for your Live Activity today,
[07:04] they should be within the budget for Apple Watch with no extra work.
[07:09] Apple Watch also supports high-frequency updates when requested.
[07:15] In your iOS app, consider cases where your Live Activity is updated locally
[07:20] with ActivityKit.
[07:22] Now, these updates also synchronize to Apple Watch,
[07:25] and count against its update budget.
[07:29] If an update is over budget, it may not immediately appear
[07:33] when someone’s wrist is down.
[07:35] However, when they raise their wrist, the Live Activity will show
[07:39] the latest information available.
[07:43] Connection state is another reason your activity might not receive
[07:47] timely updates on Apple Watch.
[07:50] When your Watch has a good connection to its nearby companion iPhone
[07:55] or is on the same Wi-Fi network, updates are generally sent to Apple Watch.
[08:01] With limited connectivity, Start, End, and alerting updates
[08:06] are prioritized for Apple Watch.
[08:09] The system helps people know that they may not be seeing current information
[08:14] by showing a last connected message in the Smart Stack.
[08:18] Also consider adjustments your activity view may need for Always On Display.
[08:24] When the watch is in Always On mode, the system will automatically switch
[08:29] the Color Scheme to dark and set reduced luminance
[08:33] when someone puts their wrist down.
[08:36] If you have brightly-colored views, use the isLuminanceReduced
[08:41] Environment value to remove bright elements or reduce their brightness.
[08:47] In my view, I’m using a different tint for the gauge when the luminance is reduced
[08:52] to reduce the brightness and preserve readability.
[08:57] If you want your Live Activity to have a light appearance,
[09:00] set the preferredColorScheme to light.
[09:04] It will automatically use the dark appearance in Always On Display
[09:08] with reduced luminance.
[09:10] Semantic colors, like primary, will automatically use an appropriate color
[09:15] for the color scheme.
[09:17] Now my activity will look great and show the best information possible
[09:22] at all times.
[09:26] Beginning in iOS 18 and watchOS 11, your iOS Live Activity will appear
[09:31] in the Smart Stack on Apple Watch automatically.
[09:36] Ensure your Dynamic Island Compact Views are timely, relevant, and informative.
[09:43] Use supplementalActivityFamilies to customize your Live Activity
[09:47] for Apple Watch.
[09:49] For more information about great Live Activity design,
[09:53] check out the video “Design Live Activities for Apple Watch”.
[09:58] For those of you who haven’t developed for watchOS before,
[10:02] Live Activities may be your first foray into customizing your app content
[10:06] for watchOS.
[10:08] We’re so happy to have you join us on this platform
[10:12] and we hope you’ll explore further to bring your apps to Apple Watch.
[10:17] Thank you.

## Code

### 1:28 - Existing Live Activity views

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10068/?time=88)

```swift
struct DeliveryLiveActivity: Widget {
    var body: some WidgetConfiguration {
        ActivityConfiguration(
            for: DeliveryActivityAttributes.self
        ) { context in
            DeliveryActivityContent(context: context)
        } dynamicIsland: { context in
            DynamicIsland {
                DynamicIslandExpandedRegion(.leading) {
                    DeliveryExpandedLeadingView(context: context)
                }
                DynamicIslandExpandedRegion(.trailing) {
                    DeliveryExpandedTrailingView(context: context)
                }
                DynamicIslandExpandedRegion(.bottom) {
                    DeliveryExpandedBottomView(context: context)
                }
            } compactLeading: {
                DeliveryCompactLeading(context: context)
            } compactTrailing: {
                DeliveryCompactTrailing(context: context)
            } minimal: {
                DeliveryMinimal(context: context)
            }
        }
    }
}
```

### 3:43 - Preview Live Activities with Xcode Previews

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10068/?time=223)

```swift
extension DeliveryActivityAttributes.ContentState {
    static var shippedOrder: DeliveryActivityAttributes.ContentState {
        .init(
            status: .shipped,
            courierName: "Johnny"
        )
     }

     static var packedOrder: DeliveryActivityAttributes.ContentState {
         .init(
            status: .packed,
            courierName: "Contacting Courier...")
     }
}

#Preview(
    "Dynamic Island Compact",
    as: .dynamicIsland(.compact),
    using: DeliveryActivityAttributes.preview
) {
    DeliveryLiveActivity()
} contentStates: {
    DeliveryActivityAttributes.ContentState.packedOrder
    DeliveryActivityAttributes.ContentState.shippedOrder
}
```

### 4:15 - Add .supplementalActivityFamilies to indicate support for the Smart Stack

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10068/?time=255)

```swift
struct DeliveryLiveActivity: Widget {
    var body: some WidgetConfiguration {
        ActivityConfiguration(
            for: DeliveryActivityAttributes.self
        ) { context in
            DeliveryActivityContent(context: context)
        } dynamicIsland: { context in
            DynamicIsland {
                DynamicIslandExpandedRegion(.leading) {
                    DeliveryExpandedLeadingView(context: context)
                }
                DynamicIslandExpandedRegion(.trailing) {
                    DeliveryExpandedTrailingView(context: context)
                }
                DynamicIslandExpandedRegion(.bottom) {
                    DeliveryExpandedBottomView(context: context)
                }
            } compactLeading: {
                DeliveryCompactLeading(context: context)
            } compactTrailing: {
                DeliveryCompactTrailing(context: context)
            } minimal: {
                DeliveryMinimal(context: context)
            }
        }
        .supplementalActivityFamilies([.small])
    }
}
```

### 4:49 - Customize view layout for the small activity family

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10068/?time=289)

```swift
struct DeliveryActivityContent: View {
    @Environment(\.activityFamily) var activityFamily
    var context: ActivityViewContext<DeliveryActivityAttributes>

    var body: some View {
        switch activityFamily {
        case .small:
            DeliverySmallContent(context: context)
        case .medium:
            DeliveryMediumContent(context: context)
        @unknown default:
            DeliveryMediumContent(context: context)
        }
    }
}
```

### 5:06 - Preview customized layouts for the Smart Stack

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10068/?time=306)

```swift
#Preview("Content", as: .content, using: DeliveryActivityAttributes.preview) {
   DeliveryLiveActivity()
} contentStates: {
    DeliveryActivityAttributes.ContentState.packedOrder
    DeliveryActivityAttributes.ContentState.shippedOrder
}
```

### 8:37 - Use isLuminanceReduced to remove bright elements with Always On Display

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10068/?time=517)

```swift
struct DeliveryGauge: View {
    @Environment(\.isLuminanceReduced) private var isLuminanceReduced
    var context: ActivityViewContext<DeliveryActivityAttributes>

    var body: some View {
        Gauge(value: context.state.progressPercent) {
            GaugeLabel(context: context)
        }
        .tint(isLuminanceReduced ? .gaugeDim : .gauge)
    }
}
```

### 8:57 - For Live Activities with a light appearance, use a light preferredColorScheme

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10068/?time=537)

```swift
struct DeliveryActivityContent: View {
    @Environment(\.activityFamily) var activityFamily
    var context: ActivityViewContext<DeliveryActivityAttributes>

    var body: some View {
        switch activityFamily {
        case .small:
            DeliverySmallContent(context: context)
                .preferredColorScheme(.light)
        case .medium:
            DeliveryMediumContent(context: context)
        @unknown default:
            DeliveryMediumContent(context: context)
        }
    }
}
```
