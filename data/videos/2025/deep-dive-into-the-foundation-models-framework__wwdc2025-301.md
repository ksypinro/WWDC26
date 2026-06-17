---
source_url: "https://developer.apple.com/videos/play/wwdc2025/301/"
video_id: "wwdc2025-301"
title: "Deep dive into the Foundation Models framework"
year: 2025
fetched_at: "2026-06-17T14:42:00+00:00"
---

# Deep dive into the Foundation Models framework

## Title

Deep dive into the Foundation Models framework

## Description

Level up with the Foundation Models framework. Learn how guided generation works under the hood, and use guides, regexes, and generation schemas to get custom structured responses. We'll show you how to use tool calling to let the model autonomously access external information and perform actions, for a personalized experience. To get the most out of this video, we recommend first watching “Meet the Foundation Models framework”.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/301/4/955589c1-ae33-47db-9e86-2b87311dedb5/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 49 | [Open](https://developer.apple.com/videos/play/wwdc2025/301/?time=0) |
| 0:49 | Sessions | 49 | 477 | [Open](https://developer.apple.com/videos/play/wwdc2025/301/?time=49) |
| 7:57 | Generable | 477 | 869 | [Open](https://developer.apple.com/videos/play/wwdc2025/301/?time=477) |
| 14:29 | Dynamic schemas | 869 | 1090 | [Open](https://developer.apple.com/videos/play/wwdc2025/301/?time=869) |
| 18:10 | Tool calling | 1090 | 1531 | [Open](https://developer.apple.com/videos/play/wwdc2025/301/?time=1090) |

## Resources

- [Generate dynamic game content with guided generation and tools](https://developer.apple.com/documentation/FoundationModels/generate-dynamic-game-content-with-guided-generation-and-tools)
- [Human Interface Guidelines: Generative AI](https://developer.apple.com/design/human-interface-guidelines/generative-ai)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/301/4/955589c1-ae33-47db-9e86-2b87311dedb5/downloads/wwdc2025-301_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/301/4/955589c1-ae33-47db-9e86-2b87311dedb5/downloads/wwdc2025-301_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [Code-along: Bring on-device AI to your app using the Foundation Models framework](https://developer.apple.com/videos/play/wwdc2025/259)
- **WWDC25**: [Discover machine learning & AI frameworks on Apple platforms](https://developer.apple.com/videos/play/wwdc2025/360)
- **WWDC25**: [Meet the Foundation Models framework](https://developer.apple.com/videos/play/wwdc2025/286)

## Summary

### 0:00 - Introduction

Learn about the Foundation Models framework for Apple devices, which provides an on-device large language model accessible via Swift API. It covers how to use Generable to get structured output, dynamic schemas, and tool calling for custom functions.

### 0:49 - Sessions

In this example, Foundation Models enhance a pixel art coffee shop game by generating dynamic game dialog and content. Through the creation of a 'LanguageModelSession', custom instructions are provided to the model, enabling it to respond to player questions. The model processes user input and session instructions into tokens, small substrings, which it then uses to generate new sequences of tokens as output. The 'LanguageModelSession' is stateful, recording all prompts and responses in a transcript. You can use this transcript to debug and display the conversation history in the game's user interface. However, there is a limit to the session's size, known as the context limit. The generation of responses is not deterministic by default. The model uses sampling, creating a distribution of likelihoods for each token, which introduces randomness. This randomness can be controlled by using the GenerationOptions API, allowing you to adjust the sampling method, temperature, or even set it to greedy for deterministic output. Beyond simple dialog, Foundation Models can be employed to generate more complex outputs, such as names and coffee orders for Non-Playable Characters (NPCs). This adds depth and variety to the game world, making it feel more alive and interactive. You must also consider potential issues like unsupported languages and handle them gracefully to provide a smooth user experience.

### 7:57 - Generable

Foundation Models' Generable API is a powerful tool that simplifies obtaining structured data from Large Language Models. By applying the @Generable macro to Swift structs or enums, a schema is generated at compile-time, guiding the model's output. Generable automatically generates an initializer and handles parsing the model's generated text into type-safe Swift objects using constrained decoding. This technique ensures that the model's output adheres to the specified schema, preventing hallucinations and structural mistakes. You can further customize the generation process using 'Guides', which provide constraints, ranges, or natural language descriptions for specific properties. This allows for more control over the generated data, such as specifying name formats, array counts, or numerical ranges. Generable enables efficient and reliable data generation, freeing developers to focus on more complex aspects of their applications.

### 14:29 - Dynamic schemas

In the game's level creator, dynamic schemas enable players to define custom entities at runtime. These schemas, akin to compile-time structs, have properties with names and types, allowing for arrays and references to other dynamic schemas. From player input, a riddle schema is created with a question (string) and an array of answers (custom type with string and Boolean properties). These dynamic schemas are validated and then used to generate content by Foundation Models, ensuring the output matches the defined structure. This dynamic approach allows the game to display player-created riddles and other entities in a dynamic UI, providing a high degree of flexibility and creativity for players while maintaining structured data handling.

### 18:10 - Tool calling

With Foundation Models, game developers can create personalized DLC using tool calling. This allows the model to autonomously fetch information from the player's device, such as contacts and calendar, while preserving privacy because the data never leaves the device. Defining a tool involves specifying a name, description, and input arguments. The model uses this information to decide when and how to call the tool. The tool's implementation then interacts with external APIs, like the Contacts API, to retrieve data.

## Transcript

[00:06] Hi, I’m Louis.
[00:09] Today we’ll look at getting the most out of the Foundation Models framework.
[00:13] As you may know, the Foundation Models framework
[00:15] gives you direct access to an on-device
[00:18] Large Language Model, with a convenient Swift API.
[00:21] It’s available on macOS, iPadOS, iOS, and visionOS.
[00:27] And because it runs on-device,
[00:29] using it in your project is just a simple import away.
[00:32] In this video, we will look at how sessions work with Foundation Models.
[00:37] How to use Generable to get structured output.
[00:40] How to get structured output with dynamic schemas defined at runtime,
[00:44] and using tool calling to let the model call into your custom functions.
[00:49] Let’s start simple, by generating text with a session.
[00:53] Now, I’ve been working on this pixel art game about a coffee shop,
[00:57] and I think it could be really fun to use Foundation Models to generate
[01:01] game dialog and other content to make it feel more alive!
[01:06] We can prompt the model to respond to a player’s question,
[01:09] so our barista gives a unique dialog.
[01:13] To do this, we’ll create a LanguageModelSession
[01:15] with custom instructions.
[01:18] This let’s us tell the model what its purpose is for this session
[01:22] and for the prompt we’ll take the user’s input.
[01:25] And that’s really all it takes for a pretty fun new game element.
[01:29] Let’s ask the Barista “How long have you worked here?”,
[01:31] and let it respond to our question.
[01:35] That was generated entirely on-device.
[01:38] Pretty amazing.
[01:40] But how does this actually work?
[01:42] Let’s get a better sense of how Foundation Models generates text,
[01:45] and what to look out for.
[01:47] When you call respond(to:) on a session,
[01:50] it first takes your session’s instructions, and the prompt,
[01:54] in this case the user’s input, and it turns that text into tokens.
[01:59] Tokens are small substrings,
[02:01] sometimes a word but typically just a few characters.
[02:04] A large language model takes a sequence of tokens as input,
[02:09] and it then generates a new sequence of tokens as output.
[02:12] You don’t have to worry about the exact tokens
[02:14] that Foundation Models operates with,
[02:17] the API nicely abstracts that away for you.
[02:20] But it is important to understand that tokens are not free.
[02:24] Each token in your instructions and prompt adds extra latency.
[02:29] Before the model can start producing response tokens,
[02:31] it first needs to process all the input tokens.
[02:35] And generating tokens also has a computational cost,
[02:38] which is why longer outputs take longer to generate.
[02:44] A LanguageModelSession is stateful.
[02:47] Each respond(to:) call is recorded in the transcript.
[02:52] The transcript includes all prompts and responses for a given session.
[02:58] This can be useful for debugging, or even showing it in your UI.
[03:07] But a session has a limit for how large it can grow.
[03:11] If you’re making a lot of requests, or if you’re giving a large prompt
[03:15] or getting large outputs, you can hit the context limit.
[03:21] If your session exceeds the available context size, it will throw an error,
[03:26] which you should be prepared to catch.
[03:28] Back in our game, when we’re talking with a character and hit an error,
[03:32] the conversation just ends,
[03:34] which is unfortunate, I was just getting to know this character!
[03:38] Luckily there are ways to recover from this error.
[03:42] You can catch the exceededContextWindowSize error.
[03:46] And when you do, you can start a brand new session, without any history.
[03:51] But in my game that would mean
[03:52] the character suddenly forgets the whole conversation.
[03:57] You can also choose some of the transcript from your current session
[04:00] to carry over into the new session.
[04:05] You can take the entries from a session’s transcript,
[04:08] and condense it into a new array of entries.
[04:12] So for our game dialog,
[04:13] we could take the first entry of the session’s transcript,
[04:16] which is the instructions.
[04:18] As well as the last entry, which is the last successful response.
[04:22] And when we pass that into a new session,
[04:25] our character is good to chat with for another while.
[04:29] But keep in mind, the session’s transcript includes
[04:31] the initial instructions as the first entry.
[04:34] When carrying over a transcript for our game character,
[04:37] we definitely want to include those instructions.
[04:41] Including just a few relevant pieces from the transcript
[04:44] can be a simple, and effective, solution.
[04:46] But sometimes it’s not that simple.
[04:50] Let’s imagine a transcript with more entries.
[04:53] You definitely always want to start by carrying over the instructions.
[04:57] But a lot of entries in the transcript might be relevant,
[05:00] so for this use case you could consider summarizing the transcript.
[05:05] You could do this with some external library,
[05:07] or perhaps even summarize parts of the transcript
[05:09] with Foundation Models itself.
[05:13] So that’s what you can do with the transcript of a session.
[05:17] Now let’s take a brief look at how the responses are actually generated.
[05:22] In our game, when you walk up to the barista,
[05:24] the player can ask any question.
[05:27] But if you start two new games, and ask the exact same question in each,
[05:31] you will probably get different output.
[05:34] So how does that work?
[05:35] Well that’s where sampling comes in.
[05:38] When the model is generating its output, it does so one token at a time.
[05:43] And it does this by creating a distribution,
[05:46] for the likelihood of any given token
[05:49] By default, Foundation Models will pick tokens within some probability range.
[05:54] Sometimes it might start by saying “Ah”,
[05:56] and other times it might pick “Well” for the first token.
[06:00] This happens for every token that’s generated.
[06:03] Picking a token is what we call sampling.
[06:06] And the default behavior is random sampling.
[06:10] Getting varied output is great for use cases like a game.
[06:14] But sometimes you might want deterministic output,
[06:16] like when you’re writing a demo that should be repeatable.
[06:20] The GenerationOptions API let’s you control the sampling method.
[06:24] You can set it to greedy to get deterministic output.
[06:28] And when that’s set, you will get the same output for the same prompt,
[06:31] assuming your session is also in the same state.
[06:34] Although note, this only holds true
[06:36] for a given version of the on-device model.
[06:39] When the model is updated as part of an OS update,
[06:42] your prompt can definitely give different output,
[06:45] even when using greedy sampling.
[06:47] You can also play with the temperature for the random sampling.
[06:50] For example, setting the temperature to 0.5
[06:53] to get output that only varies a little.
[06:56] Or setting it to a higher value
[06:57] to get wildly different output for the same prompt.
[07:01] Also, keep in mind, when taking user input in your prompt,
[07:04] the language might not be supported.
[07:07] There is the dedicated unsupportedLanguageOrLocale error
[07:10] that you can catch for this case.
[07:13] This can be a good way to show a custom message in your UI.
[07:17] And there’s also an API to check whether the model supports a certain language.
[07:21] For example to checkout if the user’s current language is supported,
[07:25] and to show a disclaimer when it’s not.
[07:28] So that’s an overview of sessions.
[07:31] You can prompt it, which will store the history in the transcript.
[07:34] And you can optionally set the sampling parameter,
[07:36] to control the randomness of the session’s output.
[07:39] But let’s get fancier!
[07:41] When the player walks around, we can generate NPCs, Non Playable Characters,
[07:46] again using Foundation Models.
[07:49] However, this time, we want more complicated output.
[07:52] Instead of just plain text, we’d like a name and a coffee order from the NPC.
[07:57] Generable can help us here.
[07:59] It can be a challenge to get structured output from a Large Language Model.
[08:03] You could prompt it with the specific fields you expect,
[08:06] and have some parsing code to extract that.
[08:08] But this is hard to maintain, and very fragile,
[08:11] it might not always give the valid keys, which would make the whole method fail.
[08:15] Luckily, Foundation Models has a much better API, called Generable.
[08:20] On your struct, you can apply the @Generable macro.
[08:24] So, what is Generable and is that even a word?
[08:27] Well, yes, it is.
[08:30] Generable is an easy way to let the model generate structured data,
[08:33] using Swift types
[08:35] The macro generates a schema at compile time,
[08:38] which the model can use to produce the expected structure.
[08:42] The macro also generates an initializer,
[08:44] which is automatically called for you when making a request to a session.
[08:48] So then we can generate instances of our struct.
[08:52] Like before, we’ll call the respond method on our session.
[08:55] But this time pass the generating argument telling the model which type to generate.
[09:01] Foundation Models will even automatically include details
[09:03] about your Generable type in the prompt,
[09:06] in a specific format that the model has been trained on.
[09:09] You don’t have to tell it about what fields your Generable type has
[09:14] In our game, we’ll now get some great generated NPC encounters!
[09:21] Generable is actually more powerful than it might seem.
[09:25] At a low level, this uses constrained decoding,
[09:28] which is a technique to let the model generate text
[09:30] that follows a specific schema.
[09:33] Remember, that schema that the macro generates.
[09:36] As we saw before, an LLM generates tokens,
[09:39] which are later transformed into text.
[09:41] And with Generable,
[09:42] that text is even automatically parsed for you in a type-safe way.
[09:47] The tokens are generated in a loop, often referred to as the decoding loop.
[09:52] Without constrained decoding,
[09:53] the model might hallucinate some invalid field name.
[09:57] Like `firstName`instead of a name.
[09:59] Which would then fail to be parsed into the NPC type.
[10:03] But with constrained decoding,
[10:05] the model is prevented from making structural mistakes like this.
[10:09] For every token that’s generated, there’s a distribution of all the tokens
[10:13] in the model’s vocabulary.
[10:15] And constrained decoding works by masking out the tokens that are not valid.
[10:20] So instead of just picking any token,
[10:22] the model is only allowed to pick valid tokens according to the schema.
[10:27] And that’s all without needing to worry about
[10:28] manually parsing the model’s output.
[10:30] Which means you can spend your time on what truly matters,
[10:33] like talking to virtual guests in your coffee shop!
[10:36] Generable is truly the best way to get output from the on-device LLM.
[10:40] And it can do so much more.
[10:42] Not only can you use it on structs, but also on enums!
[10:45] So let’s use that to make our encounters more dynamic!
[10:49] Here, I’ve added an Encounter enum, with two cases.
[10:53] The enum can even contain associated values in its cases,
[10:57] so let’s use that to either generate a coffee order,
[11:00] or, to have someone that wants to speak to the manager.
[11:05] Let’s checkout what we encounter in our game now!
[11:09] Wow, someone really needs a coffee.
[11:13] Clearly, not every guest is as easy to deal with,
[11:16] so let’s level this up by adding levels to our NPCs.
[11:21] Generable supports most common Swift types out of the box, including Int.
[11:27] So let’s add a level property.
[11:29] But we don’t want to generate any integer.
[11:31] If we want the level to be in a specific range,
[11:34] we can specify this using a Guide.
[11:37] We can use the Guide macro on our property, and pass a range.
[11:42] Again, the model will use constrained decoding,
[11:44] to guarantee a value in this range.
[11:48] While we’re at it, let’s also add an array of attributes to our NPC.
[11:53] We can again use a guide,
[11:55] this time to specify we want exactly three attributes for this array in our NPC.
[12:00] Keep in mind, the properties of your Generable type
[12:03] are generated in the order they are declared in the source code.
[12:07] Here, name will be generated first, followed by the level,
[12:11] then the attributes, and encounter last.
[12:15] This order can be important,
[12:17] if you’re expecting the value of a property
[12:19] to be influenced by another property.
[12:21] And you can even stream property-by-property,
[12:24] if you don’t want to wait until the full output is generated.
[12:27] The game is pretty fun now!
[12:29] Almost ready to share with my friends.
[12:31] But I notice the names of the NPCs aren’t exactly what I had in mind.
[12:35] I would prefer to have a first and last name.
[12:39] We can use a guide for this,
[12:40] but this time just provide a natural language description.
[12:44] We can say our name should be a “full name”.
[12:47] And this is effectively another way of prompting.
[12:50] Instead of having to describe different properties in your prompt,
[12:53] you can do it directly in your Generable type.
[12:56] And it gives the model a stronger relation for what these descriptions are tied to.
[13:02] If we walk around in our game now, we’ll checkout these new names in action.
[13:07] Here’s an overview of all the guides you can apply to different types.
[13:12] With common numerical types, like int,
[13:14] you can specify the minimum, maximum or a range.
[13:18] And with array, you can control the count,
[13:21] or specify guides on the array’s element type.
[13:25] For String, you can let the model pick from an array with anyOf,
[13:29] or even constrain to a regex pattern.
[13:32] A regex pattern guide is especially powerful.
[13:35] You may be familiar with using a regex for matching against text.
[13:39] But with Foundation Models, you can use a regex pattern
[13:42] to define the structure of a string to generate.
[13:45] For example, you can constrain the name to a set of prefixes.
[13:50] And you can even use the regex builder syntax!
[13:54] If this renews your excitement in regex, make sure to watch the timeless classic
[13:59] “Meet Swift Regex” from a few years ago.
[14:02] To recap, Generable is a macro that you can apply to structs and enums,
[14:08] and it gives you a reliable way to get structured output from the model.
[14:12] You don’t need to worry about any of the parsing,
[14:14] and to get even more specific output, you can apply guides to your properties.
[14:19] So Generable is great when you know the structure at compile time.
[14:23] The macro generates the schema for you,
[14:25] and you get an instance of your type as output.
[14:28] But sometimes you only know about a structure at runtime.
[14:32] That’s where dynamic schemas can help.
[14:34] I’m adding a level creator to my game,
[14:37] where players can dynamically define entities to encounter
[14:40] while walking around in the game.
[14:43] For example, a player could create a riddle structure.
[14:46] Where a riddle has a question, and multiple choice answers.
[14:51] If we knew this structure at compile time,
[14:53] we could simply define a Generable struct for it.
[14:56] But our level creator allows for creating any structure the player can think of.
[15:03] We can use DynamicGenerationSchema to create a schema at runtime.
[15:09] Just like a compile-time defined struct, a dynamic schema has a list of properties.
[15:15] We can add a level creator, that can take a player’s input.
[15:20] Each property has a name and its own schema, which defines its type.
[15:25] You can use the schema for any Generable type, including built-in types,
[15:29] such as String.
[15:31] A dynamic schema can contain an array,
[15:34] where you then specify a schema for the element of the array.
[15:38] And importantly, a dynamic schema can have references to other dynamic schemas.
[15:43] So here, our array can reference a custom schema that is also defined at runtime.
[15:50] From the user’s input, we can create a riddle schema, with two properties.
[15:55] The first is the question, which is a string property.
[15:58] And secondly, an array property, of a custom type called Answer.
[16:04] And we'll then create the answer.
[16:06] This has a string and boolean property.
[16:09] Note that the riddle’s answers property refers to the answer schema by its name.
[16:15] Then we can create the DynamicGenerationSchema instances.
[16:19] Each dynamic schema is independent.
[16:22] Meaning the riddle dynamic schema
[16:23] doesn't actually contain the answer’s dynamic schema.
[16:27] Before we can do inference,
[16:29] we first have to convert our dynamic schemas into a validated schema.
[16:34] This can throw errors
[16:35] if there are inconsistencies in the dynamic schemas,
[16:37] such as type references that don’t exist.
[16:43] And once we have a validated schema, we can prompt a session as usual.
[16:48] But this time, the output type is a GeneratedContent instance.
[16:52] Which holds the dynamic values.
[16:55] You can query this with the property names from your dynamic schemas.
[16:59] Again, Foundation Models will use guided generation
[17:02] to make sure the output matches your schema.
[17:05] It will never make up an unexpected field!
[17:07] So even though it’s dynamic,
[17:08] you still don’t have to worry about manually parsing the output.
[17:12] So now when the player encounters an NPC,
[17:15] the model can generate this dynamic content.
[17:18] Which we’ll show in a dynamic UI.
[17:20] Let’s checkout what we run into.
[17:23] I’m dark or light, bitter or sweet, I wake you up and bring the heat,
[17:28] what am I?
[17:29] Coffee or hot chocolate.
[17:32] I think the answer is coffee.
[17:36] That's correct!
[17:37] I think my players will have a lot of fun creating all sorts of fun levels.
[17:42] To recap, with the Generable macro,
[17:44] we can easily generate structured output
[17:47] from a Swift type that’s defined at compile time.
[17:50] And under the hood, Foundation Models takes care of the schema,
[17:54] and converting the GeneratedContent into an instance of your own type.
[17:59] Dynamic schemas work very similar, but give you much more control.
[18:03] You control the schema entirely at runtime,
[18:06] and get direct access to the GeneratedContent.
[18:09] Next, let’s take a look at tool calling,
[18:12] which can let the model call your own functions.
[18:15] I’m thinking of creating a DLC,
[18:18] downloadable content, to make my game more personal.
[18:23] Using tool calling, I can let the model autonomously fetch information.
[18:28] I’m thinking that integrating the player’s contacts and calendar could be really fun.
[18:33] I wouldn’t normally do that with a server-based model,
[18:36] my players wouldn’t appreciate it if the game uploaded such personal data.
[18:41] But since it’s all on-device with Foundation Models,
[18:44] we can do this while preserving privacy.
[18:47] Defining a tool is very easy, with the Tool protocol.
[18:51] You start by giving it a name, and a description.
[18:54] This is what will be put in the prompt, automatically by the API,
[18:58] to let the model decide when and how often to call your tool.
[19:03] It’s best to make your tool name short, but still readable as English text.
[19:08] Avoid abbreviations,
[19:09] and don’t make your description too long, or explain any of the implementations.
[19:15] Because remember, these strings are put verbatim in your prompt.
[19:18] So longer strings means more tokens, which can increase the latency.
[19:23] Instead, consider using a verb in the name,
[19:25] such as findContact.
[19:28] And your description should be about one sentence.
[19:31] As always, it’s important to try different variations to checkout
[19:34] what works best for your specific tool.
[19:38] Next, we can define the input for our tool.
[19:41] I want the tool to get contacts from a certain age generation, like millennials.
[19:46] The model will be able to pick a funny case based on the game state,
[19:51] and I can add the Arguments struct, and make it Generable.
[19:55] When the model decides to call this tool, it will generate the input arguments.
[19:59] By using Generable, this guarantees your tool always gets valid input arguments.
[20:04] So it won’t make up a different generation,
[20:07] like gen alpha, which we don’t support in our game.
[20:11] Then I can implement the call function.
[20:14] The model will call this function when it decides to invoke the tool.
[20:18] In this example, we’ll then call out to the Contacts API.
[20:21] And return a contact’s name for that query.
[20:26] To use our tool, we’ll pass it in the session initializer.
[20:30] The model will then call our tool when it wants that extra piece of information.
[20:35] This is more powerful than just getting the contact ourselves,
[20:38] because the model will only call the tool when it needs for a certain NPC,
[20:43] and it can pick fun input arguments based on the game state.
[20:46] Like the age generation for the NPC.
[20:50] Keep in mind, this is using the regular contacts API,
[20:53] which you might be familiar with.
[20:55] When our tool is first is invoked,
[20:57] it will ask the player for the usual permission.
[21:00] Even if the player doesn’t want to give access to their contacts,
[21:03] Foundation Models can still generate content like before,
[21:07] but if they do give access, we make it more personal.
[21:12] Let’s walk around a bit in our game until we encounter another NPC.
[21:15] And this time, I’ll get a name from my contacts!
[21:19] Oh hi there Naomy!
[21:21] Let’s checkout what she has to say,
[21:26] I didn’t know you liked coffee.
[21:28] Note that LanguageModelSession takes an instance of a tool.
[21:32] This means you control the lifecycle of the tool.
[21:35] The instance of this tool stays the same for the whole session.
[21:39] Now, in this example,
[21:40] because we’re just getting a random character with our FindContactsTool,
[21:43] it’s possible we’ll get the same contact sometimes.
[21:47] In our game, there are multiple Naomy’s now.
[21:51] And that’s not right, there can only be the one.
[21:55] To fix this, we can keep track of the contacts the game has already used.
[21:59] We can add state to our FindContactTool.
[22:03] To do this, we will first convert our FindContactTool to be a class.
[22:08] So it can mutate its state from the call method.
[22:11] Then we can keep track of the picked contacts,
[22:14] and in our call method we don’t pick the same one again.
[22:18] The NPC names are now based on my contacts!
[22:21] But talking to them doesn’t feel right yet.
[22:22] Let’s round this off with another tool, this time for accessing my calendar.
[22:28] For this tool, we’ll pass in the contact name
[22:30] from a dialog that’s going on in our game.
[22:33] And when the model calls this tool, we’ll let it generate
[22:35] a day, month and a year for which to fetch events with this contact.
[22:40] And we’ll pass this tool in the session for the NPC dialog.
[22:45] So now, if we ask my friend Naomy’s NPC "What’s going on?",
[22:49] she can reply with real events we have planned together.
[22:55] Wow, it's like talking to the real Naomy now.
[22:59] Let’s take a closer look at how tool calling works.
[23:03] We start by passing the tool at the start of the session,
[23:06] along with instructions.
[23:08] And for this example, we include information like today’s date.
[23:12] Then, when the user prompts the session, the model can analyze the text.
[23:17] In this example, the model understands that the prompt is asking for events,
[23:21] so calling the calendar tool makes sense.
[23:25] To call the tool, the model first generates the input arguments.
[23:29] In this case the model needs to generate the date to get events for.
[23:33] The model can relate information from the instructions and prompt,
[23:37] and understand how to fill in the tool arguments based on that.
[23:42] So in this example it can infer what tomorrow means
[23:45] based on today’s date in the instructions.
[23:48] Once the input for your tool is generated, your call method is invoked.
[23:53] This is your time to shine, your tool can do anything it wants.
[23:57] But note, the session waits for your tool to return,
[24:00] before it can generate any further output.
[24:04] The output of your tool is then put in the transcript,
[24:06] just like output from the model.
[24:09] And based on your tool’s output,
[24:11] the model can generate a response to the prompt.
[24:14] Note that a tool can be called multiple times for a single request.
[24:18] And when that happens, your tool gets called in parallel.
[24:21] So keep that in mind when accessing data from your tool’s call method.
[24:26] Alright, that was pretty fun!
[24:28] Our game now randomly generates content,
[24:31] based on my personal contacts and calendar.
[24:34] All without my data ever leaving my device.
[24:37] To recap, tool calling can let the model call your code
[24:40] to access external data during a request.
[24:43] This can be private information, like Contacts,
[24:46] or even external data from sources on the web.
[24:50] Keep in mind that a tool can be invoked multiple times, within a given request.
[24:54] The model determines this based on its context.
[24:57] Tools can also be called in parallel, and they can store state.
[25:02] That was quite a lot.
[25:04] Perhaps get a coffee before doing anything else.
[25:07] To learn more,
[25:08] you can check out the dedicated video
[25:10] about prompt engineering, including design and safety tips.
[25:14] And, if you want to meet the real Naomy, check out the code-along video.
[25:18] I hope you will have as much fun with Foundation Models as I’ve had.
[25:22] Thanks for watching.

## Code

### 1:05 - Prompting a session

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=65)

```swift
import FoundationModels

func respond(userInput: String) async throws -> String {
  let session = LanguageModelSession(instructions: """
    You are a friendly barista in a world full of pixels.
    Respond to the player’s question.
    """
  )
  let response = try await session.respond(to: userInput)
  return response.content
}
```

### 3:37 - Handle context size errors

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=217)

```swift
var session = LanguageModelSession()

do {
  let answer = try await session.respond(to: prompt)
  print(answer.content)
} catch LanguageModelSession.GenerationError.exceededContextWindowSize {
  // New session, without any history from the previous session.
  session = LanguageModelSession()
}
```

### 3:55 - Handling context size errors with a new session

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=235)

```swift
var session = LanguageModelSession()

do {
  let answer = try await session.respond(to: prompt)
  print(answer.content)
} catch LanguageModelSession.GenerationError.exceededContextWindowSize {
  // New session, with some history from the previous session.
  session = newSession(previousSession: session)
}

private func newSession(previousSession: LanguageModelSession) -> LanguageModelSession {
  let allEntries = previousSession.transcript.entries
  var condensedEntries = [Transcript.Entry]()
  if let firstEntry = allEntries.first {
    condensedEntries.append(firstEntry)
    if allEntries.count > 1, let lastEntry = allEntries.last {
      condensedEntries.append(lastEntry)
    }
  }
  let condensedTranscript = Transcript(entries: condensedEntries)
  // Note: transcript includes instructions.
  return LanguageModelSession(transcript: condensedTranscript)
}
```

### 6:14 - Sampling

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=374)

```swift
// Deterministic output
let response = try await session.respond(
  to: prompt,
  options: GenerationOptions(sampling: .greedy)
)
                
// Low-variance output
let response = try await session.respond(
  to: prompt,
  options: GenerationOptions(temperature: 0.5)
)
                
// High-variance output
let response = try await session.respond(
  to: prompt,
  options: GenerationOptions(temperature: 2.0)
)
```

### 7:06 - Handling languages

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=426)

```swift
var session = LanguageModelSession()

do {
  let answer = try await session.respond(to: userInput)
  print(answer.content)
} catch LanguageModelSession.GenerationError.unsupportedLanguageOrLocale {
  // Unsupported language in prompt.
}

let supportedLanguages = SystemLanguageModel.default.supportedLanguages
guard supportedLanguages.contains(Locale.current.language) else {
  // Show message
  return
}
```

### 8:14 - Generable

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=494)

```swift
@Generable
struct NPC {
  let name: String
  let coffeeOrder: String
}

func makeNPC() async throws -> NPC {
  let session = LanguageModelSession(instructions: ...)
  let response = try await session.respond(generating: NPC.self) {
    "Generate a character that orders a coffee."
  }
  return response.content
}
```

### 9:22 - NPC

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=562)

```swift
@Generable
struct NPC {
  let name: String
  let coffeeOrder: String
}
```

### 10:49 - Generable with enum

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=649)

