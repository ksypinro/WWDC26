---
source_url: "https://developer.apple.com/videos/play/tech-talks/111378/"
video_id: "tech-talks-111378"
title: "Adapt to changing network conditions"
year: 2024
fetched_at: "2026-06-17T14:51:05+00:00"
---

# Adapt to changing network conditions

## Title

Adapt to changing network conditions

## Description

Apple devices can connect to multiple networks at the same time. Learn how your app can automatically select the best one for an optimal experience. Explore the different types of networks and review their characteristics. And discover how to use URLSession and Network framework to best describe your needs, so the system can intelligently choose the best interface for your app at all times.

## Video Link

https://devstreaming-cdn.apple.com/videos/tech-talks/111378/1/9C6D10DC-D9D4-43E8-BF45-A2DCB3A9CD0E/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111378/1/9C6D10DC-D9D4-43E8-BF45-A2DCB3A9CD0E/downloads/tech-talks-111378_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111378/1/9C6D10DC-D9D4-43E8-BF45-A2DCB3A9CD0E/downloads/tech-talks-111378_sd.mp4?dl=1)

## Related Video Links

- **WWDC21**: [Accelerate networking with HTTP/3 and QUIC](https://developer.apple.com/videos/play/wwdc2021/10094)

## Summary

Not available on page

## Transcript

[00:00] Eric Kinnear: Hi, my name is Eric
[00:02] from the Internet Technologies team.
[00:04] Today, we'll cover how your app can adapt
[00:07] to changing network conditions.
[00:09] We'll dive right in by looking at different types of networks
[00:12] and their unique properties.
[00:15] We'll cover how to use APIs available on Apple platforms
[00:18] to describe your networking needs to the system.
[00:21] When things don't work right away, we'll explore how your app
[00:24] can know when to try connecting again.
[00:27] And finally, we'll dig into testing
[00:29] under a variety of network conditions
[00:31] to make sure that everyone using your app
[00:33] has the best experience possible.
[00:36] Let's start by talking about networks.
[00:39] Apple devices often have multiple ways to connect
[00:42] to a network, for example, cellular networks or Wi-Fi.
[00:46] If the device just has a cellular connection,
[00:49] internet traffic can, of course, use that interface.
[00:52] Once the device joins a Wi-Fi network,
[00:54] you might be tempted to think that Internet traffic
[00:56] will just use that interface instead.
[00:59] However, now the device has
[01:00] at least two different interfaces it can use.
[01:04] Some protocols and apps can use either,
[01:06] or even both of these interfaces at the same time.
[01:10] Existing connections may see a better route notification,
[01:13] indicating that they should consider
[01:14] using a new connection for subsequent communication.
[01:18] For example, apps can use multipath technologies
[01:21] such as multipath TCP and QUIC to create connections
[01:24] that seamlessly migrate between cellular and Wi-Fi
[01:28] if connectivity is lost.
[01:30] Apps can also use 5G networks instead of Wi-Fi
[01:33] when conditions would make it a better experience.
[01:37] Networks have different properties.
[01:38] making them suitable for different types of use.
[01:41] For example, some cellular networks
[01:43] may be expensive to use, with metered data plans,
[01:46] while others may be unlimited.
[01:49] Some Wi-Fi networks, similarly, should not be used
[01:51] for bulk data, like when connected to Personal Hotspot.
[01:56] Someone may have put their connection into Low Data mode,
[01:58] a signal that they want to limit their data use.
[02:01] Other network resources may only be available after the system
[02:04] does work to bring up another interface, like VPN.
[02:08] iPhone or iPad might even have an Ethernet connection
[02:11] available to apps as well.
[02:14] These are just a few examples of the many different types
[02:17] of connectivity that may be available to a device.
[02:21] Fortunately, your app does not need to account for all
[02:24] of these different combinations to create the best experience.
[02:29] Apple platforms intelligently select the best interface
[02:32] for your app's connections.
[02:34] To get the most out of this, you just need to describe
[02:37] your app's networking needs to the system.
[02:40] Let's explore how to do that.
[02:44] The best way to account for all of these network types
[02:46] is to reason about the properties of the network,
[02:49] rather than the type of the network.
[02:52] This lets the system select the best interface
[02:54] in any of these combinations for your app's connection.
[03:00] There are two properties of a network
[03:01] that you can use to declare your networking needs.
[03:05] Using just these two properties, your app can respect
[03:07] user preferences for how they want apps
[03:09] to use available networks.
[03:11] Constrained networks arise when someone has requested
[03:14] that apps use less data by enabling Low Data mode
[03:18] and is automatically enabled for Personal Hotspot.
[03:22] Use allowsConstrainedNetworkAccess
[03:24] on URLSessionConfiguration, and prohibitsConstrainedPaths
[03:29] when using network framework to determine whether
[03:31] a connection should proceed on a constrained network.
[03:34] In general, apps should limit transfers to small payloads and
[03:38] only perform tasks that enable the user's explicit actions
[03:41] when on a constrained network.
[03:43] Bulk transfers and background prefetching
[03:45] should not be performed on constrained networks.
[03:49] Networks can also be expensive to use.
[03:52] Similar logic applies here.
[03:54] These networks should only be used for user-initiated work.
[03:59] Similar APIs in URLSession and NetworkFramework
[04:02] let you allow or prohibit using these networks.
[04:05] Consider using similar logic
[04:07] for both constrained and expensive networks.
[04:11] Now that you've described the kind of network
[04:13] your connection should use based on its properties,
[04:16] you should just try to connect right away.
[04:19] You may be tempted to check whether the device
[04:21] is on Wi-Fi or has access to VPN
[04:24] before you make your connection, but that should be avoided.
[04:27] Network conditions change frequently, and these changes
[04:30] can even be triggered by your app's requests.
[04:33] That means that pre-flight checks are often incorrect
[04:36] and can lead to unintended behavior in your app.
[04:40] In fact, pre-flight checks with SCNetworkReachability
[04:43] are deprecated in iOS 17.4.
[04:47] Instead, try to connect.
[04:49] If the system can't immediately fulfill the request
[04:52] due to current network conditions,
[04:54] using waitsForConnectivity on your URLSessionConfiguration
[04:58] or the waiting state on your NW connection
[05:01] means it will notify you that your task is waiting,
[05:03] and the system will automatically retry the request
[05:06] when conditions change.
[05:09] Because the system can wait for connectivity automatically,
[05:12] this makes it really easy to know when to try requests again.
[05:16] Let's explore what to do in this situation.
[05:20] If the system can't immediately start a network request
[05:22] when using waitsForConnectivity,
[05:24] the request will be placed in a waiting state,
[05:27] and the app will be notified through its urlSession
[05:29] task delegate that the task is waiting for connectivity.
[05:34] In this case, you don't have to retry the request again
[05:37] when connectivity changes.
[05:38] The system does it automatically.
[05:41] When a task is waiting for connectivity,
[05:43] consider communicating the reason to help the user
[05:46] understand and take any necessary actions,
[05:49] and provide a way for people to continue using your app.
[05:53] In this example, the app's data will sync automatically
[05:56] when the device has connectivity to a nonconstrained network.
[06:00] However, tapping Sync Now will relax this constraint
[06:04] and perform a sync on their constrained network.
[06:07] When communicating network conditions,
[06:09] use alerts sparingly.
[06:12] Alerts communicate important information,
[06:14] but they can be disruptive and confusing
[06:17] since network conditions are often out of someone's control.
[06:21] Instead, offer information and options
[06:23] in line with clear and easy ways to proceed.
[06:28] Finally, let's talk about testing.
[06:31] People will experience a variety of different network conditions
[06:33] when using your app,
[06:35] so testing many different conditions is essential.
[06:40] You can simulate different network conditions with Xcode
[06:43] right in the Devices and Simulators window.
[06:46] For example, you can select the network link condition
[06:49] and LTE profile, which will simulate
[06:52] a typical LTE network in average conditions.
[06:56] You can then test workflows in your app
[06:58] to make sure everything is smooth and fluid.
[07:02] To test your app on an iPhone or iPad, you can use
[07:04] the Network Link Conditioner in Developer Settings.
[07:08] Here you can simulate the same network conditions as in Xcode.
[07:12] And you can use Network Override to simulate changes
[07:15] of the device's network properties.
[07:18] Well, you can always use the settings for each interface
[07:21] to enable Low Data mode.
[07:23] Here you can set whether the cellular
[07:25] and the Wi-Fi interfaces on the system
[07:27] are considered expensive or inexpensive.
[07:31] You can also configure the system to prefer a 5G network
[07:34] over poor or insecure Wi-Fi.
[07:37] This allows you to find situations
[07:38] where legacy networking code might not be able
[07:41] to take advantage of better connectivity.
[07:44] The good news is, as long as the app follows
[07:46] the best practices we just covered,
[07:48] and is describing its needs
[07:50] to Network Framework and urlSession,
[07:52] the system will intelligently select the best interface
[07:55] without any extra work.
[07:58] Now is a great time to adopt modern networking practices
[08:01] that take advantage of all of the device's network interfaces.
[08:06] To do this, describe your networking needs to the system
[08:08] in terms of properties, like whether the request
[08:11] is suitable for constrained networks.
[08:14] Avoid limiting requests to specific interfaces,
[08:17] like Wi-Fi or cellular.
[08:20] Remove pre-flight networking checks in your app,
[08:23] and use waitsForConnectivity instead of manual retries
[08:26] so that your networking resumes automatically
[08:29] when conditions meet your app's needs.
[08:32] You should also ensure your app is using
[08:34] modern and fast protocols, like HTTP/3 and QUIC.
[08:39] To learn more, watch
[08:41] "Accelerate Networking with HTTP/3 and QUIC."
[08:45] With this approach, your app's networking
[08:47] will adapt to changing network conditions automatically,
[08:50] and provide the best experience possible.
[08:53] Thanks for watching.

## Code

Not available on page
