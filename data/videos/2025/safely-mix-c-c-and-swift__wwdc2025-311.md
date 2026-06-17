---
source_url: "https://developer.apple.com/videos/play/wwdc2025/311/"
video_id: "wwdc2025-311"
title: "Safely mix C, C++, and Swift"
year: 2025
fetched_at: "2026-06-17T14:41:34+00:00"
---

# Safely mix C, C++, and Swift

## Title

Safely mix C, C++, and Swift

## Description

Learn how to mix C, C++, and Swift while improving the safety of your apps. We'll show you how to find where unsafe C and C++ APIs are called in your Swift code, how to call them more safely, and how to make your app's existing C and C++ code safer by default.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2025/311/4/10e5709a-8f4f-488a-92f6-f551b4ce97c5/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 159 | [Open](https://developer.apple.com/videos/play/wwdc2025/311/?time=0) |
| 2:39 | Finding unsafe call in Swift | 159 | 295 | [Open](https://developer.apple.com/videos/play/wwdc2025/311/?time=159) |
| 4:55 | Calling C/C++ safely | 295 | 445 | [Open](https://developer.apple.com/videos/play/wwdc2025/311/?time=295) |
| 7:25 | Functions taking pointers | 445 | 1033 | [Open](https://developer.apple.com/videos/play/wwdc2025/311/?time=445) |
| 17:13 | Functions returning pointers | 1033 | 1216 | [Open](https://developer.apple.com/videos/play/wwdc2025/311/?time=1033) |
| 20:16 | Importing custom types | 1216 | 1617 | [Open](https://developer.apple.com/videos/play/wwdc2025/311/?time=1216) |
| 26:57 | Improving safety of C/C++ | 1617 | 1848 | [Open](https://developer.apple.com/videos/play/wwdc2025/311/?time=1617) |
| 30:48 | Wrap-up | 1848 | 1931 | [Open](https://developer.apple.com/videos/play/wwdc2025/311/?time=1848) |

## Resources

- [Safely Mixing Swift and C++](https://www.swift.org/documentation/cxx-interop/safe-interop/)
- [-fbounds-safety: Enforcing bounds safety for C](https://clang.llvm.org/docs/BoundsSafety.html)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/311/4/10e5709a-8f4f-488a-92f6-f551b4ce97c5/downloads/wwdc2025-311_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2025/311/4/10e5709a-8f4f-488a-92f6-f551b4ce97c5/downloads/wwdc2025-311_sd.mp4?dl=1)

## Related Video Links

- **WWDC25**: [Improve memory usage and performance with Swift](https://developer.apple.com/videos/play/wwdc2025/312)

## Summary

### 0:00 - Introduction

Learn about app security, particularly when mixing Swift — a safe by default language — with C and C++, which can be vulnerable. Swift introduces new features to enhance safety when integrating these languages: strict memory safety, annotations for C/C++ functions and types, and tools to make C/C++ code safer.

### 2:39 - Finding unsafe call in Swift

The example demonstrates an app written in Swift that interfaces with C and C++ code for image filters, which can introduce security risks. Swift 6.2's new Strict Memory Safety compiler mode is used to identify and flag unsafe code, mostly involving C and C++ pointers, enabling you to enhance the app's security.

### 4:55 - Calling C/C++ safely

Swift 6.2 introduces 'Span', a new safe pointer type. By annotating C/C++ code with bounds and lifetime info, Swift can convert unsafe pointers to 'Spans', enabling safe function calls from Swift without modifying the original C/C++ code. Learn more about Span in "Improved memory usage and performance with Swift".

### 7:25 - Functions taking pointers

When a function takes a raw pointer, it doesn't have bounds information to prevent the function from reading or writing outside of its bounds. To enable the compiler to understand the relationship between raw pointers and their corresponding sizes, the 'counted_by' and 'noescape' annotations are necessary. When the pointer is annotated with these, the function can be called from Swift, using a Span. The example also discusses the differences between Swift and C++ 'Span' types. While both aim to safely access contiguous memory, C++ 'Span' lacks lifetime information, which can lead to use-after-free bugs. To mitigate this, the 'noescape' annotation is used to indicate that a parameter, whether a C++ 'Span' or a raw pointer, should not be stored and used outside the function scope. By applying these annotations and using 'Span', the example eliminates unsafe pointer usage, reduces the risk of memory-related bugs, and makes the code more maintainable and readable, all while enabling seamless interaction between Swift and C/C++ functions.

### 17:13 - Functions returning pointers

It can be risky to call a C/C++ function that returns a pointer or a C++ Span, because it doesn't track if the memory it's pointing to is still valid. To mitigate this, a 'lifetimebound' annotation enables the compiler to enforce safe usage, eliminating use-after-free bugs.

### 20:16 - Importing custom types

In Swift, certain C++ idiomatic types can be directly imported and used safely with annotations. Custom view types, which are structs containing pointers or references to memory they don't own, can be imported as non-escapable types using the 'SWIFT_NONESCAPABLE' annotation. This ensures they do not outlive the memory they point to, preventing use-after-free bugs. Reference-counted types, which own the memory they refer to and track references via counting, can be imported using the 'SWIFT_SHARED_REFERENCE' annotation. This allows Swift to automatically manage their lifetime. Additionally, function return values can be annotated as 'SWIFT_RETURNS_RETAINED' or 'SWIFT_RETURNS_UNRETAINED' to specify whether the caller is responsible for releasing or retaining the returned reference-counted object, making ownership expectations explicit and enabling Swift to manage memory safely.

### 26:57 - Improving safety of C/C++

Tools exist to enhance bounds safety in C and C++. Xcode's C++ Standard Library Hardening enables bounds checks on standard containers and views, and errors can be turned on for unsafe pointer usage in C++. For bounds safety, set "Enforce bounds-safe buffer usage in C++" to yes in your project's build settings. For C, a new language extension that you can use in Xcode guarantees bounds safety, requiring annotations to express bounds information, and inserting bounds checks at runtime. You can enable this language extension for all C files in your Xcode project's settings.

### 30:48 - Wrap-up

Using the information in this session, you can safely mix Swift, C, and C++ code. Key steps include enabling strict memory safety in Swift, annotating unsafe C/C++ APIs, and utilizing new bounds safety features in C/C++. Community feedback and participation is encouraged to improve interoperability.

## Transcript

[00:07] Hi, my name is Yeoul.
[00:08] I’m the manager of the Secure Language Extension team at Apple.
[00:13] When creating an app, it’s crucial to prioritize security.
[00:18] This means protecting your users' private information from potential attackers.
[00:24] These bad actors often exploit vulnerabilities in code
[00:28] written in C and C++, which are unsafe languages.
[00:33] On the bright side, if your app already uses Swift,
[00:37] the language is safe by default.
[00:39] That's fantastic news.
[00:43] But even if you are writing all your new code in Swift,
[00:46] your app may still have some C and C++ code
[00:49] in older parts of your code base.
[00:52] Or, it might rely on external libraries.
[00:57] When you mix these languages,
[00:59] it’s important to make sure that Swift safety guarantees aren’t compromised.
[01:04] At a high level, the problem is that C and C++ functions
[01:08] that take or return raw pointers are very difficult to call safely.
[01:14] Calling them incorrectly might cause security
[01:17] and stability bugs such as buffer overflows and use-after-frees.
[01:22] Because of this, pointers from C and C++ are imported as unsafe types in Swift.
[01:29] For example, a C integer pointer is imported as an UnsafeMutablePointer.
[01:35] Swift puts unsafe in the type name on purpose.
[01:39] That lets me know I cannot rely on its normal safety guarantees
[01:43] when calling the function.
[01:46] However, I know that some functions are possible to call safely from Swift.
[01:52] But until now, C and C++ didn’t have a way to convey how to do so.
[01:59] And this is what this talk is about.
[02:02] First, I’ll describe a new feature, strict memory safety,
[02:07] that helps identify unsafe calls in Swift.
[02:10] Second, I’ll cover how to annotate C and C++ functions
[02:15] to convey missing information so Swift can call them safely.
[02:20] Then, I’ll explain how to annotate custom C++ types for safe importing.
[02:26] Finally, while it is never possible to make C-based languages as safe as Swift,
[02:33] I’ll describe some tools to make C and C++ code a bit safer.
[02:38] Swift 6.2 has a cool new feature to help catch calls to unsafe C and C++ functions.
[02:46] I'll demonstrate this on an app I wrote,
[02:49] where users can share cute profile photos of their pets.
[02:54] This app has access to user super sensitive private information,
[02:58] like their dog’s middle name, so I want to keep it secure.
[03:03] It's written in Swift.
[03:05] However, it also calls into C and C++ code to apply custom image filters.
[03:12] I want to find all the unsafe calls to C and C++ within the app
[03:16] so I can make them safe.
[03:20] The tricky part is sometimes finding those calls can be hard.
[03:25] Swift is safe by default, but it allows use of unsafe constructs,
[03:30] especially when interoperating with C and C++.
[03:35] For example, behind the scenes, and percent imageData
[03:39] creates an UnsafeMutablePointer,
[03:42] which I can tell from the name is unsafe.
[03:45] But that’s not so easy to notice when I’m reading this code.
[03:51] To spot all calls to unsafe functions,
[03:53] I can now use a new compiler mode in Swift 6.2
[03:57] called Strict memory safety.
[04:01] When Strict Memory Safety is turned on,
[04:03] The compiler alerts me to any unsafe code along with nodes explaining the reasoning.
[04:11] Strict memory safety is not enabled by default,
[04:14] but since my app is security sensitive,
[04:17] I’m definitely going to turn it on.
[04:20] Let’s check this out in Xcode.
[04:27] I’ll flip Strict Memory Safety to yes in my project’s build settings to opt-in.
[04:35] When I rebuild,
[04:36] the compiler provides warnings to help me spot unsafe constructs.
[04:47] I see some new warnings now.
[04:49] Most of this unsafe code involves C and C++ pointers.
[04:55] I’ll show you how to safely call functions that use these pointers from Swift.
[05:01] But first, let’s talk about what makes it so hard to use C and C++ pointers safely.
[05:09] Pointers are a powerful and useful tool.
[05:12] They give me the ability to performantly look into memory
[05:16] without needing to copy it.
[05:19] But they are very hard to use safely.
[05:22] The root of the problem is that C and C++
[05:25] don’t help programmers to avoid making mistakes.
[05:29] So for example, nothing stops me from accidentally using a piece of memory
[05:35] after it has been freed or from accessing past the bounds of a buffer.
[05:41] Here's some good news.
[05:42] Swift 6.2 introduces a new safe pointer type called Span
[05:48] that provides the benefits of pointers
[05:50] while automatically preventing those mistakes.
[05:55] A Span acts like a pointer but has safety built in.
[05:59] Swift ensures you cannot do unsafe things with it.
[06:03] And if you need to modify memory, there’s a MutableSpan as well.
[06:08] To learn more about Span,
[06:10] check out “Improved memory usage and performance with Swift.”
[06:16] It would be great if Swift could import C and C++ pointers as Spans
[06:21] rather than as unsafe pointers.
[06:24] Unfortunately, the compiler is missing two key pieces of information
[06:29] to allow it to do so safely.
[06:33] Without information from C++ about the bounds of a pointer,
[06:37] Swift can't prevent out-of-bounds accesses.
[06:41] And without information from C++ about the lifetime of the pointer,
[06:46] Swift can’t prevent it from being used after it is freed.
[06:50] The key idea is that if the programmer provides that missing information,
[06:56] Swift can treat an unsafe pointer as a Swift Span.
[07:01] In Swift 6.2, I can provide that missing information to the compiler
[07:07] by adding annotations to my C and C++ code.
[07:11] This doesn't change how that code works.
[07:14] It just makes its assumptions explicit.
[07:18] This enables Swift to make safe calls to C and C++ code that uses pointers.
[07:25] Let’s talk about how to annotate functions that take and return pointers.
[07:31] To do that, let's return to my app.
[07:42] The first warning is on a use of invertImage function
[07:45] that takes a raw pointer.
[07:49] I’ll show you how to safely call functions like that,
[07:53] the ones that take pointers as parameters.
[07:58] As I mentioned, raw pointers are missing bounds information,
[08:02] so there’s no way to verify whether they access within bounds.
[08:07] If I don’t use them carefully, they can cause out-of-bounds memory errors.
[08:13] Here's an example.
[08:15] The InvertImage function is called from Swift.
[08:18] The function takes an image pointer, which is a raw pointer to the image,
[08:24] and the size has separate parameters.
[08:28] But since image pointer is just a raw pointer,
[08:31] there’s nothing stopping me from accidentally passing a size
[08:35] that’s too large.
[08:36] If I do, the function will read and write past the bounds of the buffer.
[08:42] And this is exactly one of the problems that Span solves.
[08:47] Imagine if invertImage were imported as a Swift function that takes a Span.
[08:53] Then I could pass a Span directly, instead of a raw pointer and size separately.
[09:00] That’ll automatically protect me from mistakes like passing the wrong size,
[09:05] because Spans always carry the correct bounds information
[09:09] for the memory they point to.
[09:11] Then, behind the scenes, the compiler will take care of unwrapping the Span,
[09:17] extracting the correct pointer and size, and pass them to the C function for me.
[09:23] That way, there will be no room for mistakes.
[09:28] The compiler can do this,
[09:30] but it is missing the connection between the raw pointer and the size.
[09:36] The invertImage function assumes that the pointer refers to a buffer
[09:40] of imageSize elements,
[09:43] but that's only an implicit assumption.
[09:46] I need to express that relationship explicitly
[09:50] so both humans and the compiler understand that.
[09:54] That can be expressed with the counted_by annotation.
[09:59] The annotation tells the compiler about the number of elements in the memory
[10:04] pointed to by the pointer.
[10:07] Then the pointer also needs another annotation called noescape
[10:13] for missing lifetime information.
[10:15] But you can ignore it for now.
[10:17] I'll get into that later.
[10:20] Once I provide this extra information,
[10:23] I can now safely call the function from Swift by passing a Span directly.
[10:28] Then the compiler will automatically take care of the rest.
[10:32] This way, mistakes are not even possible.
[10:37] I'll return to my invertImage function.
[10:49] I’ll add counted_By and noescape annotations on the invertImage function.
[11:02] And I’ll jump to the decoration and add the same annotations.
[11:18] Then I’ll jump back to the call site in Swift.
[11:27] I will now pass imageData spent directly to call the function from Swift.
[11:41] Now there’s no unsafe pointer involved, so the warning’s gone.
[11:51] The next warning is on the function applyGrayScale.
[11:55] It says that the function uses an unsafe C++ type.
[12:02] Let’s take a look at the C++ definition of that function.
[12:07] As the name implies,
[12:08] applyGrayScale is a function that applies a grayscale effect on the input image.
[12:15] The function takes a view of the image,
[12:17] which you can see is of a C++ Span type.
[12:21] Up until this point, we’ve talked about Spans in Swift.
[12:25] But C++ also has a notion of Spans.
[12:29] And we see the warning because Swift considers C++ Spans unsafe,
[12:34] even though they are trying to solve the same problem.
[12:38] Similarly to Swift Spans, C++ Spans are a standard type
[12:43] used to access contiguous memory owned by someone else.
[12:48] They contain a pointer to that memory and its size.
[12:53] Because C++ Spans know their size,
[12:56] they can safely check for out of bounds accesses, just like Swift Spans.
[13:01] However, unlike Swift Spans, C++ Spans don’t have lifetime information,
[13:08] so they don’t prevent accessing the allocated memory.
[13:12] So using a C++ Span can cause a use-after-free bug.
[13:17] Here is an example.
[13:19] Imagine if the function ApplyGrayScale were to take a C++ Span named ImageView,
[13:26] which points to an array created by Swift.
[13:31] Inside apply Grayscale, I might store that pointer,
[13:35] maybe in a global variable like cachedView,
[13:38] so other C++ code can use it later.
[13:42] But here's the problem.
[13:44] Once the function returns, Swift may deallocate the array,
[13:48] assuming nothing else is using it.
[13:52] Now, the C++ code is holding onto a pointer
[13:56] that no longer points to valid memory.
[13:59] That's a dangling pointer,
[14:01] and accessing it is a classic use after free bug.
[14:06] On the other hand, a Swift Span is safe.
[14:09] It’s not allowed to outlive the memory that it points to.
[14:13] If a function takes a Swift Span, it can only use it within the function.
[14:19] It’s not allowed to keep it, such as saving it in a cachedView for later use.
[14:25] That behavior, when a pointer is kept after the function ends,
[14:30] is called escaping.
[14:32] And the compiler reports an error like this
[14:35] whenever a Span tries to escape its scope.
[14:39] This way, dangling pointers just aren’t possible with Swift Spans,
[14:45] and use after free bugs are avoided by design.
[14:49] A C++ Span doesn’t provide the same kind of guarantees.
[14:54] To use it safely, I need to manually audit the function
[14:58] so it doesn’t keep the imageView parameter to avoid a dangling pointer.
[15:04] Once I verify that the parameter doesn’t escape the C++ function,
[15:09] I need to recall that information in the function definition.
[15:14] This will allow both humans and the compiler
[15:17] to understand the function behavior.
[15:20] Adding the noescape annotation helps me do that.
[15:24] the noescape annotation can also be applied to raw pointers and references.
[15:31] Starting with Swift 6.2,
[15:34] a C++ Span parameter with the noescape annotation can be treated as a Swift Span.
[15:40] This means I can now pass a Swift Span directly to applyGrayscale,
[15:46] which is super convenient and eliminates the need for unsafe boilerplate code.
[15:52] It's incredible how calling a C++ function can be so safe and easy.
[15:58] I’ll jump to the definition of applied Grayscale
[16:09] and add noescape on the parameter imageView,
[16:19] and also on the decoration.
[16:27] Now I’ll jump back to the core site in Swift.
[16:37] Now I can remove the temporary access to unsaved mutable buffer pointer
[16:42] and directly pass Swift Span taken from imageData.
[16:52] Now the warning is gone since I safely call into applyGrayscale.
[17:03] The next warning is on the use of scanImageRow,
[17:06] which takes a C++ Span and returns another C++ Span.
[17:13] So how can I make it safe to call a function
[17:16] that returns a pointer like C++ Span?
[17:21] Returning a C++ Span can be dangerous
[17:24] because it doesn’t track whether the memory it points to is still valid.
[17:29] Here’s an example.
[17:31] ScanImageRow takes the imageView as a C++ Span
[17:35] and returns another C++ Span pointing to a selected row of the imageData.
[17:42] Once the function returns, the data will get deallocated.
[17:46] But the return C++ Span still points into that memory,
[17:50] a dangling pointer.
[17:53] Accessing it will be a use after free.
[17:56] This bug wouldn’t be possible
[17:58] if the return value could be treated like a Swift Span instead of a C++ Span.
[18:05] That’s because the compiler won’t even let me return a Swift Span
[18:09] unless it knows that the returned memory is still valid
[18:13] and so it's still safe to use.
[18:16] So when is it actually safe to use the return Span?
[18:21] It points to part of the same memory as the imageView parameter.
[18:25] That means it’s alive only as long as imageView.
[18:31] This relationship is called a lifetimebound.
[18:36] That’s exactly the missing information that Swift needs
[18:39] in order to import a return C++ Span as a Swift Span.
[18:45] I can express that with the lifetimebound annotation.
[18:49] This enables the compiler to ensure that it’s used safely.
[18:55] I’ll jump to the definition of scanImageRow.
[19:04] I’ll add the lifetimebound annotation
[19:06] to the imageView parameter of the scanImageRow function.
[19:17] And I'll do the same on the declaration.
[19:24] With the lifetimebound annotation,
[19:26] the function can now take a Swift Span and return another Swift Span.
[19:32] I'm moving to the core side in Swift.
[19:42] Here, I can now remove the unsafe pointer access
[19:45] and pass the Swift Span directly.
[19:53] The function now returns a Swift Span instead of unsafe pointer.
[19:58] Once I rebuild it, the warning will be gone.
[20:08] Now that I’ve addressed the unsafety in calling my C and C++ code,
[20:13] all the warnings have vanished.
[20:16] So far, I talked about how to treat C and C++ pointers like Swift Spans.
[20:23] But there are some other idiomatic types in C++
[20:26] that can be directly imported into Swift and used safely with annotations.
[20:32] These are custom view types and reference-counted types.
[20:37] First, we’ll see how to safely import custom C++ view types.
[20:42] A view type is a struct that contains a pointer
[20:46] or reference to memory that it doesn’t own.
[20:49] That means Swift Span is also a view type.
[20:54] So let’s take a closer look at what really makes Swift Spans safe.
[21:00] Behind the scenes, Spans are marked as a special kind of Swift type,
[21:05] nonescapable.
[21:07] Nonescapable types are often used to implement types
[21:11] that offer a view into another type’s memory
[21:15] without making a copy of it.
[21:18] Just like with Span,
[21:20] Swift makes sure that all non-escapable types do not escape their current context.
[21:26] This ensures they do not outlive the memory they point to,
[21:30] so they are protected from use after free bugs.
[21:34] C++ view types can be safely imported as non-escapable in Swift.
[21:40] All I need to do is to add an annotation.
[21:45] Here's an example.
[21:47] My app has a custom C++ struct, ImageView,
[21:51] that stores an image’s width, height,
[21:53] as well as a pointer to the image’s pixel data.
[21:58] imageView doesn’t own that pixel data.
[22:01] It belongs to another object,
[22:03] which is responsible for freeing the memory when it is no longer needed.
[22:10] This means it is not safe for imageView to escape.
[22:14] If it did, the view could use the underlying memory
[22:18] after it is deallocated.
[22:21] So I want to make sure the type never escapes.
[22:25] For that, I can add the SWIFT_NONESCAPABLE annotation.
[22:30] This way, the compiler imports the C++ type as nonescapable.
[22:36] A good rule of thumb is that
[22:38] if you have a struct that contains a view or pointer to memory that it doesn’t own,
[22:44] you should use this annotation.
[22:47] Not only view types,
[22:49] it's also a very common idiom in C++ and many other languages
[22:54] for a type to own the memory it refers to
[22:56] and track its references via reference counting.
[23:00] Swift offers a feature to safely import these types using annotations.
[23:06] For example, my image buffer struct in C++ owns its underlying imageData.
[23:13] When the struct is deallocated, the imageData is deallocated as well.
[23:19] I want image buffer to be imported as a reference counted type in Swift,
[23:24] so the compiler can automatically manage its lifetime.
[23:28] To do that,I’ll use the SWIFT_SHARED_REFERENCE annotation
[23:32] to tell the compiler what functions Swift should call to increment the reference
[23:38] count and to decrement it.
[23:40] Now Swift sees image buffer as a reference counting type.
[23:45] But there is more information that compiler needs from me
[23:49] to return the image buffer safely.
[23:53] When a C++ function returns an image buffer,
[23:56] there can be two possible situations.
[23:59] First, if the function returns a newly created image,
[24:03] it is the caller’s responsibility to release the image
[24:07] when it is done with it.
[24:09] In this case, I’ll annotate the method as SWIFT_RETURNS_RETAINED.
[24:15] This tells the Swift compiler to release the image in the caller
[24:19] when it is no longer used.
[24:21] Second, if the function returns a reference to an already existing image,
[24:27] it is the caller’s responsibility to retain the image
[24:30] if it wants to hold on to it.
[24:33] In this case, I’ll annotate the method as SWIFT_RETURNS_UNRETAINED.
[24:39] This tells the Swift compiler that it should retain the image
[24:43] if it wants to hold on to it.
[24:45] Adding these annotations makes the ownership expectations explicit,
[24:50] so Swift can manage memory safely.
[24:54] Annotating code to provide missing information
[24:58] enables Swift to safely use C and C++ functions and types.
[25:03] These annotations don’t change how the code works.
[25:07] They just make assumptions in the code explicit.
[25:11] Let’s recap the annotations we’ve covered and how to use them.
[25:17] If a function parameter or return is a pointer or array type,
[25:22] and it points to memory of more than one element,
[25:25] use the counted_by annotation to indicate the number of elements.
[25:31] If a parameter references memory owned by others
[25:35] and the parameter does not escape the function, use noescape.
[25:41] If the function return value references memory
[25:45] whose lifetime depends on the lifetime of a parameter,
[25:48] add the lifetimebound annotation.
[25:51] By adding this information, you enable Swift
[25:55] to import the pointer as a safe Swift Span type
[25:58] that doesn’t need ceremony at the call site to use.
[26:03] You can also add annotations to help Swift safely manage your custom C++ types.
[26:11] Use SWIFT_NONESCAPABLE if your C++ type stores a view,
[26:15] a pointer, or a reference to memory that it doesn’t own.
[26:20] This will tell the compiler to import your type as a non-escapable type.
[26:26] If your type is reference counted instead, you should use SWIFT_SHARED_REFERENCE.
[26:31] Then the compiler will manage its memory automatically.
[26:37] Yeah, that was a lot.
[26:39] If you want to pause the video now to get a snack or drink of water,
[26:43] now is a good time.
[26:45] Just promise me you'll be back.
[26:47] because up next, I’ll be showing some really exciting new tools
[26:52] that make C and C++ code much safer to work with.
[26:58] All right, I’ll switch gears and talk about how C and C++ code
[27:03] can actually be made safer.
[27:07] In my app,
[27:08] I added annotations to make sure that Swift can safely call into C and C++.
[27:15] However, the pure C and C++ code still remains unsafe.
[27:20] I’m just one mistake away from a security bug.
[27:24] Ideally, I would rewrite that code in Swift to get full safety.
[27:29] But sometimes that is not practical.
[27:33] It’s never possible to make C and C++ as safe as Swift,
[27:37] but here are some tools to provide partial safety in C and C++.
[27:43] First, I’ll talk about a tool we developed to enhance bounds safety for C++.
[27:51] Some of you might be wondering why C++ isn’t already bounds safe,
[27:56] given Spans already store bounds information, as I talked about earlier.
[28:01] However, the problem is, array subscripts on Spans like this
[28:06] aren’t bounds checked by default in C++.
[28:10] And the same is true for other standard containers like vectors.
[28:15] Xcode has a feature called C++ Standard Library Hardening.
[28:20] It makes sure that array subscripts on standard C++ views and containers
[28:25] have bounds checks.
[28:27] It also adds some other safety checks to the standard library.
[28:32] Even after enabling C++ Standard Library Hardening,
[28:36] there is still another problem.
[28:39] You can still use raw pointers, which cannot be bounds checked
[28:43] because they don’t have bounds information.
[28:46] So the best way to use C++ is to avoid raw pointers
[28:51] and use standard types like C++ Spans.
[28:55] To help with that, Xcode lets you turn on errors
[28:59] for when you use unsafe pointers in C++.
[29:03] This way, you can check your code and replace raw pointers with C++ Spans
[29:09] or standard containers as needed.
[29:12] Just a heads up, these errors are about bounds safety,
[29:16] not lifetime safety.
[29:20] To make your C++ projects bounds safe,
[29:23] you can set enforce bounds safe buffer usage in C++ to yes
[29:28] in your project build settings.
[29:31] That’ll enable C++ Standard Library Hardening
[29:34] and unsafe buffer usage errors all together.
[29:39] What about C?
[29:41] Unlike C++, C doesn’t have standard types like Spans
[29:46] to allow pointers to carry bounds information.
[29:49] So for C, we have developed a new language extension
[29:53] that guarantees bounds safety.
[29:56] You can now use it in Xcode.
[29:59] With this language extension enabled,
[30:02] the compiler will tell you where it is missing bounds information
[30:06] throughout your C code.
[30:08] You can then add bounds annotations to express the missing information.
[30:14] In this example, you can add the counted_by annotation on the buffer,
[30:18] the same annotation used for safe Swift and C interoperation earlier.
[30:25] Then the compiler will insert bounds check at run time
[30:29] that safely trapped on out-of-bounds memory accesses.
[30:34] I can enable the Bounds Safety extension
[30:36] for all C files in my Xcode project settings.
[30:40] To learn more check out the Bounds Safety documentation
[30:44] on the llvn.org website.
[30:48] In this talk, I describe how to ensure safety in Swift
[30:53] and safely call into C and C++ code.
[30:56] It’s never possible to make C and C++ as safe as Swift,
[31:00] but they can be made safer.
[31:04] Here are some tips for getting the best safety
[31:07] when you mix C, C++, and Swift.
[31:11] Turn on strict memory safety in Swift.
[31:14] This will alert you whenever you use unsafe constructs
[31:18] and help you find any unsafe uses of C and C++ APIs.
[31:24] Make sure Swift can safely interact with unsafe C and C++ APIs
[31:29] by adding annotations to them.
[31:32] Make C and C++ safer by default.
[31:36] You can do this by turning on the new bounds safety features for C and C++.
[31:43] We are collaborating with the open source community
[31:47] to make C, C++, and Swift work together seamlessly and safely.
[31:52] So your feedback and participation are super important to us.
[31:58] Please try it out and let us know what you think.
[32:01] Thanks for watching.

## Code

### 3:19 - Unsafety can be subtle

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=199)

```swift
// Swift
var imageData = [UInt8](repeating: 0, count: imageDataSize)
filterImage(&imageData, imageData.count)
```

### 4:01 - Strict memory safety

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=241)

```swift
// Swift
var imageData = [UInt8](repeating: 0, count: imageDataSize)
filterImage(&imageData, imageData.count)
//warning: Expression uses unsafe constructs but is not marked with 'unsafe'
```

### 8:00 - Raw pointers don't prevent out-of-bounds errors

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=480)

```swift
// C/C++
void invertImage(uint8_t *imagePtr, size_t imageSize);
```

### 8:21 - Raw pointers don't prevent out-of-bounds errors

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=501)

```swift
// Swift
var imageData = [UInt8](repeating: 0, count: imageSize)
invertImage(&imageData, imageSize)
```

### 8:30 - Raw pointers don't prevent out-of-bounds errors

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=510)

```swift
// Swift
var imageData = [UInt8](repeating: 0, count: imageSize)
invertImage(&imageData, 1000000000000)
```

### 8:48 - Solution for out-of-bounds error

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=528)

```swift
// Swift
func invertImage(_ imagePtr : inout MutableSpan<UInt8>)
```

### 8:54 - Solution for out-of-bounds error

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=534)

```swift
// Swift
var imageDataSpan = imageData.mutableSpan
invertImage(&imageDataSpan)
```

### 9:58 - Express bounds information using __counted_by

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=598)

```swift
// C/C++
void invertImage(uint8_t *__counted_by(imageSize) imagePtr __noescape, size_t imageSize);
```

### 12:10 - Unsafe function declaration taking a C++ span

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=730)

```swift
// C++
using CxxSpanOfByte = std::span<uint8_t>;
void applyGrayscale(CxxSpanOfByte imageView);
```

### 13:21 - Unsafe C++ function caching a C++ span

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=801)

```swift
// C++
CxxSpanOfByte cachedView;
void applyGrayscale(CxxSpanOfByte imageView) {
  cachedView = imageView;
  // Apply effect on image ...
}
```

### 14:08 - Swift Span prevents escaping scope

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=848)