```swift
@Generable
struct NPC {
  let name: String
  let encounter: Encounter

  @Generable
  enum Encounter {
    case orderCoffee(String)
    case wantToTalkToManager(complaint: String)
  }
}
```

### 11:20 - Generable with guides

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=680)

```swift
@Generable
struct NPC {
  @Guide(description: "A full name")
  let name: String
  @Guide(.range(1...10))
  let level: Int
  @Guide(.count(3))
  let attributes: [Attribute]
  let encounter: Encounter

  @Generable
  enum Attribute {
    case sassy
    case tired
    case hungry
  }
  @Generable
  enum Encounter {
    case orderCoffee(String)
    case wantToTalkToManager(complaint: String)
  }
}
```

### 13:40 - Regex guide

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=820)

```swift
@Generable
struct NPC {
  @Guide(Regex {
    Capture {
      ChoiceOf {
        "Mr"
        "Mrs"
      }
    }
    ". "
    OneOrMore(.word)
  })
  let name: String
}

session.respond(to: "Generate a fun NPC", generating: NPC.self)
// > {name: "Mrs. Brewster"}
```

### 14:50 - Generable riddle

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=890)

```swift
@Generable
struct Riddle {
  let question: String
  let answers: [Answer]

  @Generable
  struct Answer {
    let text: String
    let isCorrect: Bool
  }
}
```

