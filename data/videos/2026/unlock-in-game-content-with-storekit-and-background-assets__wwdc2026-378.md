---
source_url: "https://developer.apple.com/videos/play/wwdc2026/378/"
video_id: "wwdc2026-378"
title: "Unlock in-game content with StoreKit and Background Assets"
year: 2026
fetched_at: "2026-06-17T14:34:25+00:00"
---

# Unlock in-game content with StoreKit and Background Assets

## Title

Unlock in-game content with StoreKit and Background Assets

## Description

Unlock native Apple In-App Purchases for your Unity game with the new StoreKit plug-in. Reduce download sizes with the new Background Assets plug-in, which delivers language-specific asset packs so each player gets just what they need. Plus, a new Steam Asset Converter helps you migrate existing builds.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2026/378/6/16c93f95-21e8-4f7f-bb96-2b3c682fa6c7/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:01 | Introduction | 1 | 33 | [Open](https://developer.apple.com/videos/play/wwdc2026/378/?time=1) |
| 0:33 | Background Assets | 33 | 95 | [Open](https://developer.apple.com/videos/play/wwdc2026/378/?time=33) |
| 1:35 | Localized asset packs | 95 | 194 | [Open](https://developer.apple.com/videos/play/wwdc2026/378/?time=95) |
| 3:14 | Convert Steam depots to asset packs | 194 | 255 | [Open](https://developer.apple.com/videos/play/wwdc2026/378/?time=194) |
| 4:15 | Unity plug-ins | 255 | 352 | [Open](https://developer.apple.com/videos/play/wwdc2026/378/?time=255) |
| 5:52 | StoreKit and Background Assets sample code | 352 | 505 | [Open](https://developer.apple.com/videos/play/wwdc2026/378/?time=352) |
| 8:25 | Game presence | 505 | 550 | [Open](https://developer.apple.com/videos/play/wwdc2026/378/?time=505) |
| 9:10 | Next steps | 550 | 599 | [Open](https://developer.apple.com/videos/play/wwdc2026/378/?time=550) |

## Resources

- [Apple Unity Plug-Ins on GitHub](https://github.com/apple/unityplugins)
- [Background Assets](https://developer.apple.com/documentation/BackgroundAssets)
- [StoreKit](https://developer.apple.com/documentation/StoreKit)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/378/6/16c93f95-21e8-4f7f-bb96-2b3c682fa6c7/downloads/wwdc2026-378_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2026/378/6/16c93f95-21e8-4f7f-bb96-2b3c682fa6c7/downloads/wwdc2026-378_sd.mp4?dl=1)

## Related Video Links

- **WWDC26**: [Enhance your presence on the App Store](https://developer.apple.com/videos/play/wwdc2026/205)
- **Meet with Apple**: [Chart your game's course to Apple platforms](https://developer.apple.com/videos/play/meet-with-apple/239)
- **WWDC25**: [Discover Apple-Hosted Background Assets](https://developer.apple.com/videos/play/wwdc2025/325)
- **WWDC22**: [Plug-in and play: Add Apple frameworks to your Unity game projects](https://developer.apple.com/videos/play/wwdc2022/10065)

## Summary

### 0:01 - Introduction

New tools for building games on Apple platforms: updates to Background Assets, new Unity plug-ins for In-App Purchase, and ways to enhance your presence on the App Store and Apple Games app.

### 0:33 - Background Assets

Apple-Hosted Managed Background Assets save players time and storage by downloading asset packs only when needed. Now with Apple-hosting, up to 200 GB per app is included in the Developer Program.

### 1:35 - Localized asset packs

Localized asset packs greatly reduce the size of assets that players need to download by allowing the system to identify the player’s preferred language selected in Settings and only deliver assets for your game in that language.

### 3:14 - Convert Steam depots to asset packs

Learn how to bring your Steam depots into asset pack manifests and asset pack archives to ship along with your game on Apple platforms.

### 4:15 - Unity plug-ins

Two new Apple Unity plug-ins: Background Assets and StoreKit expose C# APIs that bridge to the native frameworks. Build and test with Xcode 27, Python 3, and Unity 2022 LTS or later.

### 5:52 - StoreKit and Background Assets sample code

Examples of how to use the C# version of the native StoreKit and Background Assets APIs in your game.

### 8:25 - Game presence

Make your game stand out with new visuals for your product page header and search results.

### 9:10 - Next steps

Ways to go further — upload localized asset packs in App Store Connect to reduce app size, adopt new Unity plug-ins, and highlight features with new image and video assets in the App Store and Apple Games app.

## Transcript

[00:07] Hello, I'm Sam, and I'm an engineer on the StoreKit team.
[00:11] In this session, I'll dive into new tools
[00:14] to help you create the best games on Apple platforms.
[00:17] First, I'll cover updates to Background Assets.
[00:21] Then, I'll introduce new Unity plug-ins
[00:23] to help deliver a great In-App Purchase experience.
[00:26] Finally, I'll review how to enhance your presence
[00:29] on the App Store and Apple Games app.
[00:32] I'll start with updates to Background Assets.
[00:36] Here's an app I've been working on called The Coast.
[00:38] It's a jam-packed game with many different levels to play.
[00:42] In addition to the game content, the app includes lots of audio,
[00:46] video, textures, and machine learning models,
[00:49] but these assets are only really needed at specific moments.
[00:53] Rather than downloading all of the assets upfront
[00:56] and taking up storage space,
[00:57] Managed Background Assets saves your players time and storage.
[01:02] The system automatically downloads your asset packs when they're needed
[01:05] to provide a great gaming experience for players.
[01:09] And for apps on the App Store,
[01:11] Apple can host up to 200 GB of assets per app,
[01:14] included in the Developer Program membership.
[01:18] Apple-Hosted Background Assets is available starting with iOS,
[01:21] iPadOS, macOS, tvOS, and visionOS 26.
[01:26] For a deep dive on setup and API integration,
[01:29] check out the session
[01:31] "Discover Apple-Hosted Background Assets" from WWDC25.
[01:35] In iOS 27, Managed Background Assets becomes even more powerful
[01:40] with localized asset packs.
[01:42] Localized asset packs greatly reduce the size of assets
[01:45] that players need to download
[01:47] by allowing the system to identify the player's preferred language
[01:50] selected in Settings,
[01:52] and only deliver assets for your game in that language.
[01:56] If asset packs for the user-selected language are not provided,
[01:59] the system automatically falls back to the closest language match.
[02:04] In The Coast, I set English as the primary language,
[02:07] with French and German also available.
[02:10] Without localized asset packs,
[02:12] the system installs all of these assets to the player's device.
[02:16] After localizing my asset packs,
[02:18] if a player sets their system-wide language preference as German,
[02:22] the system only installs the German asset packs on their device.
[02:26] Localizing asset packs significantly decreases the storage
[02:30] that my game requires.
[02:33] If I select English-UK as my system language preference,
[02:36] the system understands that an English-UK asset pack was not provided.
[02:41] As a fallback, the base language asset pack of the preferred user language is used,
[02:46] which in this case defaults to English-US.
[02:50] In another scenario, if I select Spanish as my system language preference,
[02:54] The Coast did not provide Spanish asset packs,
[02:57] and there is no similar regional variant available,
[02:59] so here the system falls back to the primary app language
[03:03] which is English.
[03:06] To support localized asset packs in your game,
[03:09] update your asset pack manifest JSON files with a language tag.
[03:13] If you're building a game on Steam,
[03:15] you may already manage your game's assets with depots.
[03:19] You can now more easily convert your Steam depots to asset packs
[03:22] to distribute with your game on Apple platforms.
[03:26] To use the Steam asset converter on macOS,
[03:29] install Xcode 27,
[03:31] and run xcrun ba-package convert on the command line.
[03:35] Three arguments are passed in:
[03:37] the ID of the asset pack, the language ID, if applicable,
[03:42] and the desired download policy.
[03:45] Pass your Steam manifest build script as input,
[03:48] and an asset pack manifest with the specified name will be output.
[03:53] The same tool is coming soon to Linux and Windows.
[03:57] Once the asset pack manifest is created,
[03:59] you can generate an asset pack archive by running ba-package again
[04:03] using the new manifest file as input,
[04:06] and an asset pack archive will be output.
[04:10] The packaged asset pack archive is now ready to be used in your game!
[04:14] If you are developing with Unity,
[04:16] you can also utilize the updates to Background Assets.
[04:20] I'm excited to share two new plug-ins
[04:22] are joining the Apple Unity plug-in portfolio:
[04:25] Background Assets and StoreKit.
[04:28] Apple Unity plug-ins enable your game to tap into the latest features
[04:32] and game services across Apple platforms.
[04:36] The Background Assets and StoreKit plug-ins are available now for download,
[04:40] alongside Apple's existing plug-ins on GitHub.
[04:43] The repository can be found in the resources of this session,
[04:47] and it provides instructions for building and installing the plug-ins.
[04:52] Once you download the new Unity plug-ins,
[04:54] you can build them with the same Python script
[04:56] used to build the other Apple Unity plug-ins.
[04:59] Both new plug-ins expose a C#-based Unity API
[05:03] which acts as a bridge to the underlying native framework.
[05:07] To build, package, and test the plug-ins,
[05:09] use Xcode 27, Python 3, and Unity 2022 LTS or later.
[05:16] Check out the Meet with Apple session:
[05:17] "Chart your game's course to Apple platforms"
[05:20] to learn more about setting up and configuring your project
[05:22] with other Unity plug-ins from Apple.
[05:25] And for best practices when building your game,
[05:27] check out "Plug-in and play: Add Apple frameworks to your Unity game projects"
[05:32] from WWDC22.
[05:36] Once the plug-ins are installed in your project,
[05:38] open your game in the Unity editor.
[05:41] By adopting StoreKit in your project,
[05:43] you can reach players around the world, across all Apple platforms,
[05:47] and offer In-App Purchases
[05:49] through the App Store's safe and trusted commerce platform.
[05:53] The C# version of the StoreKit APIs provides access to common flows
[05:57] like fetching and merchandising your In-App Purchase products
[06:00] with the Product API.
[06:02] And, you can initiate a purchase for products in your game
[06:05] using the Purchase API to display the system payment sheet.
[06:09] After purchasing, use the PurchaseResult to check that the purchase was successful
[06:14] and the transaction IsVerified.
[06:16] Then, deliver the purchased content to your players
[06:19] and call Finish() to complete the transaction.
[06:22] Throughout your game's lifecycle,
[06:24] listen for new transactions with the Transaction.Updates sequence.
[06:28] A transaction is emitted through this sequence
[06:30] any time the system creates or updates transactions
[06:33] that occur outside your app or on other devices.
[06:37] Here, I have an OnUpdate handler
[06:40] that is called at app startup inside a listener for transaction updates.
[06:44] For consumables, I first check that the transaction was not revoked
[06:48] and then grant access to the customer.
[06:50] For non-consumables and subscriptions, currentEntitlements is the source of truth
[06:55] for what a customer is entitled to.
[06:57] It already filters refunded, revoked, and expired states
[07:01] for nonconsumables and subscriptions,
[07:03] so we can grant access to customers once we know the transaction is verified.
[07:08] Finally, call Finish() on your verifiedTransaction.
[07:13] When content is purchased by your players, you can use the Background Assets plug-in
[07:17] to ensure an asset pack is locally available
[07:19] and then start serving the content to players.
[07:23] If a download is necessary,
[07:24] then you can monitor download progress, and update your game's UI
[07:28] by iterating over the status updates
[07:30] that the DownloadStatusUpdatesAsync method yields.
[07:34] After configuring your game with the new plug-ins,
[07:37] export your project to Xcode,
[07:38] and leverage the powerful testing capabilities
[07:41] included with StoreKit Testing in Xcode and the Background Assets mock server.
[07:46] To set up StoreKit Testing in Xcode,
[07:48] create a StoreKit configuration file and add your test products.
[07:53] Then, edit your target's scheme,
[07:55] select Run,
[07:57] and choose your StoreKit Configuration file in the drop-down.
[08:00] Here is where you can also select the folder
[08:02] where your packaged asset packs are stored for the mock server to send to your game.
[08:07] Now you're ready to build and run!
[08:09] When you run your project in Xcode 27,
[08:12] the Background Assets mock server
[08:13] automatically starts and attaches to your debug session
[08:17] to serve assets in your game.
[08:19] Sandbox testing is also available to help test the user experience
[08:22] with products you set up in App Store Connect.
[08:25] When you're ready to submit your game to the App Store
[08:28] you can add new visuals to your product page header and search results
[08:31] to make your game stand out.
[08:34] The images and videos you add to your App Store search results
[08:37] will also appear in the Apple Games app,
[08:39] providing more ways to visually highlight your game.
[08:42] Check out "Enhance your presence on the App Store" from WWDC26
[08:47] to learn more about configuring these assets.
[08:50] Finally, when your game is published and players purchase new content,
[08:54] they'll use the redesigned system payment sheet in iOS 27.
[08:58] It works great in landscape mode,
[09:00] so people can unlock content, and continue gaming.
[09:04] Before we conclude,
[09:05] let's review the next steps to improve your development workflow
[09:08] and create an even better gaming experience for players.
[09:12] Further reduce your app size
[09:14] and efficiently deliver content to your players
[09:16] by uploading localized versions of your asset packs in App Store Connect.
[09:20] Bring the power of the native Managed Background Assets
[09:23] and StoreKit APIs to your Unity game by installing new Apple Unity plug-ins.
[09:29] When you finish updating your game,
[09:31] plan for how you can highlight your features
[09:32] using new image and video assets in the App Store and Apple Games app.
[09:37] Whether you're starting fresh or building on top of years of work,
[09:41] these new features will help you reach millions of players worldwide
[09:44] on Apple platforms.
[09:46] Thank you for joining me, and now, go take your game to the next level!

## Code

### 3:06 - Asset pack manifest for a localized asset pack

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/378/?time=186)

```swift
// Asset pack manifest

{
   "assetPackID": "voice-english",
   "downloadPolicy": { /* … */ },
   "language": "en-US",
   "sourceRoot": ".",
   "fileSelectors": [ /* … */ ],
   "platforms": [ /* … */ ]
    //… 
}
```

### 3:27 - Convert a Steam depot to an asset pack manifest

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/378/?time=207)

```swift
# Convert a Steam depot to an asset pack manifest
xcrun ba-package convert --asset-pack-id voice-english -l en-US --on-demand voice-english.vdf -o voice-english.json
```

### 3:28 - Convert an asset pack manifest to an asset pack archive

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/378/?time=208)

```swift
# Convert an asset pack manifest to an asset pack archive
xcrun ba-package voice-english.json -o voice-english.aar
```

### 5:52 - Fetch and purchase products with the StoreKit plug-in

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/378/?time=352)

```swift
// Fetch and purchase products with the StoreKit plug-in

using UnityEngine;
using Apple.StoreKit;

async void Start() {
    var products = await Product.FetchProducts(new[] {
            "com.thecoast.capecod"
    });
}
```

### 6:01 - Fetch and purchase products with the StoreKit plug-in

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/378/?time=361)

```swift
// Fetch and purchase products with the StoreKit plug-in

using UnityEngine;
using Apple.StoreKit;

async void Purchase(Product product) {
    var result = await product.Purchase();
    if (result.Result == PurchaseResult.ResultEnum.Success
        && result.TransactionVerification.IsVerified)
    {
        // Unlock access to purchased content

        result.TransactionVerification.SafePayload.Finish();
    }
}
```

### 6:23 - Listen for Transaction updates with the StoreKit plug-in

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/378/?time=383)

```swift
// Listen for Transaction updates with the StoreKit plug-in

using UnityEngine;
using Apple.StoreKit;

public static class TransactionListener {
    public static void Initialize() => Transaction.Updates += OnUpdate;


    async void OnUpdate(VerificationResult<Transaction> result) {
        if (!result.IsVerified) return;
        var verifiedTransaction = result.SafePayload;

        // Consumables are not in CurrentEntitlements, so handle them inline
        if (verifiedTransaction.ProductType == ProductType.ProductTypeEnum.Consumable) {
            if (verifiedTransaction.RevocationDate != null) {
                // Revoke the consumable identified by verifiedTransaction.ProductId
            } else {
                // Grant access to the consumable
            }
        }else {
            // Non-consumables and subscriptions: re-read CurrentEntitlements as source of truth
            await foreach (var verificationResult in Transaction.GetCurrentEntitlements()) {
                if (!verificationResult.IsVerified) continue;
                // Grant access to the product
            }
        }
        verifiedTransaction.Finish();
    }
}
```

### 7:13 - Download asset packs with the Background Assets plug-in

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2026/378/?time=433)

```swift
// Download asset packs with the Background Assets plug-in

using Apple.BackgroundAssets;
using UnityEngine;

async void LoadTutorial(string language) {
    try {
        string assetPackId = $"tutorial-{language}";
        AssetPackManifest manifest = await AssetPackManager.GetManifestAsync();
        AssetPack assetPack = manifest.GetAssetPack(assetPackId);
        CancellationTokenSource tokenSource = new CancellationTokenSource();
        _ = Task.Run(async () => {
            await foreach (AssetPackManager.DownloadStatusUpdate statusUpdate in AssetPackManager.DownloadStatusUpdatesAsync(assetPackId)) { 
            		// Update download progress in UI
            }
        }, tokenSource.Token);
        await AssetPackManager.EnsureLocalAvailabilityOfAssetPackAsync(assetPack);
        tokenSource.Cancel();
        // Start tutorial with the locally available assets
    } catch (Exception exception) {
        // Handle the exception
    }
}
```