```swift
// Swift
var cachedView: MutableSpan<UInt8>?
func applyGrayscale(_ imageView: inout MutableSpan<UInt8>) {
  cachedView = imageView // error: lifetime dependent value escapes its scope
  // Apply effect on image ...
}
```

### 15:18 - Express lifetime information using __noescape

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=918)

```swift
// C++
CxxSpanOfByte cachedView;
void applyGrayscale(CxxSpanOfByte imageView __noescape) {
  // Apply effect on image ...
}
```

### 15:56 - Safely use a C++ Span as a Swift Span

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=956)

```swift
// Swift
var imageDataSpan = &imageData.mutableSpan
applyGrayscale(&imageDataSpan)
```

### 17:21 - Returned C++ Span is unsafe

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=1041)

```swift
// C++
CxxSpanOfByte scanImageRow(CxxSpanOfByte imageView,
                           size_t width, size_t rowIndex);
```

### 18:06 - Swift Spans prevent use-after-free by design

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=1086)

```swift
// Swift
func scanImageRow(_ imageView : inout MutableSpan<UInt8>,
                  _ width : Int, _ rowIndex : Int) -> MutableSpan<UInt8>
// error: a function with a ~Escapable result requires '@lifetime(...)'
```

### 18:47 - Express lifetime dependency with __lifetimebound

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=1127)