### 15:10 - Dynamic schema

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=910)

```swift
struct LevelObjectCreator {
  var properties: [DynamicGenerationSchema.Property] = []

  mutating func addStringProperty(name: String) {
    let property = DynamicGenerationSchema.Property(
      name: name,
      schema: DynamicGenerationSchema(type: String.self)
    )
    properties.append(property)
  }

  mutating func addArrayProperty(name: String, customType: String) {
    let property = DynamicGenerationSchema.Property(
      name: name,
      schema: DynamicGenerationSchema(
        arrayOf: DynamicGenerationSchema(referenceTo: customType)
      )
    )
    properties.append(property)
  }
  
  var root: DynamicGenerationSchema {
    DynamicGenerationSchema(
      name: name,
      properties: properties
    )
  }
}

var riddleBuilder = LevelObjectCreator(name: "Riddle")
riddleBuilder.addStringProperty(name: "question")
riddleBuilder.addArrayProperty(name: "answers", customType: "Answer")

var answerBuilder = LevelObjectCreator(name: "Answer")
answerBuilder.addStringProperty(name: "text")
answerBuilder.addBoolProperty(name: "isCorrect")

let riddleDynamicSchema = riddleBuilder.root
let answerDynamicSchema = answerBuilder.root

let schema = try GenerationSchema(
  root: riddleDynamicSchema,
  dependencies: [answerDynamicSchema]
)

let session = LanguageModelSession()
let response = try await session.respond(
  to: "Generate a fun riddle about coffee",
  schema: schema
)
let generatedContent = response.content
let question = try generatedContent.value(String.self, forProperty: "question")
let answers = try generatedContent.value([GeneratedContent].self, forProperty: "answers")
```

