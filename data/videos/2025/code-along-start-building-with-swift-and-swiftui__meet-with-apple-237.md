---
source_url: "https://developer.apple.com/videos/play/meet-with-apple/237/"
video_id: "meet-with-apple-237"
title: "Code-along: Start building with Swift and SwiftUI"
year: 2025
fetched_at: "2026-06-17T14:41:21+00:00"
---

# Code-along: Start building with Swift and SwiftUI

## Title

Code-along: Start building with Swift and SwiftUI

## Description

Learn the basics of app development with Swift and SwiftUI. In this online code-along, you'll build a simple view from an iOS demo app in Xcode, add text fields and photos to capture input, and save information using SwiftData. By the end of the session, you'll have a complete, interactive interface. To code along, you'll need a Mac running macOS Sonoma 14.0 or later and Xcode 15 or later. Conducted in English.

## Video Link

https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/237/1/a8d0a966-7c6b-4906-b541-2db14ccde972/cmaf.m3u8

## Chapters

Not available on page

## Resources

- [HD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/237/1/a8d0a966-7c6b-4906-b541-2db14ccde972/downloads/meet-with-apple-237_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/meet-with-apple/2025/237/1/a8d0a966-7c6b-4906-b541-2db14ccde972/downloads/meet-with-apple-237_sd.mp4?dl=1)

## Related Video Links

Not available on page

## Summary

Not available on page

## Transcript

