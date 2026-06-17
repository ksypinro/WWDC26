---
source_url: "https://developer.apple.com/videos/play/tech-talks/111369/"
video_id: "tech-talks-111369"
title: "Connect your project to Xcode Cloud"
year: 2024
fetched_at: "2026-06-17T14:51:04+00:00"
---

# Connect your project to Xcode Cloud

## Title

Connect your project to Xcode Cloud

## Description

Unlock the benefits of continuous integration and delivery in Xcode Cloud with source code management tools. Learn how to set up Xcode Cloud with a self-hosted source control management provider like GitHub Enterprise, troubleshoot common issues, and explore key project maintenance tips.

## Video Link

https://devstreaming-cdn.apple.com/videos/tech-talks/111369/1/4B74BA26-8CE3-48F8-86DD-1F952951A540/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [Setting up your project to use Xcode Cloud](https://developer.apple.com/documentation/Xcode/Setting-up-your-project-to-use-Xcode-Cloud)
- [Xcode Cloud](https://developer.apple.com/documentation/Xcode/Xcode-Cloud)
- [HD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111369/1/4B74BA26-8CE3-48F8-86DD-1F952951A540/downloads/tech-talks-111369_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/tech-talks/111369/1/4B74BA26-8CE3-48F8-86DD-1F952951A540/downloads/tech-talks-111369_sd.mp4?dl=1)

## Related Video Links

- **WWDC23**: [Create practical workflows in Xcode Cloud](https://developer.apple.com/videos/play/wwdc2023/10278)
- **WWDC21**: [Customize your advanced Xcode Cloud workflows](https://developer.apple.com/videos/play/wwdc2021/10269)
- **WWDC21**: [Meet Xcode Cloud](https://developer.apple.com/videos/play/wwdc2021/10267)

## Summary

Not available on page

## Transcript

[00:00] Jesse Wesson: Hi, my name is Jesse,
[00:02] and I'm an engineer on the Xcode Cloud team.
[00:04] Today, we're going to talk about how to connect
[00:06] your Xcode project and source code
[00:08] to Xcode Cloud using cloud
[00:10] and self-hosted source code management tools.
[00:14] We're going to start by doing a brief intro
[00:16] to source control management
[00:17] and how it can help you be more productive.
[00:20] Then we'll cover how Xcode Cloud
[00:22] accesses and uses your source code.
[00:24] We'll then focus on how to use Xcode Cloud with a self-hosted
[00:27] source code management tool like GitHub Enterprise.
[00:31] We'll finish up by going over
[00:32] some common project maintenance steps.
[00:35] Let's get started with a brief intro to source control
[00:38] and why you may want to adopt it.
[00:41] Continuous integration tools like Xcode Cloud
[00:43] and source control levels up your development practices,
[00:47] helping you to take on the complexity
[00:48] of feature development and accelerate your delivery
[00:51] of high-quality apps to the App Store.
[00:53] Let's go over a couple of ways
[00:54] source control can help your development work.
[00:58] One of the benefits is that it tracks your changes over time,
[01:01] so you can try something out, but always go back
[01:04] and restart from a previous change.
[01:08] Source control can also help you when you need to context switch.
[01:11] In this example, we're working on our next major release,
[01:14] but we just received a bug report
[01:16] that we want to address.
[01:18] Source control allows you to easily go back
[01:20] to your released version and create a new branch
[01:22] where you can make the needed bug fix.
[01:25] Git is one of the most commonly used source control systems
[01:28] and is fully integrated into Xcode and Xcode Cloud.
[01:32] Source control management providers,
[01:34] also known as SCM providers,
[01:36] have created great platforms to host your Git repositories
[01:39] and help you collaborate with others.
[01:42] Xcode Cloud works with the three main SCM providers:
[01:45] BitBucket, GitHub, and GitLab.
[01:48] You can integrate Xcode Cloud with these SCM providers
[01:51] to create workflows that respond to events,
[01:53] like when you push changes to a branch
[01:55] or you create and update a pull request.
[01:58] To learn more about this,
[01:59] check out "Meet Xcode Cloud" from WWDC21.
[02:05] Let's check out how Xcode Cloud accesses and uses
[02:07] your source code.
[02:09] Xcode Cloud was designed with privacy and security
[02:12] at its core.
[02:14] Your data is encrypted in transit and at rest,
[02:17] using industry-standard strong encryption protocols.
[02:20] This includes the encryption of all your build artifacts.
[02:24] The foundation of Xcode Cloud's privacy and security
[02:27] is our ephemeral build environments,
[02:29] which are protected by strong and secure isolation boundaries.
[02:33] For source access, Xcode Cloud is using
[02:36] secure HTTPS connections to communicate
[02:39] with your SCM providers, which we'll go through next.
[02:43] Let's dig into how the Xcode Cloud source code flow works.
[02:46] Every time a workflow runs and your build is started,
[02:49] Xcode Cloud creates one of these temporary environments.
[02:53] Before anything can be started, though,
[02:55] your source code is pulled down to this temporary environment.
[02:58] Xcode Cloud does this by performing a git clone operation
[03:01] using your remote repository on the configured SCM host.
[03:06] Once this completes, then the build action
[03:08] can be started and any custom CI scripts you've included
[03:11] in your repository will be run.
[03:14] For more information on custom CI scripts, check out
[03:17] "Create Practical Workflows in Xcode Cloud" from WWDC23.
[03:23] Now let's go through how we connect
[03:24] Xcode Cloud to GitHub Enterprise.
[03:27] Whether your project is hosted in the cloud
[03:29] or is self-hosted, Xcode Cloud
[03:31] will guide you through the onboarding steps
[03:33] to connect to your source repository.
[03:36] This includes granting Xcode Cloud
[03:37] access to your SCM provider,
[03:40] which takes just a couple of clicks through these web pages.
[03:43] Self-hosted projects need a bit more information,
[03:46] which we'll detail next.
[03:48] For this, we're using GitHub Enterprise
[03:51] to host the Backyard Birds app.
[03:54] You can get started with onboarding
[03:55] by clicking on "Get Started" in the Cloud tab.
[04:00] This will start the onboarding dialog,
[04:02] where you'll first be asked to choose the app or framework
[04:04] you want to connect.
[04:06] After we select the Backyard Birds app,
[04:09] we'll be given a chance to customize our first workflow.
[04:12] We're going to stick with the default one for this example.
[04:16] After choosing the workflow, we'll need to grant access
[04:18] to our project on the SCM provider.
[04:21] By clicking on Grant Access, Xcode will open up
[04:24] App Store Connect in our web browser.
[04:27] In App Store Connect,
[04:28] you'll be asked which SCM provider you're using.
[04:31] Since we're using GitHub Enterprise,
[04:33] let's choose that one.
[04:36] It'll then take you through the steps
[04:37] to grant access to your SCM provider.
[04:41] In order for Xcode Cloud to communicate
[04:43] with self-hosted SCM providers, some configuration is needed.
[04:47] The steps will vary with each SCM provider.
[04:51] As we're using GitHub Enterprise,
[04:53] we need to install the Xcode Cloud GitHub app
[04:55] on our server.
[04:57] Oh, it looks like we hit a connection issue.
[05:00] This can happen when your SCM instance --
[05:02] in this case our GitHub Enterprise server --
[05:04] is not accessible to Xcode Cloud.
[05:08] In order for Xcode Cloud to interact
[05:10] with your SCM provider, it needs to connect
[05:12] using Secure HTTPS over port 443.
[05:17] This means we need to update our server and network configuration
[05:20] to allow connections from the Apple-owned and managed
[05:23] IP address range.
[05:25] Inbound HTTPS traffic will be configurable
[05:28] in the cloud provider settings
[05:29] you're using to host your SCM instance.
[05:33] The IP address ranges are listed in our
[05:35] "Requirements for using Xcode Cloud documentation."
[05:40] Once we've updated those settings,
[05:42] we can pick up where we left off
[05:43] and authorize the Xcode Cloud GitHub app.
[05:47] We then need to pick which repositories
[05:49] Xcode Cloud will have access to.
[05:51] In this example, we're choosing all repositories,
[05:55] and now we click Install.
[05:57] Success!
[05:58] Xcode Cloud is connected to our self-hosted
[06:00] GitHub Enterprise instance.
[06:03] And this is now reflected in Xcode as well.
[06:06] We can now create any number of workflows
[06:08] to build, test, and deploy our app.
[06:12] As long as your SCM provider doesn't change,
[06:14] you won't have to go through these steps again.
[06:16] However, as your project grows and evolves,
[06:19] you may need to change where your source is hosted.
[06:22] There's a couple of steps needed
[06:23] to help keep Xcode Cloud connected.
[06:27] In the case where your whole project has moved
[06:28] to a new SCM provider, you can update
[06:31] the primary repository for your product.
[06:35] From the Settings page for your Xcode Cloud product,
[06:38] you can click on the More Options button
[06:40] and then click Change URL.
[06:44] When changed from here, this will update
[06:45] all of your Xcode Cloud workflows,
[06:47] so we'll ask you to confirm this.
[06:51] You can then enter the new URL for your source repository
[06:54] and click Next.
[06:57] Your primary repository is now set
[06:59] to this new source repository.
[07:02] Sometimes you may want to change the source repository
[07:05] for just one workflow.
[07:07] You can do this from the Workflow Editor,
[07:10] which can be found under the More button
[07:12] on the Manage Workflows page.
[07:14] From the Workflow Editor, under Primary Repository,
[07:18] you have the option to change it for this specific workflow.
[07:22] Here, you can enter the URL of your new repository.
[07:25] And that's it!
[07:27] With these couple of steps, you can keep Xcode Cloud
[07:30] connected to your project.
[07:34] Xcode Cloud and source control are great partners
[07:37] that help to accelerate your delivery of high-quality apps.
[07:40] We went over how it connects to GitHub Enterprise,
[07:43] but it also works great with cloud-based
[07:45] and self-hosted source repositories
[07:47] on BitBucket, GitHub, and GitLab.
[07:51] When these tools are combined, they can take work
[07:53] off of your plate and allow you to focus on the things
[07:55] that are most important to you and your customers.
[07:59] Thanks and happy coding!

## Code

Not available on page
