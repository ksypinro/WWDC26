---
source_url: "https://developer.apple.com/videos/play/tech-talks/111428/"
video_id: "tech-talks-111428"
title: "Meet agentic coding in Xcode"
year: 2026
fetched_at: "2026-06-17T14:34:55+00:00"
---

# Meet agentic coding in Xcode

## Title

Meet agentic coding in Xcode

## Description

Discover how Xcode 26.3 seamlessly integrates coding agents like OpenAI Codex and Claude Agent to work together on complex, multi-step tasks. Learn how Xcode enables coding agents to build projects, run tests, and search Apple documentation – all through the Model Context Protocol.

## Video Link

https://devstreaming-cdn.apple.com/videos/tech-talks/111428/7/5f526083-7440-4c97-8078-86a95e569cb3/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [Giving external agents access to Xcode](https://developer.apple.com/documentation/Xcode/giving-external-agents-access-to-xcode)
- [Setting up coding intelligence](https://developer.apple.com/documentation/Xcode/setting-up-coding-intelligence)
- [Writing code with intelligence in Xcode](https://developer.apple.com/documentation/Xcode/writing-code-with-intelligence-in-xcode)
- [HD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111428/7/5f526083-7440-4c97-8078-86a95e569cb3/downloads/tech-talks-111428_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111428/7/5f526083-7440-4c97-8078-86a95e569cb3/downloads/tech-talks-111428_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

Not available on page

## Transcript

[00:05] Hi, I’m Ken, I lead the Xcode team.
[00:07] With the release of Xcode 26.3, we’re super excited to introduce
[00:12] agentic coding in Xcode, powered by tools using the Model Context protocol.
[00:18] Xcode and coding agents can now work together to handle complex,
[00:21] multi-step tasks on your behalf.
[00:24] Let me show you.
[00:25] I’m working on the Landmarks sample app,
[00:28] which lets users explore interesting places around the world –
[00:32] like national parks and mountain ranges.
[00:34] Now I'm going to add a feature to show the current weather at a landmark.
[00:39] First, I'll open the intelligence settings.
[00:42] Now for this demo, I’ve already set up my Anthropic account
[00:45] and with just one click, I can download the Claude Agent and start coding.
[00:50] Then I’ll select Claude Agent to start a new conversation
[00:53] and describe what I want.
[00:55] Now I’d like to get weather data using WeatherKit and create
[00:57] a seven day forecast view with Liquid Glass.
[01:02] Xcode works with the agent to break down the task into smaller steps,
[01:06] making it easy to follow along and see exactly what's happening.
[01:11] Next, the agent familiarizes itself with my project,
[01:14] looking at files and structure and figuring out where to make changes.
[01:19] Here, the agent searches Apple’s documentation for Liquid Glass,
[01:22] since I mentioned that in my prompt.
[01:25] Xcode provides a documentation tool that pulls in relevant code snippets
[01:29] and samples so the agent can generate modern code using the latest APIs.
[01:35] And the agent can do more than just generate code. Here it’s adding
[01:39] an entitlement so I can use the WeatherKit API.
[01:43] Now it's creating a weather service class to fetch weather data.
[01:47] Creating the view to show the current weather for the landmark.
[01:51] Adding the seven day forecast overlay using Liquid Glass.
[01:56] And finally, building my project.
[01:59] But in this case it doesn't build on the first try.
[02:02] Models sometimes produce code with errors.
[02:05] Since Xcode provides a tool to list all the build errors,
[02:08] the agent can iterate quickly and fix them for me.
[02:12] And when it's done, I get a clear summary of all the changes.
[02:16] Now here's the new current weather view under the landmark title.
[02:20] And when I tap it, I get this beautiful view showing a seven day forecast
[02:25] with live weather data.
[02:28] Okay, so here’s what just happened – From a single request
[02:32] Xcode and the agent added the WeatherKit entitlement,
[02:35] integrated live weather data,
[02:37] created three new files with over 400 lines of code,
[02:41] built a beautiful Liquid Glass view, and did it all in just minutes.
[02:47] What would have taken me hours is now a great first draft,
[02:51] ready to review and refine.
[02:54] With the agentic coding, Xcode works autonomously toward your goal.
[02:58] It breaks down complex tasks into simpler steps,
[03:02] makes decisions based on your project architecture,
[03:05] and it uses the right tools to get things done.
[03:09] Xcode exposes its capabilities through the Model Context Protocol.
[03:13] This open standard gives you the freedom to use any MCP compatible agent
[03:18] or tool to work with Xcode.
[03:21] These capabilities are available in Xcode 26.3,
[03:24] and we'll be adding more in the future.
[03:27] And for developers using Anthropic Claude Code or OpenAI Codex,
[03:32] we built seamless integration directly into Xcode.
[03:35] You can download those coding agents with just a click,
[03:38] and they update automatically.
[03:41] We've also optimized token usage and tool calling
[03:44] so you get the best possible results.
[03:46] What used to require a back and forth between you, Xcode, and the model,
[03:51] it now happens automatically.
[03:53] Agents use Xcode tools to build, test, refine,
[03:57] and iterate so you can stay focused on building amazing features.
[04:02] That’s agentic coding in Xcode.
[04:05] Xcode 26.3 is available now.
[04:09] With agentic coding,
[04:10] there's never been a better time to bring your ideas to life.

## Code

Not available on page
