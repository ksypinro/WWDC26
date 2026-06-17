---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/206/"
video_id: "meet-with-apple-206"
title: "Secure your app with Memory Integrity Enforcement"
year: 2025
fetched_at: "2026-06-17T14:41:26+00:00"
---

# Secure your app with Memory Integrity Enforcement

## Title

Secure your app with Memory Integrity Enforcement

## Description

Discover Memory Integrity Enforcement (MIE), a new security technology where hardware, the operating system, and the compiler work together to prevent access to invalid memory, safely aborting program execution before vulnerabilities can be exploited. Find out how MIE makes it far more difficult for attackers to take advantage of memory corruption bugs. Learn how to adopt MIE in your app to protect people and their data, while also rooting out hard-to-find memory issues in your code base.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/206/5/83750d91-e7ae-4960-afe0-f81661b11bce/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:05 | Intro | 5 | 89 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=5) |
| 1:29 | Memory overflow and use-after-free vulnerabilities | 89 | 188 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=89) |
| 3:08 | Memory Integrity Enforcement | 188 | 282 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=188) |
| 4:42 | Demo: Memory corruption use-after-free bug | 282 | 352 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=282) |
| 5:52 | Enable Hardware Memory Tagging | 352 | 380 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=352) |
| 6:20 | Demo: Hardware Memory Tagging interrupts exploit attempt | 380 | 404 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=380) |
| 6:44 | Additional configuration options | 404 | 445 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=404) |
| 7:25 | Demo: Fixing memory corruption bug | 445 | 572 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=445) |
| 9:32 | Additional considerations | 572 | 610 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=572) |
| 10:10 | Tag bits in pointers | 610 | 630 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=610) |
| 10:30 | Hashing, comparison, and arithmetic of pointer values | 630 | 662 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=630) |
| 11:02 | Soft Mode | 662 | 691 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=662) |
| 11:31 | Next steps | 691 | 741 | [Open](https://developer.apple.com/videos/play/meet-with-apple/206/?time=691) |

## Resources

- [Memory Integrity Enforcement: A complete vision for memory safety in Apple devices](https://security.apple.com/blog/memory-integrity-enforcement/)
- [Enabling enhanced security for your app](https://developer.apple.com/documentation/Xcode/enabling-enhanced-security-for-your-app)
- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/206/5/83750d91-e7ae-4960-afe0-f81661b11bce/downloads/meet-with-apple-206_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/206/5/83750d91-e7ae-4960-afe0-f81661b11bce/downloads/meet-with-apple-206_sd.mp4?dl=1)

## Related Video Links

- **WWDC15**: [Advanced Debugging and the Address Sanitizer](https://developer.apple.com/videos/play/wwdc2015/413)

## Summary

Not available on page

## Transcript

[00:07] Hello, my name is Julian.
[00:09] I'm an engineer on the developer security tools team.
[00:13] In this video, I will explain how you can secure your app with Memory Integrity Enforcement.
[00:19] Apps touch many parts of all of our lives.
[00:23] They are essential tools that everyone trusts with the private details of their life.
[00:29] Location and browsing history, photos, messages, contacts, finances, and so much more.
[00:36] At the same time, apps are connected to the internet, so security vulnerabilities in these
[00:42] apps can open users up to attack.
[00:45] The cost of attacks on individuals can range from fraud and identity theft to blackmail and
[00:52] even to threats on lives.
[00:55] People expect their data to be kept private and secure. And it's a violation of trust if that
[01:03] promise is not upheld. Security is the technical foundation that enables privacy.
[01:11] Therefore, security is particularly important for messaging, social media,
[01:18] and browser apps. These apps handle large amounts of untrusted input and often have
[01:25] a broad reach that enables attackers to precisely target their victims.
[01:27] One of the most common security vulnerabilities is memory corruption.
[01:32] Attackers can take advantage of memory bugs to hijack control of an app and steal
[01:40] user-sensitive data. For example, buffer overflow corruptions ride
[01:47] past the bounds of a buffer and corrupt memory in another allocation.
[01:49] Then, when another pointer reads that memory, it can result in data corruption and
[01:57] hard-to-reproduce crashes. But even worse, by carefully crafting the write,
[02:02] an attacker may be able to trick your app to execute arbitrary code under their control.
[02:07] Attackers can also exploit many use-after-free bugs.
[02:12] Suppose an app deallocates a chunk of memory but leaves a dangling pointer to it.
[02:18] Then, the app creates a new allocation, which happens to be placed at the same location in memory.
[02:25] If the app accidentally reads or writes through the dangling pointer, it will result in corrupted memory.
[02:33] The best way to prevent memory corruption is to use memory-safe languages, such as Swift.
[02:40] By managing memory for you, memory-safe languages ensure that programming mistakes
[02:47] cannot lead to memory corruption. But even if you're writing all of your new code in
[02:51] Swift, your app may still have
[02:54] some C and C++ code as part of an existing code base. Or it might rely on external libraries
[03:03] written in languages which do not provide memory safety.
[03:08] Memory Integrity Enforcement is a new technology that makes it very difficult for
[03:15] attackers to exploit memory corruption bugs.
[03:17] It is a major advancement in memory safety, where the hardware, the operating system, and
[03:24] the compiler all work together to prevent access to invalid memory by safely aborting
[03:30] program execution.
[03:32] The first supported devices are iPhone 17, iPhone Air, iPhone 17 Pro and Pro Max.
[03:39] Check out "Enabling enhanced security for your app" to learn which other Apple devices
[03:44] are supported.
[03:45] Here is how it works.
[03:47] Under Memory Integrity Enforcement, the system allocator assigns each heap allocation a tag,
[03:54] and also encodes that tag in the return pointer.
[03:58] On each load or store from memory, the hardware checks whether the tag in the pointer matches
[04:04] the tag of the allocation.
[04:06] For example, if a pointer with tag A is used to read or write memory that is also tagged
[04:13] A, the access is allowed to proceed.
[04:17] But in a use-after-free scenario, the dangling A pointer will access a new allocation marked
[04:23] with a different tag.
[04:24] This is a tag mismatch, so the hardware aborts program execution, denying attackers the
[04:31] ability to corrupt memory.
[04:33] This approach protects against buffer overflow corruption as well, since the allocator assigns
[04:38] different tags to adjacent allocations.
[04:42] Here's my demo app that contains a memory corruption vulnerability.
[04:46] Note that the app itself is written in Swift, but also uses an external C library to parse
[04:51] images.
[04:52] I suspect that this library has a use-after-free bug, but I don't know where it is.
[04:59] I will run the app.
[05:04] Looks like I've received a message. I want to see the photo, so I tap on it.
[05:11] Oh no, what happened? It turns out that this wasn't just a photo of a cute dog,
[05:17] but rather a carefully crafted image sent by a malicious attacker.
[05:23] Behind the scenes, the image exploited a use-after-free bug to send my private
[05:28] messages to a server on the internet. This is very scary. Now, I've exaggerated the visual
[05:37] effect of this exploit. Attackers will usually try to keep the activity as hidden as possible.
[05:44] In a more realistic attack, user data would be compromised without users even realizing it.
[05:51] To protect your app with Memory Integrity Enforcement in Xcode,
[05:56] go to the Signing and Capabilities Editor for your app target, click Add Capability,
[06:03] and select Enhanced Security. This will enable a number of powerful security protections,
[06:09] including Hardware Memory Tagging.
[06:13] For local testing, check that Soft Mode for memory tagging is disabled.
[06:17] I will talk more about Soft Mode later.
[06:20] I've enabled hardware memory tagging and relaunched the app.
[06:24] I again tap on the malicious image.
[06:28] Rather than allowing the attacker to steal my messages, the app now terminates.
[06:34] Clicking on the termination reason reveals that the app aborted because of a tag mismatch.
[06:44] There are a few additional configuration options for hardware memory tagging.
[06:48] The "Memory Tag Pure Data" option extends protection to a wider set of allocations.
[06:56] If your app uses an interpreter or just-in-time compiler,
[07:00] then enable "Prevent Receiving Tagged Memory."
[07:03] Ensure that the Enhanced Security Type Allocator is enabled. It provides strong benefits
[07:11] against exploitation of use-after-free bugs and can be combined with memory tagging for the best
[07:17] protection. Finally, there is the Soft Mode option that is used to validate your app's readiness
[07:23] for memory tagging. In my demo app, exploitation by attackers is now prevented. But the user
[07:31] experience isn't great. To prevent the app from crashing, I still need to fix the underlying memory
[07:38] corruption bug. Xcode helps you find and fix those bugs in your development environment before they
[07:45] affect your users. To do that, go to the Scheme Editor and enable Hardware Memory Tagging in the
[07:52] Diagnostics pane. I've enabled Hardware Memory Tagging Diagnostics in the Scheme Editor and ran
[07:58] the app again. I once again trigger the bug by tapping on the image. The app will again terminate,
[08:07] but now Xcode provides additional information to help me understand the problem. First, it notes that
[08:13] the tag mismatch is due to use of deallocated memory. A use-after-free. The debug navigator
[08:21] displays a helpful stack trace that shows me where the memory was deallocated. In this case,
[08:27] in the process_image_message function.
[08:32] Going back to the point of the crash shows that it is in an asynchronously dispatched block.
[08:40] OK, I now understand what the problem is.
[08:43] The main thread deallocated the message before the background thread had a chance to process it.
[08:50] To fix the problem, I will move the deallocation of the message from the main thread
[09:03] to the end of the asynchronous block,
[09:05] so it is deallocated only after it has been processed.
[09:11] I will launch the app again to make sure that my change fixed the underlying bug.
[09:20] I will again tap on the image.
[09:23] Yep, that looks good.
[09:25] The app received the malicious image, but the attacker wasn't able to hijack the app with it.
[09:32] Next, I will talk about a few more considerations on getting your app ready for Memory Integrity
[09:39] Enforcement. Now is the time to fix any remaining buffer overflow or use-after-free bugs that occur
[09:46] during the app's normal usage. You can find and understand these bugs by enabling Hardware Memory
[09:53] Tagging diagnostics in your tests.
[09:56] This will turn many hard-to-reproduce memory corruption bugs into actionable crashes.
[10:03] If you don't have a device that supports Memory Integrity Enforcement, then use
[10:08] Address Sanitizer instead.
[10:10] Hardware memory tagging stores the tag in the upper bits of pointers to protect the allocations.
[10:18] You need to ensure those bits are not used or modified by your app.
[10:23] If your app uses a custom-tagged pointer scheme, adapt it to store this information elsewhere.
[10:30] It is also important to be careful when hashing, comparing, or doing arithmetic on pointers.
[10:37] With memory tagging enabled, pointers to different allocations will have distinct tags
[10:44] and therefore different high bits set.
[10:47] Consider how this will affect hashing, comparison and arithmetic of pointer values.
[10:53] Avoid comparison of pointers that originate from different allocations.
[10:57] And mask off tag bits when necessary.
[11:02] Soft Mode helps you validate that you have found and fixed the memory corruption bugs in
[11:07] your app.
[11:09] It provides telemetry for tag mismatches in the form of simulated crash logs without terminating
[11:16] execution. Enable this in your test flight and customer populations to gain confidence
[11:22] that there are no remaining memory corruption bugs. Once your memory corruption bugs are
[11:27] fixed, disable Soft Mode to protect your users. Here are your next steps. If your app handles
[11:34] unvalidated inputs, adopt Memory Integrity Enforcement to protect your users. It is especially
[11:41] important for messaging, social media, and browser apps.
[11:46] Get your app ready by fixing known memory corruption bugs.
[11:49] And ensure your app isn't using pointer tag bits for other purposes.
[11:55] Test your app with Hardware Memory Tagging diagnostics enabled.
[11:59] And validate your fixes using Soft Mode.
[12:02] Then disable soft mode to protect your users.
[12:07] Thanks for watching and for adopting Memory Integrity Enforcement.

## Code

Not available on page