### 18:47 - FindContactTool

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=1127)

```swift
import FoundationModels
import Contacts

struct FindContactTool: Tool {
  let name = "findContact"
  let description = "Finds a contact from a specified age generation."
    
  @Generable
  struct Arguments {
    let generation: Generation
        
    @Generable
    enum Generation {
      case babyBoomers
      case genX
      case millennial
      case genZ            
    }
  }
  
  func call(arguments: Arguments) async throws -> ToolOutput {
    let store = CNContactStore()
        
    let keysToFetch = [CNContactGivenNameKey, CNContactBirthdayKey] as [CNKeyDescriptor]
    let request = CNContactFetchRequest(keysToFetch: keysToFetch)

    var contacts: [CNContact] = []
    try store.enumerateContacts(with: request) { contact, stop in
      if let year = contact.birthday?.year {
        if arguments.generation.yearRange.contains(year) {
          contacts.append(contact)
        }
      }
    }
    guard let pickedContact = contacts.randomElement() else {
      return ToolOutput("Could not find a contact.")
    }
    return ToolOutput(pickedContact.givenName)
  }
}
```

### 20:26 - Call FindContactTool

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=1226)

```swift
import FoundationModels

let session = LanguageModelSession(
  tools: [FindContactTool()],
  instructions: "Generate fun NPCs"
)
```

### 21:55 - FindContactTool with state

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=1315)

```swift
import FoundationModels
import Contacts

class FindContactTool: Tool {
  let name = "findContact"
  let description = "Finds a contact from a specified age generation."
   
  var pickedContacts = Set<String>()
    
  ...

  func call(arguments: Arguments) async throws -> ToolOutput {
    contacts.removeAll(where: { pickedContacts.contains($0.givenName) })
    guard let pickedContact = contacts.randomElement() else {
      return ToolOutput("Could not find a contact.")
    }
    return ToolOutput(pickedContact.givenName)
  }
}
```

### 22:27 - GetContactEventTool

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/301/?time=1347)

```swift
import FoundationModels
import EventKit

struct GetContactEventTool: Tool {
  let name = "getContactEvent"
  let description = "Get an event with a contact."

  let contactName: String
    
  @Generable
  struct Arguments {
    let day: Int
    let month: Int
    let year: Int
  }
    
  func call(arguments: Arguments) async throws -> ToolOutput { ... }
}
```