```swift
// C++
CxxSpanOfByte scanImageRow(CxxSpanOfByte imageView __lifetimebound,
                           size_t width, size_t rowIndex);
```

### 18:50 - Safely return a C++ Span as a Swift Span

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=1130)

```swift
// Swift
var imageDataSpan = imageData.mutableSpan
var rowView = scanImageRow(&imageDataSpan, width, y)
```

### 22:29 - Import a C++ view type as SWIFT_NONESCAPABLE

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=1349)

```swift
// C++
struct ImageView {
  std::span<uint8_t> pixelBytes;
  int width;
  int height;
} SWIFT_NONESCAPABLE;
```

### 23:31 - Import a C++ reference-counted type

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=1411)

```swift
// C++
struct ImageBuffer {
  std::vector<uint8_t> data;
  int width;
  int height;
  std::atomic<unsigned> refCount;
} SWIFT_SHARED_REFERENCE(retain_image_buffer, release_image_buffer);

void retain_image_buffer(ImageBuffer *_Nonnull buf);
void release_image_buffer(ImageBuffer *_Nonnull buf);
```

### 23:57 - Safely return a reference-counted type

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=1437)

```swift
// C++
ImageBuffer *_Nonnull createImage() SWIFT_RETURNS_RETAINED;
ImageBuffer *_Nonnull getCachedImage() SWIFT_RETURNS_UNRETAINED;
```

### 27:51 - C++ standard library hardening

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=1671)

```swift
// C++
void fill_array_with_indices(std::span<uint8_t> buffer) {
  for (size_t i = 0; i < buffer.size(); ++i) {
    buffer[i] = i;
  }
}
```

### 28:59 - C++ unsafe buffer usage errors

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=1739)

```swift
// C++
void fill_array_with_indices(uint8_t *buffer, size_t count) {
  for (size_t i = 0; i < count; ++i) {
    buffer[i] = i; // error: unsafe buffer access
  }
}
```

### 30:11 - Bounds safety extension for C

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2025/311/?time=1811)

```swift
// C
void fill_array_with_indices(uint8_t *__counted_by(count) buf, size_t count) {
  for (size_t i = 0; i < count; ++i) {
    buf[i] = i;
  }
}
```
