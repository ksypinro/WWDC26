---
source_url: "https://developer.apple.com/videos/play/wwdc2026/319/"
video_id: "wwdc2026-319"
title: "Build with the new Apple Foundation Model on Private Cloud Compute"
year: 2026
fetched_at: "2026-06-17T14:34:27+00:00"
---

# Build with the new Apple Foundation Model on Private Cloud Compute

## Title

Build with the new Apple Foundation Model on Private Cloud Compute

## Description

Private Cloud Compute lets you access powerful, frontier-class models while protecting user privacy. Explore how it works and how to access it using the Foundation Models framework. Discover best practices for checking availability and handling graceful fallbacks in your apps.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/319/4/1a3ac4f6-73d2-4a24-9e5d-0cfd56564f42/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 83 | [Open](https://developer.apple.com/videos/play/wwdc2026/319/?time=0) |
| 1:23 | What is Private Cloud Compute | 83 | 163 | [Open](https://developer.apple.com/videos/play/wwdc2026/319/?time=83) |
| 2:43 | Integrating PCC with Foundation Models | 163 | 240 | [Open](https://developer.apple.com/videos/play/wwdc2026/319/?time=163) |
| 4:00 | Deciding between on-device and PCC | 240 | 272 | [Open](https://developer.apple.com/videos/play/wwdc2026/319/?time=240) |
| 4:32 | Reasoning levels and context size | 272 | 375 | [Open](https://developer.apple.com/videos/play/wwdc2026/319/?time=272) |
| 6:15 | Evaluating and combining models | 375 | 430 | [Open](https://developer.apple.com/videos/play/wwdc2026/319/?time=375) |
| 7:10 | Handling usage limits | 430 | 615 | [Open](https://developer.apple.com/videos/play/wwdc2026/319/?time=430) |
| 10:15 | Next steps | 615 | 658 | [Open](https://developer.apple.com/videos/play/wwdc2026/319/?time=615) |

## Resources

- [Adding server-side intelligence with Private Cloud Compute](https://developer.apple.com/documentation/FoundationModels/adding-server-side-intelligence-with-private-cloud-compute)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/319/4/1a3ac4f6-73d2-4a24-9e5d-0cfd56564f42/downloads/wwdc2026-319_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/319/4/1a3ac4f6-73d2-4a24-9e5d-0cfd56564f42/downloads/wwdc2026-319_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

### 0:00 - Introduction

Access to a new server LLM via Private Cloud Compute. The on-device model also improves this year (image input, better instruction following and tool calling), but PCC enables more complex features: reasoning over large input, many tool calls with large outputs, even from watchOS.

### 1:23 - What is Private Cloud Compute

PCC delivers a powerful server model without compromising privacy: data is never stored, used only for the request, and independently verified. It's integrated with the OS and iCloud, so there's no authentication or API keys, no token cost to developers, a daily per-user limit (higher with iCloud+), and eligibility for apps under 2M downloads.

### 2:43 - Integrating PCC with Foundation Models

Prompting the on-device model takes three lines; switching to the PCC server model changes just one. The unified Swift API means Generable structured output and tool calling work identically, so you can switch models without rewriting code, and should check the availability API for non-Apple Intelligence devices.

### 4:00 - Deciding between on-device and PCC

Both offer privacy, but the on-device model works offline with no request limits and a 4K context, while PCC needs a connection, has a daily limit, offers a 32K context, and supports reasoning.

### 4:32 - Reasoning levels and context size

Reasoning lets the model think before responding by generating extra transcript text, at three levels (light, moderate, deep). Set it on respond, observe the transcript to show progress, and remember reasoning consumes tokens against the context limit, now readable via the contextSize property.

### 6:15 - Evaluating and combining models

Choose models and reasoning levels based on data, not vibes; the updated on-device model may surprise you. Use the new Evaluations framework (see "Meet the Evaluations framework") and combine on-device and server models together (see "Build agentic app experiences with Foundation Models").

### 7:10 - Handling usage limits

Handle the per-user iCloud quota gracefully: check isLimitReached on the model's quotaUsage and show persistent, actionable UI (such as a disabled button with an upgrade option) rather than an alert. Detect the approaching-limit case too, and use Xcode's Simulate Apple Foundation Models Availability debug option to test both states.

### 10:15 - Next steps

Apply for the server model on the developer website, and explore related content: "What's new in the Foundation Models framework" for an overview and "Debug and profile agentic app experiences with Instruments" for runtime behavior.

## Transcript

[00:07] Hi, I'm Louis.
[00:08] In this video, I'll show you how you can access a powerful new server LLM
[00:12] in your apps, using Private Cloud Compute.
[00:16] Last year, we gave you access to a powerful on-device LLM
[00:20] with the new Foundation Models framework.
[00:22] And this year, we've made the on-device LLM even better.
[00:27] It now has support for image input,
[00:29] it's better at instruction following
[00:31] and calling your custom tools.
[00:33] But we know there are more complex use cases that require
[00:36] an even more powerful model.
[00:39] So this year we're also giving you access to a new server model
[00:44] running on Private Cloud Compute.
[00:47] With this model, you can build complex AI features in your apps.
[00:52] Like assistants that reason over large user input
[00:56] or features that rely on making lots of tool calls,
[00:59] with large outputs,
[01:04] And you can even call Private Cloud Compute from watchOS.
[01:11] In this video, we'll go over what Private Cloud Compute is.
[01:14] I'll show you how you can access it from your apps
[01:17] with the Foundation Models framework,
[01:19] and how to handle usage limits.
[01:23] Private Cloud Compute powers our system features,
[01:26] to send complex tasks to Apple's servers.
[01:29] And you now get access to this in your apps as well.
[01:33] That means you can access a powerful server LLM,
[01:36] without compromising on privacy.
[01:40] Private Cloud Compute is designed with end-to-end privacy in mind,
[01:44] ensuring that user data is never stored.
[01:48] The data is only used for requests.
[01:51] And all of this has been independently verified by researchers.
[01:55] But it gets even better.
[01:57] Private Cloud Compute is integrated in the OS, together with iCloud.
[02:02] So you don't have to worry about authentication or API keys,
[02:06] like you typically do with server models.
[02:09] Your users just need a device that supports Apple Intelligence.
[02:14] With no account setup, no authentication and no API keys,
[02:18] this is really the easiest server LLM you'll ever use.
[02:23] And even better, there are no token costs to you, the developer.
[02:28] Each user gets a daily limit.
[02:31] And users can upgrade to iCloud+ to get higher limits.
[02:35] This model is available for apps with less than 2M downloads.
[02:40] And you can apply on the developer website today.
[02:43] So let's take a look at how you can integrate this in your apps,
[02:46] with the Foundation Models framework.
[02:49] If you already have an app using Foundation Models,
[02:52] you know that it takes just 3 lines of code to prompt the on-device LLM.
[02:57] You create a session and then ask it to respond to your prompt.
[03:02] And now by changing just 1 line of code,
[03:05] you can switch to the new server model on PCC.
[03:09] With just that line, you're now talking to a much larger model,
[03:13] with larger context and more complex reasoning capabilities.
[03:18] The Foundation Models framework offers a unified Swift API,
[03:21] regardless of which model you're talking to.
[03:25] Getting structured output with Generable,
[03:28] or calling Tools, works just the same with the PCC model,
[03:33] as it does with the on-device model.
[03:36] This easily lets you switch between models,
[03:39] without having to rewrite your code.
[03:42] Keep in mind,
[03:43] just like with the on-device model,
[03:46] PCC is only available on Apple Intelligence devices.
[03:50] It's important to check the availability API,
[03:53] and gracefully handle when Apple Intelligence
[03:56] is not available on a user's device.
[04:00] When writing a feature using Foundation Models,
[04:02] deciding which model to use is an important decision.
[04:06] So let's take a look at the differences
[04:08] between the on-device System model and the PCC model.
[04:13] They both offer privacy.
[04:15] But the on-device model works offline, while PCC requires an internet connection.
[04:21] The on-device model has no request limits,
[04:25] while PCC offers a daily limit per user.
[04:28] Context size is another important factor for some features.
[04:32] The on-device model offers 4k, and with PCC you get 32K.
[04:39] And the PCC model supports reasoning.
[04:43] But what is reasoning?
[04:46] When an LLM responds to your prompt,
[04:49] it typically just reads the prompt and generates a response.
[04:54] With reasoning, the model thinks before it generates the response.
[04:59] This literally happens by letting the model generate extra text,
[05:02] in a separate segment of the transcript.
[05:06] The PCC model offers 3 levels of reasoning.
[05:10] Light lets the model gather some extra context.
[05:14] Moderate lets the model reason a little deeper.
[05:17] And with Deep, the text for the reasoning segment
[05:20] may be even longer than the actual response.
[05:26] You can set the reasoning level when calling respond on your session.
[05:34] The transcript of your session includes the reasoning segment.
[05:38] You can observe the transcript to show progress,
[05:42] which is especially useful with the Deep reasoning level,
[05:45] which may take some time.
[05:48] But keep in mind,
[05:49] reasoning is extra text that the model generates.
[05:52] So it uses tokens.
[05:54] This counts towards your context size limit.
[05:57] Speaking of context size,
[05:59] we also added a convenient API
[06:02] to let you programmatically get the context size for a model.
[06:06] Just access the contextSize property
[06:09] on either SystemLanguageModel
[06:11] or PrivateCloudComputeLanguageModel.
[06:14] When deciding between the on-device and PCC model,
[06:18] or deciding the reasoning level to use,
[06:20] it's good to make that decision based on data,
[06:23] not just vibes.
[06:25] Evaluating let's you understand the quality of your specific feature.
[06:29] You may be surprised how well the on-device model performs
[06:32] at certain tasks,
[06:33] especially with the updated model this year.
[06:37] But the only way to know is by evaluating.
[06:41] That's why we created the brand new Evaluations framework.
[06:45] It's a new Swift framework that helps you evaluate
[06:48] your Foundation Models features.
[06:50] It's integrated right in Xcode, and it's easy to get started.
[06:54] You can check out "Meet the Evaluations framework" to learn more.
[06:59] And you can even use the on-device and server model together!
[07:03] Check out "Build agentic app experiences with Foundation Models"
[07:07] to learn more about that.
[07:09] When using the PCC model in your app,
[07:11] it's important to handle usage limits well.
[07:14] Requests are counted with your user's iCloud account.
[07:18] And you can optimize your app for the case where a user hits a limit.
[07:23] So, let's take a look at how to do that.
[07:26] Here I have an app that summarizes an article using the PCC model.
[07:31] I can select a markdown file,
[07:33] and we take the text and images,
[07:35] feed that into a LanguageModelSession, and generate a summary.
[07:40] This works great with the large context size that PCC offers.
[07:46] But when a user hits a limit, the request throws an error.
[07:50] If that error is just shown in the UI,
[07:53] that's not a great user experience,
[07:55] because it's not very actionable.
[07:58] To handle this better,
[07:59] you can check for isLimitReached on the quotaUsage of the model.
[08:04] And handle that with custom UI in your app.
[08:07] Here I'm using a label to go under my button.
[08:13] And when the user's limit is exceeded,
[08:15] you can show a button to let the user manage their limit.
[08:19] For example,
[08:20] a user could upgrade their account to get a higher limit,
[08:23] which would let them make more requests.
[08:27] You should integrate this with your existing UI.
[08:30] Avoid showing an alert for the usage limit.
[08:33] Because this UI should persist, and not be dismissed.
[08:37] Instead, you can update the state of your UI,
[08:40] like disabling the button that makes a request.
[08:43] And under that button I'm showing a subtle label,
[08:46] with the button for letting the user get a higher limit, if they want.
[08:51] You can also detect the case where a user is approaching their limit.
[08:56] This can be good to indicate to your users that they are close to their daily limit,
[09:00] so they can make an informed decision for which requests they want to make.
[09:06] In Xcode, we have a convenient debug option
[09:09] to simulate the usage limit status.
[09:12] In your scheme,
[09:13] select Debug
[09:15] and then Options.
[09:18] Here we have the Simulate Apple Foundation Models Availability option.
[09:23] We can select Quota Usage Limit Reached,
[09:26] to simulate the case we just handled in our UI.
[09:30] And we can also select Nearing Usage Limit,
[09:33] to simulate the case where the user is close to reaching their daily limit.
[09:39] We already handled the isLimitReached case
[09:42] in the code before.
[09:44] We can now also test the belowLimit case.
[09:48] Just like with isLimitReached,
[09:50] we can show a simple label.
[09:53] In the app, this now shows a label under the button to make a request.
[09:58] Again, this contains the actionable button.
[10:01] Now the user can control their limits, even when they're not yet at the maximum.
[10:06] And all this took just a few lines of code.
[10:09] So that was a quick overview of integrating
[10:11] Private Cloud Compute in your apps.
[10:15] If you would like to use this new server model in your app,
[10:18] you can apply on the Developer website today.
[10:21] We have a ton of other content
[10:23] to tell you all about what's new with Foundation Models and related frameworks.
[10:28] You can start with "What's new in the Foundation Models framework",
[10:31] for a great overview.
[10:32] And to better understand what happens with the models at runtime,
[10:36] you can check out "Debug and profile agentic app experiences with Instruments".
[10:42] Thanks for watching!
[10:44] Where is that book? I need to bring it out to the library.
[10:49] No, really, where is that book?

## Code

### 2:49 - Prompt the on-device model

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/319/?time=169)

```swift
import FoundationModels

  let session = LanguageModelSession()
  let response = try await session.respond(to: "Summarize this article: \(article)")
```

### 3:02 - Switch to the PCC server model (one-line change)

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/319/?time=182)

```swift
import FoundationModels
  
  let session = LanguageModelSession(
      model: PrivateCloudComputeLanguageModel()
  )
  let response = try await session.respond(to: "Summarize this article: \(article)")
```

### 3:25 - Structured output and tools work the same

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/319/?time=205)

```swift
import FoundationModels

  @Generable
  struct ArticleSummary {
      let oneLineSummary: String
      let keyPoints: [String]
  }

  struct FindRelatedArticlesTool: Tool {

  }
  
  let session = LanguageModelSession(
      model: PrivateCloudComputeLanguageModel(),
      tools: [FindRelatedArticlesTool.self]
  )

  let response = try await session.respond(
      to: "Summarize this article: \(article)",
      generating: ArticleSummary.self
  )
```

### 3:51 - Check availability

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/319/?time=231)

```swift
import FoundationModels
  
  struct ArticleSummarizationView: View {
      private var model = PrivateCloudComputeLanguageModel()

      var body: some View {
          if model.isAvailable {
              // Show UI for making request
          } else {
              // Fall back
          }
      }
  }
```

### 5:26 - Set a reasoning level

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/319/?time=326)

```swift
let response = try await session.respond(
      to: prompt,
      contextOptions: ContextOptions(reasoningLevel: .light)
  )
  // Reasoning levels: .light, .moderate, .deep
```

### 5:58 - Read the context size

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/319/?time=358)

```swift
SystemLanguageModel().contextSize
  // 4096 on 26.0
  // 8192 on 27.0 (newer devices)

  PrivateCloudComputeLanguageModel().contextSize
  // 32768
```

### 9:41 - Handle usage limits

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/319/?time=581)

```swift
struct ArticleSummarizationView: View {
      private var model = PrivateCloudComputeLanguageModel()

      var body: some View {
          if case .belowLimit(let info) = model.quotaUsage.status {
              if info.isApproachingLimit {
                  Text("Nearing usage limit.")
                      .foregroundStyle(Color.orange)
              }
          }
          if model.quotaUsage.isLimitReached {
              Text("Usage limit exceeded.")
                  .foregroundStyle(Color.red)
          }
          if let suggestion = model.quotaUsage.limitIncreaseSuggestion {
              Button("Show options") {
                  suggestion.show()
              }
          }
      }
  }
```