[00:07] Hi, I'm Leah. I'm a technology evangelist
[00:11] on the Apple Developer Relations team.
[00:14] I help developers learn about technologies like SwiftUI
[00:17] so they can build the best apps for Apple platforms.
[00:21] Hello everyone! I'm Lucas, an instructional designer on the education team.
[00:25] I build resources for developers
[00:28] to learn everything from app development fundamentals to the best practices
[00:32] on Apple platforms.
[00:34] We're streaming to you live from the Apple Developer Center in Cupertino,
[00:39] and I want to welcome everyone who's joining us online from all over the world.
[00:45] Today we'll introduce you to a brand new Code-along that we recorded earlier.
[00:51] It's based on the Develop in Swift Tutorials.
[00:54] You can follow along with Lucas and start building an app from scratch
[00:59] Throughout the code-along there will be an opportunity
[01:02] to submit questions through Slido.
[01:05] We have a team of Apple engineers who are eager
[01:07] and ready to answer your questions,
[01:10] whether they're about developing for Apple platforms
[01:12] or the technologies covered in the Code-along.
[01:16] After the code-along,
[01:17] Lucas and I will come here back on stage to answer some of your questions live.
[01:23] The tutorials we're showing today were released alongside an exciting
[01:27] announcement. The Swift Student Challenge 2026 will open February 6th.
[01:32] We're thrilled to invite students from around the world to participate.
[01:36] It's a great opportunity to showcase your skills and your creativity.
[01:41] If you're passionate about solving problems
[01:43] and want to develop your technical skills, build an app.
[01:46] It can be on a topic of your choice.
[01:49] The Swift Student Challenge submissions will be open February
[01:51] 6th through the 28th, so now is a great time to get ready!
[01:57] Today's Code-along has something to offer for everyone.
[02:01] Whether you're new to building apps or already have experience
[02:04] and are interested in gaining exposure to new frameworks.
[02:08] Today I'll go through a Develop in Swift Tutorials available
[02:12] on the Developer.apple.com webpage.
[02:17] The tutorials offer step by step instructions to build apps. You can go
[02:20] at your own pace and learn skills like how to design an app,
[02:23] how to build a user interface, how to use new frameworks, and much more.
[02:29] I'll follow every step of the tutorial.
[02:31] I'll share why I'm doing each step along with some helpful tips.
[02:35] So follow along to start building a demo habit tracking app
[02:39] called Grateful Moments.
[02:42] During the code-along,
[02:43] remember to ask questions in Slido so our team can support you.
[02:47] I'd also like to shout out another resource not just for this code-along,
[02:52] but your entire journey as a developer.
[02:55] Anytime you have a question, check out the Apple Developer Forums at
[03:00] developer.apple.com/forums.
[03:03] There are forums for many topics,
[03:05] from frameworks like SwiftUI and SwiftData to different platforms like iOS
[03:09] and visionOS, and even community aspects like the Apple Developer Program
[03:14] and the Swift Student Challenge.
[03:17] Even if you don't have a question,
[03:19] the forums are a great way to learn from other people's questions
[03:23] and familiarize yourself with Apple's technologies.
[03:27] Okay, now it's time for the main event.
[03:30] Settle in and get ready to code along with Lucas.
[03:33] We'll be back here soon to reconnect and answer some questions.
[03:39] Hello everyone and welcome to this Code-along where I'll start building an app
[03:43] with Swift and SwiftUI using Xcode.
[03:47] My name is Lucas. I'm an instructional designer on the education team here
[03:50] at Apple, and I'm excited to guide you
[03:53] in creating a fully interactive view of a demo app.
[03:58] I'll build a SwiftUI view at textfields, dividers, buttons,
[04:03] the ability to show photos, and more.
[04:06] But before I start, make sure you have Xcode installed on your Mac.
[04:11] Apple provides free resources to help you learn app development.
[04:15] Be sure to check them out at developer.apple.com.
[04:19] Today, I'll be using the Develop in Swift Tutorials
[04:22] to start building the GratefulMoments demo app.
[04:26] An app to help you with a habit of being grateful.
[04:30] You can learn how to code this entire app
[04:33] and much more in the Develop in Swift Tutorials.
[04:36] They were created for anyone who wants to start developing for Apple platforms.
[04:41] If you're new to app development, this is a great place to start.
[04:46] Begin with app design,
[04:48] where you learn how to transform your ideas
[04:50] into interactive Active prototypes ready for testing.
[04:54] I recommend this tutorial even if you are an experienced app developer.
[05:00] The SwiftUI and data modeling tutorials introduced the fundamental concepts
[05:04] of Swift, SwiftUI, and SwiftData.
[05:08] They will get you ready
[05:09] for the app development tutorial where the Grateful Moments demo app is built.
[05:15] You can also explore advanced topics in the machine learning
[05:19] and spatial computing tutorials,
[05:21] and finally understand how to prepare
[05:24] and submit your app with the app distribution tutorials.
[05:28] And before I begin, I'll go over how we here at Apple came up
[05:33] with the Grateful Moments demo app.
[05:36] People seem to enjoy and are motivated by tracking their habits
[05:40] and being grateful for the things that you have
[05:42] and experience is a great habit to have.
[05:46] We then use all of the concepts presented in the app design tutorials to plan,
[05:52] prototype and design the app.
[05:54] Then we went from brainstorming ideas to using wireframes
[05:58] and organizing them into a working prototype.
[06:04] We tested the prototypes with people, got feedback, and refined the design.
[06:09] We repeated this process until the results were meeting
[06:13] and sometimes exceeding expectations.
[06:17] The tutorials show you step by step how to create this demo app from start
[06:21] to finish.
[06:23] It includes several features such as badges
[06:25] and streak indicators for encouragement,
[06:28] and the ability to add a photo to better capture
[06:31] and illustrate the moment, and much more.
[06:36] Today, I'll start the demo app by building the entry view.
[06:40] I'll use several SwiftUI views that will make using the app feel familiar.
[06:46] These views include text fields to capture people's input as text dividers
[06:52] to visually separate items on screen,
[06:55] buttons to trigger actions such as closing a view or saving an entry.
[07:00] The photo picker to allow people to select a photo from their library
[07:04] and use it as an image in the app.
[07:09] And to save all this information, I'll use SwiftData.
[07:13] SwiftData enables me to add data persistence to the app with minimal code
[07:18] and no external dependencies.
[07:21] I'll be using macOS Tahoe and Xcode 26 in this session to code along with me.
[07:27] You'll need recent versions of both for Mac OS that is macOS Sonoma or later,
[07:34] and for Xcode that is Xcode 15 or later.
[07:38] You can get Xcode from the App Store.
[07:41] It will offer the latest version compatible with your version of Mac OS.
[07:46] Okay. I'll begin by opening the Develop in Swift Tutorials page.
[07:50] Here you'll find all the code
[07:52] and instructions I'll be using throughout today's Code-along session.
[07:57] I'm on the main page of the Develop in Swift Tutorials.
[07:59] I'll scroll down until the left navigation menu shows up.
[08:03] I'll click on App Development to expand it.
[08:07] Views and Data Storage chapter.
[08:10] And right here in the middle of the chapter we have the collect Model
[08:14] and Store data tutorial.
[08:18] There are five sections in this tutorial.
[08:21] First I'll create a project.
[08:24] Then I'll build a data entry view.
[08:27] I'll add a photo picker and create a data container.
[08:32] Then I'll add the save and cancel features to the project.
[08:37] Finally, every tutorial has some multiple choice questions at the end.
[08:42] It is a great way to check your understanding. Each section has a clear goal
[08:47] and concrete steps to accomplish it.
[08:49] Before each section, I'll go a little deeper and describe the main takeaways.
[08:54] Now each section has steps.
[08:57] Each step has a short explanation on the left and a preview on the right.
[09:04] Similar to when a step involves code, the preview is displayed on the right.
[09:09] The code created in that step is highlighted
[09:12] and the file name is shown at the top.
[09:15] I'll copy and paste code from the tutorials
[09:17] to Xcode throughout this code-along.
[09:20] However, consider typing out the code.
[09:23] It will help you get familiar with the language
[09:25] and the tools available to you in Xcode like code completion.
[09:30] I have the default automatic code completion turned off in this section
[09:35] to avoid distractions, but I trigger it often using the escape key.
[09:39] Okay, time to start section one create a project.
[09:43] In this section, I'll create a new iOS project in Xcode.
[09:48] Fill the asset catalog with images and colors I'll use in my app,
[09:52] and I'll add some structure to the project by creating folders
[09:56] to organize my files.
[09:59] These are things that I do almost every time I start building an app.
[10:04] I'll start by creating a new project in Xcode with the appropriate options.
[10:09] So I'll go to the tutorial and scroll to section one.
[10:14] Step one to find the options I need for my project.
[10:19] I'll leave this here for reference and I'll switch to Xcode.
[10:24] Here I have the Welcome to Xcode window open.
[10:27] If you don't have the screen, click on window, then welcome to Xcode.
[10:35] You can also use Command Shift one to open this window.
[10:40] I'll close the menu and click on Create New Project.
[10:46] I'll make sure iOS is selected as my template
[10:51] and I'll select app as the application type.
[10:55] And next.
[10:58] And here are the options.
[11:00] I'll go back to the tutorial to copy the product name.
[11:06] Grateful Moments I'll use command C to copy and command V to paste.
[11:13] You can leave team and organization identifier to its default values,
[11:17] but make sure that the interface is set to SwiftUI
[11:22] over here and the storage is set to none.
[11:26] I will use SwiftData, but I'll add it manually later.
[11:30] Instead of using Xcode's template,
[11:33] I'll click next and select the desktop for the location of my project
[11:38] and click create.
[11:44] I'm going to put Xcode in full screen mode
[11:47] and adjust the window sizes a little bit.
[11:51] Great. The project loads with a preview of your app, a globe symbol,
[11:56] and the text hello world!
[11:59] If you don't have the preview, click on the Adjust Editor Options button
[12:03] on the top right and select canvas.
[12:07] You can also use the command option return shortcut to open and close it.
[12:12] Great! I now have a new iOS project called GratefulMoments saved
[12:17] on my desktop showing a globe symbol and hello world!
[12:21] Now I'll add some colors
[12:23] and import some sample images I'll use later in my app.
[12:27] So I'll switch to the tutorials.
[12:31] I'll scroll down to step two
[12:35] where the sample images are added.
[12:37] I'll continue to scroll down to step three
[12:41] where new color is created.
[12:43] I'll keep going to step four where the colors parameters are set.
[12:49] And finally I'll scroll to step five where three more colors are added.
[12:55] The purpose of creating these name color sets is
[12:57] so that they can be referenced in code easily.
[13:01] The same way you can easily reference the imported images by their file names.
[13:06] So I'll switch to the tutorial
[13:08] and I'll start by downloading the project files using the link all the way
[13:12] at the top of this page.
[13:15] I'm going to scroll up and click on Project Files
[13:19] and make sure that it's being downloaded.
[13:22] Great.
[13:24] I'll go to Xcode. In Project Navigator on the left,
[13:28] I'll click on the assets file to open the Assets Catalog.
[13:32] This is where you manage your project resources such as images,
[13:35] colors, and data files.
[13:38] I'll start by adding the sample images I downloaded.
[13:42] So I'll open the downloads folder.
[13:44] And if you see a zip file inside of a folder,
[13:47] double click on the zip file to expand it.
[13:50] Now I'll open this folder and expand the samples folder to show the images.
[13:57] I'll then drag the samples folder over to Xcode
[14:01] and place it here in the Assets Catalog.
[14:05] Great. I now have three images I can use in my app.
[14:09] Now I'll add my colors.
[14:10] I'll first click on some white space here on the assets catalog
[14:14] to unselect the samples folder.
[14:17] And then I'll click on the plus button down here and select folder
[14:22] and rename it colors.
[14:25] I'll hit Return to Accept.
[14:28] And now I'll add a new color set by clicking again on the plus button down here
[14:33] and selecting Color set.
[14:36] I'll name it Ember.
[14:39] By default, you can configure a color for any appearance
[14:42] and a separate color for dark appearance.
[14:45] I want the same color for both options, so I'll open the attributes Inspector.
[14:52] I'll use the hide or show the inspector's button on the top right
[14:56] and clicking on the rightmost tab.
[14:59] I can also use the command option for shortcut
[15:01] to open the attributes Inspector.
[15:04] Next, in the color set attributes in the appearances section,
[15:08] I'll change the selection to none.
[15:12] Now I only have one color swatch labeled universal,
[15:15] which will be used for all appearances.
[15:19] Now I want to give you a great tip for when you want to customize your colors.
[15:24] I'll click on the universal Color swatch,
[15:26] and in the color section I can change the input method.
[15:33] I can select floating point to display color sliders I can change.
[15:39] I can also click on Show Color panel to select a color.
[15:43] However, the tutorial gives color values in eight bit hexadecimal format.
[15:48] So I'll close the color panel and I'll select eight bit hexadecimal again
[15:56] and I'll switch to the tutorial.
[15:59] I'll scroll to step four while I'll copy the hex value provided.
[16:06] I'll switch to Xcode
[16:09] and paste it in the hex field.
[16:13] I'll press Tab to accept it.
[16:16] And there I have my first color.
[16:20] I still have three more colors to add,
[16:22] so instead of adding each one of them by using the plus button
[16:25] each time, I'll duplicate the Ember color three times.
[16:30] So let me do that. I'll click on Ember and duplicate it three times.
[16:35] Now I'll switch to the tutorial and scroll down to step five,
[16:40] where I have my three new colors.
[16:43] Ocean, Ruby and Sapphire.
[16:46] So I'm going to switch back to Xcode and type these in ocean.
[16:53] Ruby.
[16:56] And Sapphire.
[16:59] Great. But they all have the same color.
[17:02] Let me fix that.
[17:04] I'll first copy the hex value for Sapphire
[17:08] to change it. I'll click on the color swatch
[17:11] and paste it in here in the field. Great.
[17:16] Next one is Ruby. I'll copy the hex value.
[17:20] Click on Ruby, the swatch and the field.
[17:25] Great. Last one. Ocean Hex value.
[17:30] Click on ocean, click on the color swatch and paste in the hex value.
[17:36] Great! I now have all the colors for my app.
[17:39] Now all system UI components are blue by default.
[17:44] Buttons, links, and other elements.
[17:47] I want them tinted Ember instead.
[17:50] To do that, I can change the app's accent color,
[17:55] so I'll first select Ember as my color.
[17:58] I'll click on the swatch and use command C to copy.
[18:03] Then I'll click on Accent Color, click on the swatch and paste my Ember color.
[18:11] Done. My app will now show the Ember color instead of the default blue
[18:15] on buttons, links, and other UI elements.
[18:20] The final step in section one is to add some structure
[18:24] to the project by creating folders to organize my files.
[18:28] I'll only use a couple of these folders in this session,
[18:31] but I'm thinking ahead and know that my project will have more files.
[18:36] I'll create the custom views folder for complex or very specific UI files.
[18:42] The Logic folder for code related to my data model.
[18:46] The models for my data types.
[18:49] The tabs folder for holding two other folders.
[18:52] The Achievements folder for views that show the badges
[18:55] and the streak indicators people can earn when using the app.
[18:58] And the moments folder for views that deal with the entries people create.
[19:06] I'll switch to Xcode.
[19:08] I'll first select the Grateful Moments folder and right click
[19:13] and select New Folder.
[19:16] I'll name it Custom Views.
[19:20] Now I'll use command D to duplicate the folder five times
[19:25] one, 12345. I'll switch to the tutorials
[19:31] and on step seven I have all my names, so I have Logic.
[19:46] I have models and tabs.
[19:53] And I have the Achievements folder.
[20:01] And the moments folder.
[20:09] Both the moments and the achievement folders belong inside the tabs folder.
[20:14] Okay, perfect. Now I have a well-organized project structure
[20:18] that will make development much easier as the app grows.
[20:22] And that's it for section one.
[20:24] I have my Grateful Moments project set up.
[20:27] My assets are ready to go, including the accent color,
[20:32] and I'm confident that as I add new files, I'll know how to organize them.
[20:37] This is a great start.
[20:39] Now on to section two build a data entry view.
[20:44] I'll build the first view of the demo app,
[20:47] the view where people create their Grateful Moments.
[20:50] I'll add basic navigation so people know where they are in the app,
[20:54] and I'll make it fully functional
[20:56] so people can write what they want for their moment of gratitude.
[21:01] I'll start by creating a new SwiftUI view file named Moment Entry view
[21:06] in the moments folder.
[21:08] So I'll switch to tutorial and scroll down to section two.
[21:15] Step one.
[21:18] Step one creates a new view called Moment Entry view,
[21:21] so I'll copy the name of the view here on line three
[21:27] and I'll switch to Xcode.
[21:30] I'll select the moments folder and I'll use command N for a new file.
[21:37] Now Xcode has templates that provide a basic code structure for you to work
[21:42] with,
[21:43] so I'll make sure iOS is selected.
[21:46] And in the user interface section I'll select SwiftUI View
[21:50] template and click next.
[21:58] I'll name it Moment Entry View.
[21:59] So I'll simply use command V to paste and click create.
[22:05] Great. I now have a SwiftUI view template which imports SwiftUI,
[22:10] declares the view struct and has a body with the hello world text.
[22:16] Then the preview macro calls my view
[22:20] so that it's displayed on the canvas on the right.
[22:24] I'll switch to the tutorial
[22:27] and I'll scroll down to step two.
[22:32] Now I want to create a basic placeholder structure for my view.
[22:37] I want to keep the code in the body view easy to read,
[22:41] so I'll create a variable called Content Stack that will encapsulate the layout
[22:46] in an easy to understand component.
[22:48] So I'll copy the content stack declaration from lines 8
[22:52] to 15 here on the tutorial.
[22:56] Use command C to copy and I'll switch to Xcode.
[23:01] I'll paste the content stack below the body variable.
[23:08] And in the body, I'll replace the Hello World text with content stack.
[23:18] So looking at the content stack,
[23:20] I have a vertical stack or a VStack with two text views,
[23:25] one for the moments title and one for the note.
[23:29] I can see them both on the preview here on the right.
[23:33] The VStack arranges its Subviews in a vertical line aligned
[23:37] to the text leading side.
[23:39] Note that the alignment can also be center and trailing.
[23:46] This automatically updates if you are using a right to left language.
[23:50] Very convenient.
[23:53] And to read more about how to arrange your views,
[23:56] check out the Layout and Style chapter in the SwiftUI tutorials.
[24:01] Another great resource is Apple's Human Interface Guidelines,
[24:05] which can help you design for any Apple platform. So switch to Xcode.
[24:10] I now have my placeholder views in place.
[24:13] They are a great way to quickly place elements on the screen,
[24:16] and I always start with these simpler elements to establish my view structure.
[24:22] I'll go to the tutorials now.
[24:25] I'll scroll down to step three.
[24:29] Now, since I know my view is going to grow vertically,
[24:33] I want to add a scroll view to ensure people can see all of my view,
[24:38] even if it goes beyond the screen.
[24:41] Another benefit of using the scroll view is that it will dismiss
[24:44] the keyboard automatically in case it's scrolled off screen.
[24:49] And that's what the scroll dismisses keyboard modifier does here on line eight.
[24:55] I'll copy its declaration and I'll switch to Xcode.
[25:00] I'll first type scroll View right above the content stack.
[25:03] In the body
[25:06] scroll view, I'll use escape,
[25:09] accept the suggestion, and open and close my curly braces.
[25:14] Says.
[25:16] And finally, I'll paste in the modifier.
[25:20] Now I have a quick tip.
[25:22] Use command option three to open the Quick Help Inspector.
[25:26] It's a great way to learn more about your code
[25:29] and get familiar with the documentation.
[25:32] I want to learn about the scroll dismisses keyboard,
[25:35] so I'll place my cursor on it
[25:37] and the quick help updates with information about it.
[25:41] You can do this with any object you want to learn about.
[25:44] Okay, I now have my view structure with placeholder elements
[25:48] and a scroll view to make my view work as people expect it to.
[25:53] Now I want to let people know where they are in my app.
[25:57] I also want my view to be in a container that enables hierarchical navigation
[26:02] in my app. Think of it as the backbone for moving between screens.
[26:08] I'll go to the tutorial.
[26:10] I'll scroll down to step four where I have the navigation
[26:14] stack encapsulating the scroll view.
[26:17] Here on line five and a navigation title for the view.
[26:21] Here on line ten.
[26:24] So I'll copy the navigation title and I'll switch to Xcode.
[26:29] I'll first type navigation stack right above the scroll view.
[26:40] I'll open the curly braces and go down to the line right below the scroll.
[26:46] Dismisses keyboard,
[26:49] paste the navigation title and finally add the closing curly brace.
[26:56] Now my view has the grateful for title and my view is ready for navigation,
[27:01] which I'll implement later on.
[27:03] Great. My views navigation is all set up with a navigation stack
[27:08] and navigation title to inform people using the app where they are.
[27:15] Now I need to provide a way for people to write what they want for the title
[27:20] and the note of their moment of gratitude.
[27:23] So I'll switch to the tutorial.
[27:25] So I'll scroll down to step five,
[27:27] which adds a text field for the title of the entry
[27:32] and a divider to visually separate the elements on screen,
[27:37] and step six adds the text field for the note of the entry.
[27:41] I'll first copy the declaration of the two state variables up top on lines four
[27:46] and five,
[27:49] and I'll switch to Xcode
[27:52] and paste it up top. After I declare my moment entry view,
[27:58] the state property wrapper indicates that when these variables change,
[28:02] the interface is automatically updated.
[28:05] So I'll switch to the tutorial again,
[28:09] and I'll first copy the text field for the title on lines 19 to 23.
[28:18] I'll switch to Xcode and paste it over the placeholder title text
[28:23] in the content stack.
[28:28] So the text fields text parameter binds to the title
[28:33] and provides a placeholder text element.
[28:36] The title required text gives people context about the field.
[28:40] The text field is then stylized like a title to demonstrate its importance
[28:45] in the visual hierarchy.
[28:48] It uses the font modifier to set a large and bold font.
[28:53] Then the padding modifier adds some space above itself, 48 points to be exact.
[28:59] Now I'll add a divider below the text field
[29:02] to visually separate it from the note below.
[29:05] Okay, great. I now have the title taken care of, so I'll switch to the tutorial
[29:12] and copy the text field for the note on lines 26 to 28.
[29:19] I'll switch to Xcode and replace the placeholder text for note.
[29:26] Now, since I want to allow people
[29:28] to enter notes that are longer than a single line of text,
[29:32] I'm using a slightly different initializer.
[29:34] For this text field. I first provide the placeholder text log.
[29:38] Your small wins, then I bind the text to my note variable,
[29:44] and then the axis dot vertical parameter enables multi-line text input
[29:49] and allows the text field to grow vertically.
[29:51] After that, the multi-line text alignment modifier aligns text
[29:56] to its leading side, and finally,
[29:58] the line limit ensures that the field has space for at least five lines
[30:04] and can grow up until the maximum value an int can have.
[30:09] This five line minimum is a great way
[30:11] to let people know the field accepts multiple lines.
[30:14] To test this, I'll run the app in the simulator.
[30:17] I can click on the run button at the top of the navigator,
[30:21] or use command R to run the project.
[30:26] Once the app loads in the simulator.
[30:29] Oh wait, I did not expect to see this.
[30:32] Hello world! I was expecting to see my moments entry view.
[30:36] Oh yes, I didn't actually include it in my app, so I'll go back to Xcode.
[30:43] I'll click on the GratefulMomentsApp file which is the entry point of my app.
[30:48] The main macro here, along with the app protocol,
[30:51] mark this file as the entry point for my app.
[30:55] Now I'll place my cursor on Contentview
[30:58] and use Command Forward Slash to comment the line out.
[31:03] Then I'll add my moment and review.
[31:07] Okay, I'll run the app using command R,
[31:10] and I can now test the multi-line text field by adding a long piece of text.
[31:15] So I'll type in.
[31:19] I'm having
[31:21] a great time
[31:24] with this code-along.
[31:27] I'll select all and copy and paste
[31:31] the text to see my text field growing because of the line limit I set on it.
[31:37] Note that in the simulator I can show
[31:39] or hide the software keyboard using the command k.
[31:43] I can also go to the menu bar and select iOS keyboard
[31:48] and toggle Software keyboard.
[31:52] Now I will swipe up and down.
[31:56] Now I'll swipe down until the keyboard is dismissed.
[31:59] Without this modifier, the keyboard would remain visible.
[32:04] This blocks the view of some of my content.
[32:07] Now people can use a text fields to give their moment a title
[32:11] and write a note about it, which can be short or very detailed.
[32:15] Amazing! That marks the end
[32:17] of section two where I have the first functional view of my app.
[32:21] I have a title that tells people where they are in my app,
[32:24] and I have a way to navigate using the navigation stack.
[32:28] I also have fully functional and styled text fields to capture people's input,
[32:34] and as a bonus, I've set up the project to enable testing in the simulator.
[32:39] In section three, I'll add a photo picker
[32:42] so that people can use their own photos
[32:44] and associate them with the Grateful Moments.
[32:47] I'll build a placeholder view to use when there is no image selected.
[32:52] I'll use the PhotosUI framework to present the system photo picker.
[32:56] Then I'll load the selected image from the photo library into the app.
[33:00] I'll first create a placeholder view that serves
[33:03] as an indication that a photo can be added.
[33:06] So I'll switch to the tutorial.
[33:11] I'll scroll down to section three.
[33:15] Step one where the PhotosUI framework is imported necessary
[33:20] to present the system photo picker.
[33:22] The PhotosUI framework provides basic access to the photo library
[33:26] on the device. It handles permission requests
[33:29] and manages those interactions for you.
[33:32] I'll go ahead and scroll to step two,
[33:35] where the photo picker variable is declared along
[33:38] with the image my placeholder.
[33:40] So I'll copy the code from lines 18 to 25 and switch to Xcode.
[33:50] I'll first open my moment entry view file,
[33:54] and up top I'll import the PhotosUI.
[33:59] Why?
[34:04] Then below my body, I'll paste the photo picker variable.
[34:12] And then I'll call it in the content stack.
[34:16] So I'll copy photo picker, go down to the content stack,
[34:20] and right after the note text field I'll paste in photo Picker.
[34:24] Great. Now I have my placeholder image.
[34:27] It uses an SF Symbol called Photo.badge.plus.fill. Where did I get that from?
[34:34] I got that from SF Symbol.
[34:36] They provide thousands of consistent,
[34:39] highly configurable symbols that you can use in your app.
[34:43] There are great in toolbars, tab bars and context menus.
[34:47] You can download the SF Symbol app from Apple's developer website.
[34:51] The app is a great way to browse
[34:52] which symbols are available for you to use in your app.
[34:56] Okay, I'll switch to Xcode to explain the modifiers I have on the image,
[35:02] I'll scroll back up to it.
[35:04] And now, since SF Symbol behave like text,
[35:08] I'm able to use text modifiers such
[35:10] as the font modifier here set to large title.
[35:14] I'll select the large title, delete it,
[35:17] and press escape to list the other options I have.
[35:22] I'll select headline.
[35:26] And notice how my photo symbol is much smaller.
[35:29] I'll undo this change and put it back to large title.
[35:35] Next, the frame height is set to 250 points
[35:40] and the max width is set to infinity.
[35:44] I'll come in. Both of these line out to demonstrate their effect
[35:48] in the preview pane. The frame modifier is essential
[35:52] to determine how much space you want your views to occupy on the screen,
[35:56] so I'll remove the comments from the frame lines.
[35:59] And now comment the background modifier.
[36:02] The background modifier allows me to add a color to my views.
[36:06] I'll uncomment the line and note that the color is initialized with 40% white
[36:12] and 32% opacity. It gives this light gray with some transparency,
[36:19] and I'll comment the line again,
[36:21] because I want to demonstrate how to use the system colors
[36:24] and the color sets I defined at the start of the session.
[36:28] So I'll type dot background
[36:32] and inside the parenthesis I'll type in red.
[36:37] This is a system color,
[36:38] but I can also use the color that I defined in my color sets the ocean color
[36:44] for example.
[36:47] I'll undo all this.
[36:50] And finally the clip shape modifier literally Clips the views with a shape.
[36:56] I'm using the rounded rectangle shape with a corner radius of 16 points.
[37:01] Shapes are a great way to enhance your interface with different kinds
[37:04] of rectangles and circles.
[37:07] For example, I can change the rounded rectangle to a capsule shape.
[37:17] Great, right? I'll undo this change
[37:22] and keep going. Okay,
[37:24] I now have my placeholder view stylized
[37:27] and ready to be part of the photo picker implementation.
[37:32] Next, I'll use the PhotosUI framework
[37:35] to present the system photo picker that allows people
[37:38] to select an image from their photo library, so I'll switch to the tutorial.
[37:45] I'll scroll down to step three and on line seven,
[37:51] an optional photo PhotosUI item named Newimage is declared
[37:55] PhotosUI item is the data type returned by the photo picker,
[38:00] which I'll handle shortly.
[38:02] So I'll copy the line line seven and switch to Xcode
[38:08] and paste it right after my other variables at the top of the code.
[38:14] I'll switch back to the tutorial,
[38:17] and on line 20, the photo picker is added to encapsulate the image.
[38:23] I'll copy this line and switch to Xcode and paste it right above the image.
[38:30] In Photos Picker
[38:33] and I'll add my closing braces.
[38:37] The photo picker binds to the new image variable to store the selected image.
[38:42] The image now acts as a button that presents the photo picker,
[38:46] which I'll go ahead and test on the preview.
[38:49] I'll click on the image area Nigeria and the photo picker is presented.
[38:53] I'll select the photo.
[38:55] The picker is dismissed automatically.
[38:58] However, no photo is displayed.
[39:01] This is expected since there are a few extra steps to get there.
[39:05] But for now, I'm happy that I can present the system photo picker
[39:09] and allow people to select an image from their photo library.
[39:14] Now I want to update my interface.
[39:16] When an image is selected,
[39:18] I'll need to look out for changes of the new image variable.
[39:22] A photo picker item and extract the image data from it.
[39:27] This conversion allows me to use SwiftData to store the image
[39:31] and to convert it to a UIImage, which I can present using SwiftUI.
[39:36] So I'll switch to the tutorial.
[39:38] I'll scroll down to step four.
[39:42] Which adds the on change of new image modifier.
[39:46] It is triggered any time the value of new image changes.
[39:50] In other words, when a photo is selected in the photos picker.
[39:53] When that happens, the guard let statement
[39:56] on line 29 makes sure new image has a value.
[40:01] In other words, it's not nil.
[40:03] So I'll scroll down to step five, which declares an image data variable on top.
[40:10] This is an optional datatype
[40:12] which will hold the data of the converted photo picker item.
[40:17] This occurs on line 32 within an asynchronous task.
[40:23] It transferred the image from the photos library to the app.
[40:28] Now image data is set by using.
[40:30] Try to handle any errors
[40:33] and await to suspend execution until the image data is loaded.
[40:38] The image is loaded by using load Transferable with data as the type.
[40:43] The Transferable protocol allows objects to be shared
[40:46] or transferred between apps.
[40:49] In this case, I'm asking the photos picker item
[40:52] to give me the image as a data type.
[40:55] Okay, I'll start by copying line seven.
[40:58] The optional data declaration.
[41:03] I'll switch to Xcode and up top
[41:07] I'll paste in the image data right above the new image variable,
[41:12] just to keep it consistent with the tutorial. I'll switch back to the tutorial
[41:17] and copy the entire on change modifier from lines 29 to 34.
[41:27] I'll switch back again to Xcode.
[41:35] And paste it below the photos picker.
[41:39] Okay, image data is taken care of.
[41:42] Now the interface needs to be updated to show it.
[41:46] So I'll switch to the tutorial.
[41:50] I'll scroll to step six, which adds a group around the placeholder icon,
[41:56] carrying with it the clip shape.
[41:59] I'll continue to scroll to step seven,
[42:02] which adds an if statement to show a selected image if there is one,
[42:07] or show the placeholder icon if there is none.
[42:11] Now the group allows me to apply a modifier
[42:15] to all views encapsulated in it all at once.
[42:19] In other words, the clip shape will be applied to both the selected image
[42:23] and the placeholder icon.
[42:25] The if first verifies if there's an image data
[42:29] and then converts it to a UIImage.
[42:32] If both succeed, an image is displayed and stylized,
[42:36] otherwise the placeholder icon is displayed.
[42:40] Okay, I'll copy the entire group code from lines 22 to line 35.
[42:49] I'll switch to Xcode and I'll paste it over the entire placeholder image code.
[43:02] Great. My photo picker is ready for testing.
[43:07] I'll click on the image area.
[43:10] I'll select the photo and it works.
[43:13] The image is displayed instead of the placeholder icon.
[43:17] Now on line 32, the resizable modifier makes the image stretchable.
[43:24] Without it, the image uses its original pixel size
[43:28] and won't adapt to different container sizes.
[43:31] Also, it must come before any scaling modifier.
[43:36] The scaled to fit modifier scales the image uniformly,
[43:40] maintaining its aspect ratio.
[43:44] Okay. My view is looking great now,
[43:47] and I'm transferring the selected image from the photo library into my app.
[43:52] And I've reached the end of section three.
[43:54] My app is really coming together.
[43:56] I now have a placeholder view displayed when there is no image selected.
[44:01] I've used the PhotosUI framework to present the system photo picker,
[44:05] and I've loaded the selected image from the photo library into the app.
[44:11] Now I'll start section four.
[44:14] This is the biggest section of them all and is crucial for the app.
[44:19] Create a data container.
[44:21] I'll use the SwiftData framework to set up persistence in my app.
[44:26] I'll build a data model that captures the information
[44:29] for each Grateful Moments.
[44:32] I'll also create some sample data I can visualize in SwiftUI.
[44:35] Previews are a great way to test the layout of my app.
[44:40] Then I'll create the necessary infrastructure to handle my data
[44:44] and connect it to the app.
[44:47] I'll start by creating my data model the moment class.
[44:51] I'll switch to the tutorial.
[44:54] I'll scroll down to section four.
[44:58] And scroll by steps one, two, three and four.
[45:05] That gives me the complete code for the moment class.
[45:09] For reference, now I'll switch to Xcode,
[45:13] where I'll start by creating a new file for the moment class.
[45:18] I'll click on the models folder and use command N to create a new file.
[45:25] I'll make sure iOS is selected up top,
[45:28] and in the source section I'll select Swift file,
[45:32] which gives me an almost blank file.
[45:35] I'll click next
[45:37] and name it moment
[45:41] and click create.
[45:43] Okay. File created. And I'll start by importing SwiftData and UIKit,
[45:49] which I'll need for handling UI images.
[45:52] So I'll duplicate the foundation import I'll import SwiftData,
[45:58] and I'll import UIKit.
[46:03] Next I'll declare the class moment.
[46:11] I'll open and close my curly braces.
[46:14] Now I'll add the model macro above the moment class to register it
[46:19] with SwiftData.
[46:23] Okay, now I have an error
[46:25] because I can't have an empty class without an init function,
[46:29] so I'll start by declaring the class properties,
[46:33] which I'll copy from the tutorials.
[46:35] So I'll switch to the tutorials and I'll copy line seven through ten.
[46:42] I'll switch back to Xcode and inside the class moment
[46:47] I'll paste in my variables.
[46:50] I now have a title and a note variable to hold the text people enter.
[46:55] I have image data to hold the image that people can add to a moment,
[47:00] and a timestamp to know when the entry was created.
[47:05] Now to create the init function, I'll start out by typing init.
[47:09] I'll hit escape
[47:12] and based on the variables I just declared,
[47:15] an almost perfect init function is suggested.
[47:19] I'll accept it using return.
[47:22] Pretty cool right? I have all my parameters
[47:25] and all of my instance properties self, dot, text, self, dot note, and so on.
[47:31] Being set,
[47:33] the init function requires a title and a note,
[47:36] while image data is optional, defaulting to nil.
[47:41] Now I said almost perfect
[47:43] because I want to make the timestamp parameter optional as well.
[47:47] I want to give it a default value of now, so after date
[47:53] I'll set it equals to dot.
[47:55] Now
[47:57] that now is a shorthand
[47:59] for the static method date.now. It is only allowed if Swift
[48:03] can infer the expected type, and that's the case in my init function,
[48:09] where the timestamp parameter is explicitly declared as a date.
[48:15] I'll switch back to Xcode
[48:17] and my init function is ready to be used.
[48:21] Now I need to add one more thing to the moment class.
[48:26] Note that image data is a data object
[48:29] and not a UIImage object that SwiftUI can show on the screen.
[48:35] SwiftData can only store information of certain types,
[48:39] and UIImage is not one of them.
[48:42] SwiftUI views can only show certain types of objects,
[48:45] and data is not one of them.
[48:49] So I need a convenient way to safely convert the data into a UIImage.
[48:55] I'll switch over to the tutorial,
[48:57] and I'll copy the declaration of image from lines 19 to 23.
[49:04] I'll switch to Xcode and I'll paste the code right below the init function.
[49:12] The image variable is an optional UI image
[49:15] and is computed by applying a flatMap to image data.
[49:20] flatMap returns nil if image data itself is nil.
[49:25] In other words, if image data has no value, image is set to nil.
[49:30] Now if image data has a value,
[49:33] then the closure is called
[49:35] and a UIImage is initialized using the unwrapped image data
[49:40] represented by the dollar zero.
[49:43] If for some reason the UIImage initialization fails, it will return nil.
[49:48] If all goes well. The UIImage is returned.
[49:53] Now the same result can be achieved by using the if let pattern.
[49:58] It first checks if image data has a value.
[50:01] If it does, it returns a UIImage if not, it returns nil.
[50:07] The flatMap elegantly handles both nil image data
[50:11] and invalid UIImage initializations in one function.
[50:16] It's a bit more concise.
[50:18] However, they both provide the same results.
[50:23] Great. I now have a custom initializer for the moment class.
[50:29] Now I'll provide my SwiftUI preview with sample data.
[50:35] Every time I make a new view from my app.
[50:38] I try to think about the different kinds of data it can represent.
[50:43] I make samples of data that could exist in my app,
[50:47] and try to represent different edge cases
[50:50] to make sure my UI handles everything.
[50:52] As I'd expect with SwiftData,
[50:56] I can create sample data
[50:57] and inject it into my app for testing in SwiftUI previews
[51:02] and to keep my code organized.
[51:05] I'll create an extension of the moment class.
[51:08] An extension is a great way to add new functionality to an existing type,
[51:13] even if you don't have access to the original source code.
[51:16] So below the moment class, I'll declare an extension of the moment class.
[51:26] Extension
[51:28] Of my moment class. I'll open and close my curly braces.
[51:35] I'll type static, let sampledata equal and open
[51:41] and close brackets to indicate sample data is an array.
[51:45] Now static means the property belongs to the type and not an instance of it.
[51:51] For example, my sample data is shared by every instance of the moment class.
[51:58] Instance properties, on the other hand,
[52:00] are private or belong to their instance.
[52:04] Every moment has a different title.
[52:07] Note, image, data and timestamp
[52:11] encode. A static property is called using the name of the class itself.
[52:16] Then the property name.
[52:18] An instance property belongs to an initialized object in the example.
[52:23] Here, the instance property title belongs to my moment.
[52:27] An instance of the moment.
[52:29] Class. Okay. Now I want to give you another quick tip.
[52:34] The sample data array needs to be populated with example moment objects.
[52:39] So I'll start typing moment.
[52:44] And use escape for code completion.
[52:47] I'll select the moment title.
[52:49] Note initializer and hit return to accept it.
[52:54] That's great. However, only the required parameters are filled out.
[52:59] I'll undo
[53:02] and use escape again to select the initializer.
[53:06] But this time I'll use option return.
[53:10] Now I have all the parameters available to populate.
[53:15] Fortunately, I don't need to do this manually.
[53:18] The tutorials have some sample data available to use.
[53:22] So I'll switch to the tutorial in step four,
[53:25] the sample data array is created with a few different kinds of moments.
[53:30] So I'll copy the entire extension from lines 26 to 56.
[53:41] I'll switch to Xcode
[53:44] and paste it over the entire extension I typed in previously.
[53:52] Note that the first moment in the sample data array has a short title
[53:58] and a short note, but no image.
[54:02] The second one has a longer title, a much longer note, and an image.
[54:09] And the fourth moment has only a title, no note and no image.
[54:14] And above sample data I have three static variables sample, long text sample,
[54:22] and image sample
[54:25] that makes it convenient to get different moments by name.
[54:29] All of this to make it easier to perform my UI tests.
[54:33] Great! I now have some sample data I can use to test my interface
[54:38] in the SwiftUI preview.
[54:41] Now I'll create the necessary infrastructure to handle my data
[54:45] and connect it to the app.
[54:47] I will place it all into one file,
[54:50] ensuring the logic stays self-contained and easy to follow.
[54:54] I'll switch to the tutorial and scroll all the way down to step ten.
[55:03] Step ten has the entire code for data container.
[55:08] So I'll copy this entire file.
[55:14] And switch to Xcode. Well, I'll create a new file.
[55:19] I'll first select the logic folder.
[55:23] and use command N to create a new file.
[55:27] The Swift file template is already selected,
[55:30] so I'll click on next and name it Data Container.
[55:38] I'll click create.
[55:42] And then I'll paste the code in and go here to the top of the file.
[55:49] It starts with two imports.
[55:51] SwiftData and SwiftUI.
[55:53] Then a class named Data container with two macros.
[55:59] @Observable, which tells SwiftUI to observe changes in the object
[56:04] and instantly refresh the UI.
[56:07] Then main actor to prevent any background thread from accessing SwiftUI
[56:12] or the SwiftData context, which both need to be on the main thread.
[56:20] Next I have the declaration of the model container,
[56:24] which represents the SwiftData database for my app.
[56:29] Following that context is a computed convenience variable
[56:33] which returns the model container's main context.
[56:37] The main context is the class that allows me to insert,
[56:40] fetch or delete objects in the database.
[56:43] Providing a shorter name
[56:44] to access an internal property like this is a common pattern I use
[56:49] to improve the readability of my code.
[56:51] Next, the custom initializer accepts one parameter include
[56:56] sample moments defaulting to false for my SwiftUI preview.
[57:01] I'll set include sample moments to true
[57:04] because I want to use my sample data in the SwiftUI preview for the real app.
[57:10] I'll set it to false because I want people to see only the data they create
[57:14] and not my sample data.
[57:17] This is a convenient way to quickly change between testing
[57:20] and real life scenarios in my development environment.
[57:24] Note that include sample moments is used on line 29 for the is stored
[57:29] in memory only parameter for model configuration.
[57:33] So if include sample moments is true.
[57:36] Is stored in memory only is also true,
[57:39] indicating the data will be stored temporarily.
[57:43] This means that any data you create will be removed once you relaunch the app.
[57:49] Now when running the real app,
[57:51] include sample moments will be set to false and data will be persisted on disk.
[57:57] In other words, the data will not be removed.
[58:00] Even if you close the app, force quit the app or restart the phone.
[58:05] To delete the data, you would need to delete the app.
[58:12] Now include sample moments is also used on line 36
[58:18] to determine if the load sample moments function is called or not.
[58:22] And on line 46, the load sample moments function loops through
[58:28] all the sample data from the moment class,
[58:31] and inserts each moment into the context.
[58:35] Now I'll go back up to line 24, where I start to configure the model container.
[58:42] Right now I only have one type of data moments,
[58:46] so I'll use the schema to tell SwiftData which data types I care about.
[58:52] Schema is an array with only one item moment,
[58:56] which returns the type of the object. If I had more data types,
[59:00] I'd add those to this array
[59:01] so SwiftData knows what types to look out for on line 29. The schema,
[59:07] along with include sample moments,
[59:09] is used when initializing the model configuration.
[59:13] Model configuration is then used on line 33
[59:16] when initializing the model container.
[59:20] Now usually things are successful,
[59:23] but it's important to handle the unexpected scenario of failure.
[59:27] Initializing the model container
[59:29] and saving the context on line 39 can fail if the device storage is full,
[59:35] or if there's an invalid configuration.
[59:39] To be resilient, the do block handles the expected case,
[59:43] while the catch block handles errors on line 40, it throws a fatal error.
[59:49] If either of these tries fail, fatal error crashes your app.
[59:54] I use this when I want to be really aware of something going wrong.
[59:59] Now, since my app relies heavily on SwiftData,
[01:00:02] I need to catch any related errors immediately.
[01:00:05] Finally, I need a way to connect my sample data to my SwiftUI preview.
[01:00:11] I'll scroll down to line 54.
[01:00:16] Where a data container is declared for exactly that purpose.
[01:00:22] It has include sample moments set to true meaning the data is temporary
[01:00:27] and that the sample moments will load immediately.
[01:00:30] Great. Now that I have the data,
[01:00:33] I need to expose it to SwiftUI preview on line 57. To do that,
[01:00:38] I'll make the sample data accessible to all views,
[01:00:41] and I'll register the model container with SwiftData.
[01:00:45] The environment modifier on line 60 injects the sample container data
[01:00:49] into the environment and makes the data accessible to any view
[01:00:53] in the hierarchy. And then on the next line,
[01:00:56] the model container modifier registers the model container with SwiftData.
[01:01:02] Okay. Almost there. I'll switch to the tutorial.
[01:01:06] I'll scroll to step 11 where the data container is connected to the app,
[01:01:11] so I'll copy the entire code for the Grateful Moments app file
[01:01:15] and I'll switch to Xcode.
[01:01:22] I'll click on the GratefulMomentsApp file.
[01:01:27] I'll select
[01:01:30] all the code and paste over it.
[01:01:34] A few changes were made here. Import SwiftData on line nine
[01:01:39] and on line 14. An instance of data containers created.
[01:01:45] Note that the include sample moments parameter is omitted
[01:01:48] and therefore defaults to false, which means that when I run the app,
[01:01:53] I do not load sample moments and the data is persisted in memory.
[01:01:58] Then line 20 injects the data container into the environment,
[01:02:04] just like I did before with the view extension.
[01:02:07] With this, any view within the Content Views hierarchy can access
[01:02:11] the data container using the environment property wrapper
[01:02:16] and on line 22. The Data Containers model container is attached
[01:02:21] to the WindowGroup to register it with SwiftData.
[01:02:25] Great. This registers my data container with SwiftData
[01:02:29] and gives me access to all the SwiftData features in my app I'll need later on.
[01:02:35] Great! I now have data structures connected to my app.
[01:02:40] And that's it for section four.
[01:02:42] I now have the data model for my moment object.
[01:02:45] I have convenience methods to show sample data in my SwiftUI preview,
[01:02:50] and I have all the necessary infrastructure to handle my data.
[01:02:54] Now on to section five,
[01:02:56] the last section where I'll add save and cancel features.
[01:03:02] This is where I'll connect all the pieces of my app so people
[01:03:05] can save their moments of gratitude in the app,
[01:03:09] I'll Connect my view and the preview to my data container.
[01:03:13] I'll add, save and cancel buttons on the toolbar for familiar navigation,
[01:03:17] and along the way I'll introduce some data validation by
[01:03:20] disabling different parts of the UI until all the requirements are met.
[01:03:25] I need to access the data container injected in the apps environment
[01:03:29] and provide the preview with the same.
[01:03:32] So I'll switch to the tutorial.
[01:03:35] I'll scroll down to section five, step one,
[01:03:38] which on line ten declares a variable named data container.
[01:03:44] The environment variable gives this view.
[01:03:46] Access to the data container instance further down line 68
[01:03:52] adds the Sampledata container modifier to the preview,
[01:03:56] giving it access to the environment and model container.
[01:04:00] So I'll copy line 68.
[01:04:04] I'll switch to Xcode.
[01:04:08] I'll click on my moment entry view.
[01:04:11] Go to the bottom of the file
[01:04:13] and paste my sample data container below the moment entry view in preview.
[01:04:20] I'll switch back to the tutorial and copy line ten.
[01:04:28] Switch to Xcode and paste it up top.
[01:04:37] Okay, I now have access to my data container in my view
[01:04:41] and in SwiftUI preview to enable my SwiftData operations.
[01:04:46] Now I need to add buttons to save the information entered on my view,
[01:04:50] along with a cancel button on the toolbar for a familiar navigation.
[01:04:54] I'll switch to this tutorial.
[01:04:57] I'll scroll down to step two,
[01:04:59] which adds the toolbar with a button to let people save their entries.
[01:05:05] I'll copy the code from lines 19 to 25 and switch to Xcode.
[01:05:15] I'll paste the code right below the scroll view modifiers.
[01:05:22] And the preview now has a button with a checkmark on the top right
[01:05:25] of my screen.
[01:05:27] In the code, the Scroll Views toolbar contains a toolbar item
[01:05:31] with a confirmation action placement.
[01:05:35] Now, the toolbar item has a button with a title ad and a system image.
[01:05:41] An SF Symbol named checkmark.
[01:05:44] The title ad is not shown because the button is placed in the toolbar.
[01:05:50] By default, only its icon is shown
[01:05:53] depending on where I place the button.
[01:05:55] The default styling changes,
[01:05:58] so I'll go back to the tutorial.
[01:06:01] I'll scroll to step three,
[01:06:04] which starts adding the necessary code to add a moment of gratitude.
[01:06:09] I'll first need to create a moment using the state variables my view has,
[01:06:13] so I'll copy the code from lines 22 to 27.
[01:06:19] And I'll switch to Xcode
[01:06:23] and inside the buttons action I'll paste the code.
[01:06:28] Note that each parameter of the init function is in a new line.
[01:06:32] This is a matter of personal preference. It makes the code more readable.
[01:06:36] I get the same results if the initializer was all in one line,
[01:06:41] so I'll switch to the tutorial and scroll to step four,
[01:06:45] which import SwiftData up top,
[01:06:47] enabling me to insert the moment into my model's context on line 30
[01:06:53] and then save it on line 32.
[01:06:57] Once those operations are successful, the view is dismissed.
[01:07:02] So I'll start by copying line 11 and I'll switch to Xcode,
[01:07:09] where I'll first go up to the top and import SwiftData.
[01:07:17] And then I'll paste my code before the data container
[01:07:21] to keep my code aligned with the tutorial.
[01:07:25] The SwiftUI environment provides this dismiss action,
[01:07:29] which closes the current sheet, popover or full screen presentation.
[01:07:35] I'll switch to the tutorial.
[01:07:37] I'll copy line 30,
[01:07:41] which inserts the new moment into the context of my data container.
[01:07:45] In SwiftData, you first stage the changes in memory
[01:07:49] and track them for validation and relationships.
[01:07:52] Then you try to save the context
[01:07:55] and commit the changes to the persistent store on disk.
[01:07:58] Risk. This ensures data consistency.
[01:08:01] It allows for error handling if the save fails.
[01:08:05] So I'll copy the code from line 30 to 36
[01:08:10] and I'll switch to Xcode.
[01:08:13] I'll paste the code right after I create the new moment down on line 38.
[01:08:22] In the do block, I try to save the context and then I dismiss the view.
[01:08:28] The catch block handles any errors by doing nothing.
[01:08:32] In other words, it does not dismiss the view.
[01:08:35] To allow for another save attempt.
[01:08:38] I'll switch to the tutorial.
[01:08:40] I'll scroll to step five where I add my first piece of data validation.
[01:08:47] If a moment has no title, I want to prevent it from being saved,
[01:08:51] so I'll disable the app button.
[01:08:54] If that is the case,
[01:08:56] I'll copy the code on line 38,
[01:09:00] and I'll switch to Xcode and paste it after the closing bracket of the button.
[01:09:09] This disables the button if the title is empty.
[01:09:13] I can now test this in the preview.
[01:09:15] I'll type in the letter A in the title,
[01:09:19] and the add button immediately changes from gray
[01:09:22] to Ember my accent color indicating it is now active.
[01:09:27] Great. I now have the add button on the toolbar.
[01:09:31] The button enables saving as soon as the title is not empty.
[01:09:36] Now I need a way to cancel out of the view
[01:09:39] and close it without accidentally losing data.
[01:09:43] I'll switch to the tutorial.
[01:09:46] I'll scroll to step six
[01:09:49] and copy the is showing cancel confirmation declaration on line ten.
[01:09:56] I'll switch to Xcode and paste it up top after my other variables.
[01:10:02] I'll use this variable to control the confirmation dialogs presentation.
[01:10:07] It's set to false to ensure the confirmation dialog is not displayed
[01:10:11] when the view opens.
[01:10:13] I'll switch back to the tutorial
[01:10:16] and copy the toolbar item with the cancel button.
[01:10:19] On lines 23 to 27.
[01:10:26] I'll switch to Xcode and paste the code above the add toolbar.
[01:10:34] The order of these toolbar items does not matter here.
[01:10:37] I control where they are positioned via the placement
[01:10:40] parameter of the toolbar item.
[01:10:44] This toolbar item uses the cancellation action placement,
[01:10:48] which is on the left side of the toolbar.
[01:10:50] The button uses the Xmark SF Symbol to represent the cancel action.
[01:10:57] Now the text cancel is not shown on the toolbar,
[01:11:00] just like the add button and the button's action sets,
[01:11:05] the is showing cancel confirmation to true,
[01:11:08] indicating that a confirmation dialog has to be displayed.
[01:11:12] I'll switch to the tutorial.
[01:11:14] I'll scroll to step seven.
[01:11:18] Which adds the confirmation dialog,
[01:11:21] which avoids people accidentally discarding the information they've entered.
[01:11:26] And I'll scroll to step eight, which adds the dismiss action.
[01:11:30] If the discard button is used,
[01:11:34] it's good practice to ask for confirmation any time you're about
[01:11:38] to discard information people have entered.
[01:11:41] So I'll copy the confirmation dialog code from line 27 to 31.
[01:11:50] I'll switch to Xcode and I'll paste it below the cancel button.
[01:12:01] The confirmation dialog has Discard Moment as its title.
[01:12:05] It binds to the is showing cancel confirmation variable
[01:12:08] to determine if it should be presented when it is presented.
[01:12:13] The button is shown in the confirmation dialog.
[01:12:17] It has discard moment as its message and destructive as its role,
[01:12:23] and if it's used, the dismiss function is called.
[01:12:26] Okay, that's taken care of.
[01:12:29] I'll switch to the tutorial.
[01:12:31] I'll scroll to step nine,
[01:12:34] which adds the last data validation I need.
[01:12:38] So here on line 25, if the title, the note and the image are empty,
[01:12:44] there is no risk of data loss.
[01:12:46] This means that I can dismiss my view Immediately without
[01:12:50] showing the confirmation dialog.
[01:12:53] Otherwise, if information was already entered, I would need to show the dialog.
[01:12:58] I'll copy the code from lines 25 to line 27, and I'll switch to Xcode.
[01:13:08] I'll paste it right above where I set is showing cancel confirmation equals
[01:13:13] to true.
[01:13:17] And right after it I'll add my closing braces.
[01:13:22] Great. I can now test some of this functionality in the SwiftUI preview.
[01:13:27] I'll type in the letter A in the note and I'll click on the cancel button.
[01:13:33] The confirmation dialog appears as expected since the note has a letter A. Now,
[01:13:38] if I remove the A and click on cancel again,
[01:13:43] the confirmation dialog does not show up as expected.
[01:13:47] Did.
[01:13:49] Okay, now I have a cancel button which prevents data loss by showing an alert
[01:13:54] when needed. And my app is now really functional.
[01:13:58] The information captured by my views is connected to SwiftData for persistence.
[01:14:04] The toolbar now has familiar buttons people can use to manage their entry,
[01:14:09] and people can only save entries once they've provided enough information.
[01:14:15] And this is as far as this tutorial goes.
[01:14:18] I've completed all the steps in every section,
[01:14:21] but now I want to add a final touch.
[01:14:25] A bonus for you that is not in this tutorial.
[01:14:29] I want to show you the moment entry view being presented
[01:14:32] and dismissed in the simulator.
[01:14:35] I'll present it as a sheet from the content view, so I'll switch to Xcode.
[01:14:40] I'll go to the Content view file.
[01:14:45] And at the top I'll declare a variable to control the display of my sheet.
[01:14:53] It's a state private var called is presented of type bool.
[01:14:58] Set to false. So at state
[01:15:02] private var
[01:15:05] is presented equals to false.
[01:15:12] Then I'll delete what's in the VStack and add a button.
[01:15:22] I'll select the title key action initializer and hit return to accept it.
[01:15:31] I'll type in create a Grateful Moment.
[01:15:36] I'll hit Tab and return to create the actions.
[01:15:40] Closure where I'll set is presented Entered equals to true.
[01:15:47] Finally, I'll style the button with button style bordered
[01:15:52] to give it some visual importance.
[01:16:01] Next I'll add a sheet modifier.
[01:16:06] I'll type sheet
[01:16:09] and hit escape and select the Ispresented content initializer and hit return.
[01:16:17] I'll bind the Ispresented variable to it,
[01:16:20] hit tab and return to create the content closure
[01:16:25] where I'll type in moment and review.
[01:16:31] And that's it. I'll use command R to run the app in the simulator,
[01:16:37] and once it's loaded,
[01:16:38] I'll click on the create a Grateful Moments button And the sheet is presented.
[01:16:45] Now I'll demonstrate how useful this is.
[01:16:50] At the top, I'll enter the title.
[01:16:52] I'm grateful for completing the tutorial
[01:16:58] and in my small wins I'll say I learned how to add a photo.
[01:17:10] I'll tap the button to launch the photo picker and select the waterfall.
[01:17:16] This is awesome! This interface makes it easy to log Grateful Moments.
[01:17:21] I'll switch to the tutorial to highlight one more thing.
[01:17:28] I'll scroll down to the Check your Understanding section
[01:17:30] where you can test your knowledge.
[01:17:33] I'll leave this as an exercise for you to do at home.
[01:17:36] A bit further down you can move on
[01:17:38] to the next tutorial called Use a custom layout view
[01:17:42] and keep building the Grateful Moments demo app.
[01:17:46] In that tutorial, you'll actually display the entries created
[01:17:49] in the moments entry view
[01:17:51] in a list using a very cool custom hexagon layout showing each entry's details.
[01:17:58] Now, before I let you go, here are some next steps.
[01:18:03] Take the Grateful Moments app to the next level
[01:18:06] and complete the remaining tutorials.
[01:18:09] You'll visualize the entries people create and add features like badges
[01:18:13] and streak indicators, visualizing how often people log their Grateful Moments.
[01:18:19] Customize the app with your own ideas.
[01:18:22] Change values and arguments to turn the Grateful Moments app into other types
[01:18:27] of habit tracking apps.
[01:18:29] For example, an app that tracks studying, exercising,
[01:18:33] or any other lifestyle change.
[01:18:36] Finally, check out the Apple Developer documentation.
[01:18:40] There are many resources available at Developer.apple.com,
[01:18:44] including sample projects,
[01:18:47] videos and articles. These are great ways to build the skills to design
[01:18:53] and develop for Apple platforms.
[01:18:56] Thanks for joining me.
[01:18:57] Keep on learning and building apps.
[01:19:01] Wow, that was awesome.
[01:19:03] Thank you Lucas. Oh, it's so cool to have a familiar face from the code-along.
[01:19:09] And wow, I know that that was a lot to take in. If you want
[01:19:13] to revisit this code-along later or share it with a friend,
[01:19:16] I have really great news.
[01:19:19] This recording will be available soon on the Apple Developer App website
[01:19:24] and on YouTube.
[01:19:26] Now Lucas you and your team have created all of the tutorials.
[01:19:30] I've got to ask, what was the biggest highlight of creating that material?
[01:19:35] Well, I think one of the highlights was just to see the attention
[01:19:40] and the care for every detail that went into it.
[01:19:43] Each step, each preview, each line of code, it was really thought through.
[01:19:48] Always with the learner in mind.
[01:19:50] Yeah, make learning easier.
[01:19:52] I really appreciate how, like,
[01:19:55] there's so much progress that could be made at every step.
[01:19:58] It feels intentional.
[01:19:59] And for each tour you you have a as a learner,
[01:20:02] you have an understanding of what skills you learn
[01:20:05] and the confidence that it'll take you through every step.
[01:20:09] So and just the exposure
[01:20:10] to new frameworks like it kind of removes that barrier to entry.
[01:20:13] So I think it's a great resource now not to put you on the spot,
[01:20:16] but do you have a favorite tutorial?
[01:20:18] You mentioned in the code-along that there are seven. Yeah.
[01:20:21] Which one? Which one really stands out to you or was the most fun to make?
[01:20:26] I think this one that we just saw was my favorite one,
[01:20:30] because it gathers everything you learn from app design,
[01:20:34] SwiftUI and data modeling.
[01:20:36] And start applying it to a new app where
[01:20:39] which is developed fully in the tutorial.
[01:20:41] So I think this one is a great place.
[01:20:44] It's one of my favorite ones. It has a strong base. It exposes
[01:20:46] you to SwiftData, so it ties everything that you've learned
[01:20:49] so far in the tutorials into a good starting point.
[01:20:53] Yeah, I love how the principles of, you know,
[01:20:56] getting like getting into SwiftUI, getting into Xcode for the first time,
[01:21:00] using SwiftData to store information from your app and
[01:21:04] and get it back the next time you open the app.
[01:21:06] I feel like these are all really valuable fundamentals that can be applied,
[01:21:10] whether you're just customizing Grateful Moments
[01:21:13] to do something else that you want to do, like make a fitness tracking app,
[01:21:17] or if you want to say, okay, I have this brand new idea, how do I get started?
[01:21:21] Okay, I know I can use SwiftUI
[01:21:22] to make the views in my app like it. It's really just getting
[01:21:25] the wheels turning on.
[01:21:26] On building an app from scratch, which I think is is so valuable
[01:21:31] now. We received a lot of great questions during the code-along.
[01:21:34] But first, I want to dive deeper
[01:21:36] into something that we mentioned earlier.
[01:21:39] So Lucas, what is the Swift Student Challenge?
[01:21:42] The Swift Student Challenge is a great opportunity for students
[01:21:45] around the world to be recognized by their for their ideas, their creativity,
[01:21:50] their technical skills.
[01:21:51] So if you're a student,
[01:21:53] build an app on any topic of your choice
[01:21:56] and participate in the Swift Student Challenge 2026.
[01:22:00] So you mentioned some important dates earlier.
[01:22:03] Tell me more about that. When can students submit their app?
[01:22:07] So submissions are open from February 6th through the 28th.
[01:22:11] And make sure to visit the Swift Student Challenge webpage
[01:22:14] to learn more about eligibility.
[01:22:16] And you can also join us on January 15th for another Meet with Apple event
[01:22:21] to get you ready for the Swift Student Challenge. So now is a great time
[01:22:25] to start preparing that.
[01:22:27] That is super cool. And what I really appreciate is that there's a solid amount
[01:22:31] of time until it's time to submit an app for the Swift Student Challenge.
[01:22:35] So today it's okay if you don't have prior app development experience.
[01:22:40] Today, you can start learning now.
[01:22:43] You just learned with Lucas some of the basics for setting up an app
[01:22:46] and taking the idea of Grateful Moments, putting it into code, trying it
[01:22:50] in SwiftUI previews, trying it in the simulator,
[01:22:53] taking an idea and iterating on it.
[01:22:56] And there are other tutorials to take you along the way as well,
[01:22:59] so I. I am really excited.
[01:23:01] There's all this time to get ready for the Swift Student Challenge.
[01:23:03] There's that time in January.
[01:23:06] And I'm really inspired by many
[01:23:08] of the students I've met through the Swift Student Challenge
[01:23:11] and their ideas, and even people who don't have traditional
[01:23:16] coding experience, they're able to take these ideas they're really
[01:23:18] passionate about and then translate that
[01:23:20] into an app that solves important problems in their lives
[01:23:24] and in their communities.
[01:23:25] So take some time and think to you about think to yourself, what question,
[01:23:29] what problem do I want to solve? What am I really excited
[01:23:31] about? And and how can I leverage SwiftUI and
[01:23:36] and building an app to solve that problem and bring awareness to it too?
[01:23:40] So Lucas for people who are brand new to app development,
[01:23:44] where do you recommend they get started?
[01:23:47] So I would say learn by doing so.
[01:23:50] Get your idea into paper, turn it into a wireframe, into a prototype,
[01:23:56] show it around, test it, refine it, and then you can start building the app.
[01:24:01] Also check out obviously the Develop in Swift Tutorials a great place to start,
[01:24:06] and the Apple developer documentation where you can download sample code.
[01:24:09] Watch WWDC videos. Try out new frameworks.
[01:24:14] Also explore the coding intelligence tools
[01:24:16] in Xcode 26 that will help you learn, write code, fix errors, and much more.
[01:24:22] And speaking of which,
[01:24:23] on February 5th joined the meet
[01:24:25] with Apple Code-along session where you can follow along
[01:24:28] and experiment with the latest coding intelligence tools in Xcode 26.
[01:24:32] Yeah, that that is that is so cool.
[01:24:35] I love that, I love all the resources you highlight that there's not.
[01:24:38] The tutorials are really great way to get started
[01:24:41] and you can build Grateful Moments if you're interested
[01:24:43] in other topics like spatial computing or machine learning,
[01:24:48] there's a a well-vetted path to building some experience there.
[01:24:51] But there are also these other tools like the WWDC videos and
[01:24:56] and written documentation on the Apple Developer website that really
[01:25:00] help help you explore other frameworks and technologies and
[01:25:05] and get ideas of how to use them in apps.
[01:25:07] There's a lot of sample apps on the website, so to those
[01:25:11] who are new to Apple platforms or even more experienced
[01:25:14] and looking to expand your exposure,
[01:25:17] the Developer.apple.com website is super helpful for increasing your exposure
[01:25:22] and then getting ideas to use those frameworks in your own apps
[01:25:25] and build something new.
[01:25:28] So Lucas after building an app like Grateful Moments, what's the next step?
[01:25:33] How do you test it to make sure it's behaving as you would hope or expect?
[01:25:38] Yeah. So testing is one of the most important features or, you know,
[01:25:42] things you should do when you're testing developing an app,
[01:25:46] both on the app design phase where you're trying
[01:25:48] to figure out how your idea is going to be become an app.
[01:25:52] So testing that phase,
[01:25:53] but also test after you build the app to make sure that things are behaving
[01:25:57] correctly. You have no bugs
[01:25:59] and you can learn all about this in the app distribution tutorials.
[01:26:04] There you'll learn about TestFlight, which is a great tool to share
[01:26:07] and get feedback that.
[01:26:09] I love how the tutorials take everything from idea to execution to validation
[01:26:15] and sharing your ideas, because that's where apps have significant impact.
[01:26:20] It's so cool that those resources are there.
[01:26:22] Very cool. Okay, awesome.
[01:26:24] So now I want to move to some questions that were asked during the code-along.
[01:26:30] And by the way, this is really exciting.
[01:26:32] We have people joining us from over 100 countries.
[01:26:35] So thank you. Thank you for joining and thank you for your questions.
[01:26:40] So we're going to start off with one from Joe. Why
[01:26:43] in the tutorial why separate out the content stack
[01:26:47] into a variable rather than develop inline with the body.
[01:26:52] Is there an advantage to that?
[01:26:54] Well, the main advantage would be for code readability to keep things separate
[01:26:58] and structured. And it's always good practice to have smaller views
[01:27:02] so that you can manage them more efficiently and more clearly.
[01:27:07] And also there's some, you know, performance considerations if you have a very,
[01:27:12] very large view and you have one, you know, in the body,
[01:27:16] you have ten different parameters that are going to be that your view depends
[01:27:20] on and you just change one of them,
[01:27:24] SwiftUI will regenerate the entire view.
[01:27:27] If you have them separate, only that little chunk of the view will be updated.
[01:27:32] In our case, it's such a small view that performance might
[01:27:34] not be a consideration, but if you have a larger view with many variables,
[01:27:39] that could start affecting performance.
[01:27:41] Yeah, you touched on two really interesting things in the
[01:27:44] in the coding tutorial or in the code-along.
[01:27:47] You said that it was a preference for readability
[01:27:50] to put the to pull the content
[01:27:51] in the content stack out. So you could put it in the scroll view.
[01:27:55] And I think what's really cool is there's so many ways to do the same thing.
[01:27:59] You could have taken everything in the content stack
[01:28:02] and put it in in its own view.
[01:28:05] You could have put it in a new file and so
[01:28:09] or you could have just taken everything in the content view
[01:28:11] and put it straight up into into body.
[01:28:14] And so I think that's really neat.
[01:28:16] There's always, you know,
[01:28:17] like in coding in general there's multiple ways to do the same
[01:28:20] thing. There's trade offs Advantages.
[01:28:22] Readability is always a factor.
[01:28:25] But what I really want to underscore is the importance
[01:28:28] of structuring your views intentionally and SwiftUI.
[01:28:32] A great principle you can take with you in general is each view should have,
[01:28:37] should really just like should really just depend
[01:28:39] on the information that's important to that view.
[01:28:43] And that will make your code easier to reason about.
[01:28:46] You can look at what's changing
[01:28:48] and how it is affecting the the layout of your view and its behavior.
[01:28:53] It's really great for performance, which is which is, you know,
[01:28:56] maybe more of an advanced topic once you have built some experience
[01:29:00] building apps and you can start to reason about
[01:29:02] the way to to build views intentionally.
[01:29:06] But it's it's always good
[01:29:07] to start thinking about how to structure your code effectively
[01:29:10] and efficiently, both so that it's readable, easy to reason about,
[01:29:13] and you can rely on the efficient performance of your app,
[01:29:18] especially as it grows and you keep adding new functionality and new views.
[01:29:22] So that is really cool.
[01:29:24] And we had actually an event in the Developer Center last week geared
[01:29:28] on performance. So if that's something you're interested in,
[01:29:30] there's a recording of that available.
[01:29:33] And I really encourage you to take the time to think about how
[01:29:36] to structure your views in SwiftUI efficiently.
[01:29:39] It's a great it's a great thing to have on your roadmap of a tool you'll take
[01:29:44] with you into the future as you keep building apps.
[01:29:47] So now I want to surface a question from Gina.
[01:29:51] What is UIImage? So the UIImage is a way to show a photo on your app.
[01:29:56] It's a representation of the the photo image data that you
[01:30:01] can show using UIKit.
[01:30:03] Yeah. And something that's really interesting is anytime
[01:30:07] there's something that I see,
[01:30:09] maybe in some sample code and I don't know what it is,
[01:30:13] how how do you like how do you figure out what it is,
[01:30:16] what techniques do you use.
[01:30:17] So you can you know, just place your cursor on that variable or that modifier
[01:30:22] or whatever you want to learn more about. Use command option three
[01:30:25] to show up the to to open up the quick help.
[01:30:28] And then within the quick help,
[01:30:30] you can also click through and open the actual documentation
[01:30:33] for that that object and read more about it.
[01:30:36] There you'll find sample code, the properties, the different parameters.
[01:30:42] Also in in some cases it will link you
[01:30:45] to the human interface guidelines that will show you when to use a UI element,
[01:30:49] where to use it, and how it's more commonly used
[01:30:52] so that your UI is very familiar for the user.
[01:30:55] That's great. I, I love referencing the documentation on the developer website
[01:31:00] and in Xcode, because
[01:31:03] I feel like I'm empowered to answer my own questions.
[01:31:06] And it's a muscle you build over time,
[01:31:08] getting to use the tool efficiently and become familiar with it,
[01:31:12] but I think it really unlocks a lot of learning efficiently.
[01:31:16] So thank you for your question.
[01:31:19] So now I have a question from David.
[01:31:21] Could you please explain a little bit of guard inlet variables,
[01:31:25] which I noticed from the code-along? Yeah. Tell me more about guard let.
[01:31:29] So Bartlett is does the same thing
[01:31:32] as an if statement where you're verifying if that variable has a value
[01:31:37] or is still in the guard.
[01:31:38] Let it will guard yourself from a nil object.
[01:31:41] So if a guard let succeeds it will continue the code.
[01:31:45] Otherwise there's an else block that you can return,
[01:31:48] get out of that function or treat that error.
[01:31:51] So you know again it's one of many ways of doing the same thing.
[01:31:55] Yeah, yeah. Learning learning syntaxes I feel like a another
[01:31:59] really great experience
[01:32:01] of doing things like the code-along where you see some code and you're,
[01:32:05] you're trying to you're reading the code and you're trying to reason about it
[01:32:09] and understand the behavior.
[01:32:11] And a big thing in Swift, like many languages,
[01:32:14] is that there's multiple ways to do the same thing.
[01:32:17] And I love to in your code-along how you explained flatMap
[01:32:21] and had the side by side comparison of, you know, o flatMap is unfamiliar.
[01:32:26] Check out this longer
[01:32:28] way that does the same logic and just learning the syntax of flatMap
[01:32:32] and throwing. I love throwing the documentation.
[01:32:35] The Swift language documentation has a lot of really great examples
[01:32:40] for learning. Learning the syntax of Swift so that
[01:32:44] both.
[01:32:45] Maybe you could try some new syntax in your code to make it more
[01:32:48] like more readable and verbose,
[01:32:50] but also to understand syntax that other people are using.
[01:32:53] So I really it's really a great documentation.
[01:32:55] There's good examples.
[01:32:57] So another great learning resource.
[01:33:00] Okay, so we have time for one more question.
[01:33:04] And I'm really excited about this one. This one's from Ayush.
[01:33:08] What is one design principle that beginners should adopt early
[01:33:13] to make their apps feel truly Apple like.
[01:33:17] It seems like an obvious response,
[01:33:19] but use the system UI elements follow the Human Interface guidelines,
[01:33:24] which will show you what elements to use where.
[01:33:26] So you wouldn't want to put a cancel button on the bottom left,
[01:33:30] you want to put on the top left and use the toolbar.
[01:33:34] Use lists and the segment the pickers that are provided to you
[01:33:38] in the system framework.
[01:33:40] There's tried and tested, and they're very familiar to every
[01:33:45] everyone who's using apps for the Apple platforms.
[01:33:49] I, I love the sentiment of we keep saying resources, resources, resources.
[01:33:54] We're like, go check out Developer.apple.com. You mentioned
[01:33:59] the human interface guidelines.
[01:34:01] Those are guidelines developed by developed in tandem by designers
[01:34:06] and engineers at Apple
[01:34:07] who have put a lot of thought into making apps Consistent, easy to use,
[01:34:13] intuitive, and accessible
[01:34:16] so that you can leverage these really well thought out design techniques
[01:34:21] and incorporate them into your app so that people will start using your app
[01:34:25] and know how to use it.
[01:34:26] So I love that sentiment of using standard system controls
[01:34:30] in SwiftUI things like buttons, tab bars, using.
[01:34:33] Those are both a great way to quickly, with a few lines of code,
[01:34:38] add functionality to your app, like in the Code-along using the toolbar items
[01:34:44] so quickly building out an app that's functional and intuitive,
[01:34:47] but is also accessible and really provides value to people who use your app.
[01:34:52] So lean into those and they'll really empower you on your app journey.
[01:34:58] Both the human interface guidelines for learning about the theory of design
[01:35:02] and the intentionality behind it,
[01:35:04] and then leveraging the system frameworks for all of their greatness.
[01:35:09] Well, Lucas, thank you and thank you so much for taking the time to join us.
[01:35:14] If we didn't get the chance to answer your question, I
[01:35:17] encourage you to check out the developer forums
[01:35:19] at developer.apple.com/forums.
[01:35:23] It is a great place to ask questions and to learn from others.
[01:35:28] Yes, thank you for joining us,
[01:35:30] and be sure to check out all of our learning resources on Developer.apple.com.
[01:35:36] And if you're a student,
[01:35:37] check out the Swift Student Challenge 2026
[01:35:40] and you can submit your projects starting on February 6th.
[01:35:45] Thank you so much for letting us be a part of your journey as a developer.
[01:35:50] I hope you leave today learning something new
[01:35:53] and that you'll join us again soon, whether online
[01:35:56] or at a developer center near you.

## Code

Not available on page
