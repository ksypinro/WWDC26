---
source_url: "https://developer.apple.com/videos/play/wwdc2024/10131/"
video_id: "wwdc2024-10131"
title: "Support semantic search with Core Spotlight"
year: 2024
fetched_at: "2026-06-17T15:19:52+00:00"
---

# Support semantic search with Core Spotlight

## Title

Support semantic search with Core Spotlight

## Description

Learn how to provide semantic search results in your app using Core Spotlight. Understand how to make your app's content available in the user's private, on-device index so people can search for items using natural language. We'll also share how to optimize your app's performance by scheduling indexing activities. To get the most out of this session, we recommend first checking out Core Spotlight documentation on the Apple Developer website.

## Video Link

https://devstreaming-cdn.apple.com/videos/wwdc/2024/10131/5/537550D3-98A7-4C5B-B4BC-CD55CDAD3547/cmaf.m3u8

## Chapters

| Time | Chapter | Start | End | Link |
| --- | --- | ---: | ---: | --- |
| 0:00 | Introduction | 0 | 97 | [Open](https://developer.apple.com/videos/play/wwdc2024/10131/?time=0) |
| 1:37 | Searchable content | 97 | 305 | [Open](https://developer.apple.com/videos/play/wwdc2024/10131/?time=97) |
| 5:05 | Demo: Creating an index delegate extension | 305 | 416 | [Open](https://developer.apple.com/videos/play/wwdc2024/10131/?time=305) |
| 6:56 | Results and suggestions | 416 | 558 | [Open](https://developer.apple.com/videos/play/wwdc2024/10131/?time=416) |
| 9:18 | Ranking | 558 | 617 | [Open](https://developer.apple.com/videos/play/wwdc2024/10131/?time=558) |
| 10:17 | Wrap-up | 617 | 655 | [Open](https://developer.apple.com/videos/play/wwdc2024/10131/?time=617) |

## Resources

- [Forum: UI Frameworks](https://developer.apple.com/forums/topics/ui-frameworks?cid=vf-a-0010)
- [Core Spotlight](https://developer.apple.com/documentation/CoreSpotlight)
- [HD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10131/5/537550D3-98A7-4C5B-B4BC-CD55CDAD3547/downloads/wwdc2024-10131_hd.mp4?dl=1)
- [SD Video](https://devstreaming-cdn.apple.com/videos/wwdc/2024/10131/5/537550D3-98A7-4C5B-B4BC-CD55CDAD3547/downloads/wwdc2024-10131_sd.mp4?dl=1)

## Related Video Links

- **WWDC24**: [Bring your app’s core features to users with App Intents](https://developer.apple.com/videos/play/wwdc2024/10210)
- **WWDC21**: [Showcase app data in Spotlight](https://developer.apple.com/videos/play/wwdc2021/10098)

## Summary

Not available on page

## Transcript

[00:06] Hi, I’m Jennifer, an engineer working on the Spotlight team.
[00:10] We care deeply about search,
[00:12] and today, I’m super excited to introduce all the new APIs from Spotlight
[00:16] that will let you build a powerful search experience in your own app.
[00:20] CoreSpotlight is a framework that allows your app
[00:23] to donate searchable content to Spotlight,
[00:25] and then retrieve that content with a query.
[00:27] It’s a great way to enhance your app’s persistent storage solution for search.
[00:32] Searchable content that your app donates is stored in a private,
[00:35] entirely local index, that never leaves the device.
[00:38] Users can search for your content in Spotlight,
[00:40] but no other apps will be able to see the data.
[00:43] CoreSpotlight makes it easy to provide search results and suggestions in your app
[00:47] from the natural language search terms that come directly from a search bar.
[00:51] This year, CoreSpotlight supports query understanding with semantic search.
[00:55] Up until now, Spotlight searched for content in your app,
[00:58] but search terms had to match exactly.
[01:01] With semantic search, people can search for content in your app in their own way,
[01:05] with search terms that can be similar in meaning.
[01:07] And with Spotlight’s query understanding models,
[01:09] you can be sure to find the right results no matter how you search for it.
[01:13] Today, we’ll walk through how to build a full search experience in your app,
[01:16] starting with providing content to the search index,
[01:19] and following best practices for data migration and recovery.
[01:22] We’ll look at how to retrieve results and suggestions,
[01:25] and then how to boost the ranking of search results
[01:27] that are most relevant to the user.
[01:29] We’ll be building an app that lets
[01:30] a person search for journal entries that they’ve written.
[01:33] You can find the full code for this sample app at the link below.
[01:37] The first step to building a great search experience
[01:40] is to donate searchable content to Spotlight
[01:42] that represents what people are going to want to search in your app.
[01:45] In the journaling app, people can search over all journal entries,
[01:48] so each journal entry will be a searchable item.
[01:51] With that in mind, you’ll want to index items in a way
[01:54] that can they can be retrieved with a query
[01:56] to directly populate the views of your user interface.
[01:59] Currently, semantic search works best on text
[02:01] or media assets, such as images and videos.
[02:04] So to get the best results, you’ll want to ensure
[02:06] your searchable items have the appropriate content type.
[02:09] And, you’ll want to use system-defined attributes, whenever possible.
[02:13] Create a CSSearchableItem by providing a unique identifier,
[02:17] an optional domain identifier, and the attribute set.
[02:20] The unique identifier should be stored
[02:22] in your app’s persistent storage solution
[02:24] so that the full item data can be recovered.
[02:28] Next, create a CSSearchableAttributeSet,
[02:31] and be sure to always set a valid content type
[02:34] Check out our documentation to see
[02:35] the full list of supported UT types,
[02:38] or learn how to create your own custom content type.
[02:41] When donating searchable items with text,
[02:44] make sure to set the title and textContent.
[02:46] These attributes will be processed in the semantic index.
[02:50] If your item represents images or video assets,
[02:53] be sure to set the contentURL with the path to the asset.
[02:56] This ensures the asset can be processed in the semantic index
[02:59] from within your app’s sandboxed container.
[03:02] And then, if your item references attachments or web content,
[03:06] consider donating these as separate items to the index,
[03:09] with their own content type and attributes.
[03:11] You can use the relatedUniqueIdentifier
[03:13] to maintain a relationship with the source item.
[03:17] Once you’ve designed your searchable items,
[03:19] you’ll want to create an searchable index in Spotlight and donate them.
[03:23] We have some great new APIs to make donations more efficient
[03:25] with your app’s design.
[03:27] Including batch indexing with client state,
[03:29] and item updates.
[03:31] To start, create a named CSSearchableIndex
[03:35] fetch and validate the last client state that you sent to Spotlight,
[03:39] and then, index your searchable items.
[03:41] Notice here that the indexing call is wrapped by calls to begin a batch
[03:44] and end a batch of items donated, where the next client state can be sent.
[03:50] Client state is useful for both managing a large catalog of items,
[03:53] as well as maintaining data integrity between your app and Spotlight.
[03:57] Client state is also useful in preventing over-donation of items,
[04:00] which can have an impact on performance in your app.
[04:03] And when paired with the new isUpdate flag,
[04:05] your app can be sure to always donate only what is needed.
[04:09] Migration and recovery are an important part
[04:11] of building a consistent search experience.
[04:13] Your spotlight index is completely local and private.
[04:16] That’s why you’ll need to take steps to ensure that your searchable content
[04:19] stays up-to-date in Spotlight.
[04:21] When Spotlight needs to migrate the index,
[04:23] or otherwise recover from data corruption, interruption, or other issues,
[04:27] it will make a request to your app to re-index all items,
[04:30] or a specific set of items.
[04:32] Your app can respond to these requests by both adopting the delegate protocol,
[04:36] for when your app is running live,
[04:38] and implementing the delegate extension,
[04:40] that Spotlight can call up separately from your app.
[04:44] An index delegate extension allows Spotlight to schedule the requests
[04:48] during favorable device conditions,
[04:50] such as when the device is sleeping or idle,
[04:52] so that items can be migrated over time,
[04:54] with little change to your app’s existing search functionality.
[04:57] Setting up an index delegate extension is super simple
[05:00] with the new Xcode file targets.
[05:02] Let’s take a look at how to do this.
[05:05] Starting in the journaling app, which has already been configured
[05:07] to donate searchable content with our bundle ID:
[05:10] The first thing to do, is create a new target:
[05:13] Navigate to the File menu,
[05:15] and select New, Target.
[05:19] Select the platform for the extension, here we're starting with macOS,
[05:23] and then search for the new CoreSpotlight Delegate extension template.
[05:28] Click Next to configure this new target,
[05:30] and click Finish to add this new target to our project.
[05:34] Once it's added, activate the new extension.
[05:39] And we can now take a look at our stab implementation.
[05:43] Now, since Spotlight will be the one to launch this process on our behalf,
[05:47] we have a handy command line utility to help us debug.
[05:50] So, let's go ahead and try that out.
[05:52] First, set a breakpoint in the reindex all method,
[05:54] so we can try to catch this point in the code.
[05:57] Make sure to call the acknowledgment handler
[05:59] to avoid blocking the caller.
[06:03] Next, we'll need to rebuild our app to include this new app extension,
[06:07] so select the app's target, then head to the Product menu, and select Build.
[06:17] Then we'll switch back to our extension target,
[06:19] and from the Debug menu, select Attach to Process.
[06:27] We're now ready to debug.
[06:29] At this point, we'll want to bring up the Terminal app
[06:31] to run the utility command.
[06:33] The mdutil tool allows us to simulate these requests
[06:36] to our bundle ID for debugging.
[06:38] So we can run it.
[06:40] And then hop back to our project in Xcode
[06:42] to see that we've hit the break point.
[06:45] We're now in a good spot to complete our implementation for reindexing all items,
[06:49] reindexing some items, adding support for drag and drop,
[06:52] and responding to throttling scenarios for critical donation paths.
[06:56] Now that you’ve indexed your searchable items,
[06:58] it’s time to support the search experience in your user interface.
[07:02] Queries can be configured to best support your user interface needs.
[07:05] Semantic search is enabled by default,
[07:08] but queries can also be configured to return results
[07:10] that are ranked using the same state of the art machine learning models
[07:13] that Spotlight uses,
[07:15] and you can also configure your query to support a suggestions menu in your app.
[07:19] Use CSUserQueryContext
[07:21] to configure the query that is right for your user interface.
[07:24] Make sure to set the list of attributes to be fetched for each item
[07:27] returned from the query.
[07:29] These fetched attributes typically include only what is needed
[07:31] for display in your user interface.
[07:34] Ranked results can be enabled with a flag and can be restricted in number.
[07:38] These results are often shown in a separate Top Hits section.
[07:41] Results must be sorted in your app once all results are returned,
[07:44] which can be done using the new compareByRank comparator.
[07:49] Suggestions can be configured or disabled by number as well.
[07:52] Suggestions are returned in ranked order,
[07:54] but the order can also be recovered when sorting.
[07:57] Structured queries, using the metadata syntax,
[07:59] are the best way to tailor the search results to your app’s user interface.
[08:03] As an example, if a person selects a tab to show only images,
[08:06] a filter query like this could be used to specify
[08:09] that the result set only contain images.
[08:12] Filter queries are also useful
[08:13] for content that you want to only show up in Spotlight,
[08:16] such as breadcrumbs that lead to specific parts of your app.
[08:19] Check out our documentation on using metadata syntax
[08:21] to build custom filter queries.
[08:24] The last step is to create a CSUserQuery
[08:27] with the user’s query string from the search bar, and your query context.
[08:31] Results and suggestions are returned in async responses.
[08:35] Item results are returned in async batches so if ranking is enabled,
[08:39] be sure to sort the items before display.
[08:41] Suggestions are typically returned as completions of the user’s typed string.
[08:45] CSSuggestion provides an attributed string
[08:48] that can be displayed in a suggestions menu.
[08:50] If the user engages on a suggestion,
[08:52] replace the search bar text with this string, to trigger a new search.
[08:57] Semantic search requires machine learning models
[08:59] that must be downloaded to the device, and will be run in your app’s process.
[09:04] These models may be loaded or unloaded at any time,
[09:06] to preserve your app’s memory space while running.
[09:08] That’s why you’ll want to call this class method
[09:10] just before your search interface appears, every time,
[09:13] to ensure that all resources are available as soon as a person starts searching.
[09:18] Now that search is working,
[09:19] you’ll want to think about improving the search experience over time,
[09:22] by donating signals that can improve the ranking of content
[09:25] that the user cares about most.
[09:27] Engagement and freshness are important signals
[09:29] in providing an adaptive ranking experience.
[09:32] The user might be browsing content related to a searchable item.
[09:36] Or they might initiate a search,
[09:38] then scroll through items in the result set,
[09:40] and finally, engage on a result to see its detail view.
[09:43] In each of these cases, your app can send an engagement signal
[09:46] to Spotlight to improve its ranking in future searches.
[09:51] When the user is browsing content related to a CSSearchableItem,
[09:54] set the lastUsedDate property on the item attribute set,
[09:57] and donate it back to the index as an update.
[10:00] And when a user engages with a result or engages with a suggestion from a query,
[10:05] you can mark the interaction associated with that query.
[10:09] And that’s it!
[10:10] People can now enjoy a full-fledged search experience
[10:12] that seamlessly handles diverse search content on multiple platforms and locales.
[10:17] We saw how to donate content to an entirely private,
[10:20] on-device search index.
[10:21] we reviewed how to retrieve results and suggestions,
[10:24] and how to boost the most relevant search results over time.
[10:27] Adopting Core Spotlight is a great way to help people find content in your app.
[10:31] And now with semantic search it’s more powerful than ever.
[10:35] For more information on other kinds of integrations with Spotlight,
[10:38] take a look at the session on leveraging App Intents,
[10:40] and how to get CoreSpotlight donations for free with CoreData.
[10:44] Thanks for watching, we'll see you in Spotlight!

## Code

### 2:14 - Creating CSSearchableItem

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=134)

```swift
// Creating searchable items for donation


let item = CSSearchableItem(uniqueIdentifier: uniqueIdentifier, domainIdentifier: domainIdentifier, attributeSet: attributeSet)
```

### 2:28 - Creating CSSearchableAttributeSet

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=148)

```swift
// Creating searchable content for donation


let attributeSet = CSSearchableItemAttributeSet(contentType: UTType.text)
attributeSet.contentType = UTType.text.identifier
```

### 2:40 - Searchable items with type

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=160)

```swift
// Searchable items with text


attributeSet.title
attributeSet.textContent


// Searchable items with media


attributeSet.contentType
attributeSet.contentURL


// Searchable items with links


attributeSet.contentURL
attributeSet.relatedUniqueIdentifier
```

### 3:31 - Batch indexing with client state

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=211)

```swift
// Batch indexing with client state


let index = CSSearchableIndex(name: "SpotlightSearchSample")        
index.fetchLastClientState { state, error in         
    if state == nil {
        index.beginBatch()
        index.indexSearchableItems(items)
        index.endIndexBatch(expectedClientState: state, newClientState: newState) { error in
        }
    }
}
```

### 3:56 - Avoid overwriting existing attributes

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=236)

```swift
// Make it an update to avoid overwriting existing attributes


item.isUpdate = true
```

### 7:19 - Configure a query

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=439)

```swift
// Configure a query


let queryContext = CSUserQueryContext()
queryContext.fetchAttributes = ["title", "contentDescription"]
```

### 7:33 - Ranked results

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=453)

```swift
// Ranked results


queryContext.enableRankedResults = true
queryContext.maxRankedResultCount = 2
```

### 7:47 - Suggestions

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=467)

```swift
// Suggestions


queryContext.maxSuggestionCount = 4
```

### 7:55 - Filter queries

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=475)

```swift
// Filter queries


queryContext.filterQueries = ["contentTypeTree=\"public.image\""]
```

### 8:23 - Query for searchable items and suggestions

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=503)

```swift
// Query for searchable items and suggestions


let query = CSUserQuery(userQueryString: "windsurfing carmel", userQueryContext: queryContext)
for try await element in query.responses {
    switch(element) {
        case .item(let item):
            self.items.append(item)
            break
        case .suggestion(let suggestion):
            self.suggestions.append(suggestion)
            break
    }
}
```

### 8:40 - Suggestions

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=520)

```swift
// Suggestions


suggestion.localizedAttributedSuggestion
```

### 8:56 - Preparing for queries

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=536)

```swift
// Preparing for queries


CSUserQuery.prepare
CSUserQuery.prepareWithProtectionClasses
```

### 9:50 - Set the lastUsedDate

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=590)

```swift
// Set the lastUsedDate when the user interacts with the item


item.attributeSet.lastUsedDate = Date.now
item.isUpdate = true
```

### 10:00 - Interactions with items and suggestions from a query

[Jump to snippet](https://developer.apple.com/videos/play/wwdc2024/10131/?time=600)

```swift
// Interactions with items and suggestions from a query


query.userEngaged(item, visibleItems: visibleItems, interaction: CSUserQuery.UserInteractionKind.select)

query.userEngaged(suggestion, visibleSuggestions: visibleSuggestions, interaction: CSUserQuery.UserInteractionKind.select)
```

<!-- CODEX_ANALYSIS_START -->
## Codex Analysis

## Purpose and Audience

This video teaches Apple-platform app developers how to use Core Spotlight to build private, on-device semantic search inside their apps and in Spotlight. It targets apps with user-created or app-owned content, such as journal entries, documents, notes, photos, videos, messages, records, or other persistent items that users expect to find later.

The core message is that Core Spotlight is no longer just exact keyword matching. With semantic search, users can search by meaning, using natural language that may not exactly match indexed text.

## Technologies and APIs

- `CoreSpotlight`: donates searchable app content into a private local index and queries it later.
- `CSSearchableItem`: represents one searchable app item with a stable `uniqueIdentifier`, optional `domainIdentifier`, and attributes.
- `CSSearchableAttributeSet` / `CSSearchableItemAttributeSet`: stores indexed metadata such as `title`, `textContent`, `contentType`, `contentURL`, `relatedUniqueIdentifier`, and `lastUsedDate`.
- `UniformTypeIdentifiers` / `UTType`: provides content typing, such as `UTType.text` or image/video content types.
- `CSSearchableIndex`: creates named indexes, indexes batches of items, fetches client state, and ends batches with a new client state.
- `item.isUpdate`: donates partial updates without overwriting existing indexed attributes.
- Core Spotlight delegate protocol and Core Spotlight Delegate Extension: supports reindexing all or specific items when Spotlight requests migration or recovery.
- `CSUserQueryContext`: configures search behavior, fetched attributes, ranked results, suggestions, and filter queries.
- `CSUserQuery`: runs user queries and streams async item and suggestion responses.
- `CSSuggestion`: provides localized attributed suggestions for search completion UI.
- `CSUserQuery.prepare` and `prepareWithProtectionClasses`: preloads resources needed for semantic search.
- `query.userEngaged(...)`: donates engagement signals for ranked search improvement.

## Developer Experience Impact

Core Spotlight lets developers avoid building a full semantic search stack, query-understanding pipeline, ranking model, and local index from scratch. Apps can keep their own persistent store as the source of truth while donating lightweight searchable representations to Spotlight.

The new batch indexing, client state, and update APIs make large catalogs more practical. Developers can track what Spotlight has already received, avoid unnecessary re-donation, and reduce performance cost.

The delegate extension improves maintenance. Spotlight can launch the extension separately from the app to recover or migrate indexes under favorable device conditions, such as idle or sleeping states. The Xcode template and `mdutil` debugging path make this easier to adopt and test.

## User Experience or Product Impact

Semantic search lets users find content by intent instead of exact phrasing. In the journaling example, a query like “windsurfing carmel” can find relevant entries even if the exact words differ from the stored text.

The feature improves privacy because the index is entirely local and private to the app and user device. Other apps cannot inspect donated content.

Product teams can build richer search surfaces: top hits, autocomplete suggestions, filtered tabs, image-only results, media search, attachment search, and Spotlight entry points. Engagement and freshness signals allow results to become more personally relevant over time.

## Code Review and Adoption Guidance

Use stable `uniqueIdentifier` values stored in your app database so search results can reliably hydrate full app records. Treat Spotlight as a derived index, not the canonical store.

Set valid content types for every item. Use system-defined attributes where possible because semantic indexing depends on well-structured metadata. For text items, set `title` and `textContent`. For images and videos, set `contentURL` to an accessible file in the app sandbox.

Use batch indexing with client state for initial indexing, migrations, and incremental sync. Validate the last client state before donating. Use `isUpdate = true` when updating engagement or freshness metadata so existing attributes are not accidentally overwritten.

When querying, fetch only the attributes needed for the visible UI. Enable ranked results deliberately, cap the top-hit count, and sort returned batches with the rank comparator before display. Suggestions should be rendered from `localizedAttributedSuggestion` and, when selected, should replace the search text and trigger a new query.

Implement reindex-all and reindex-specific-item paths both in the running app and in the delegate extension. Always call the acknowledgment handler in extension callbacks to avoid blocking Spotlight.

## App Integration Ideas

- Journal or notes apps: index entries by title, body text, date, tags, location, and attachments.
- Photo or video apps: index media assets through `contentURL`, with related text captions or albums.
- Document apps: index files, extracted text, comments, and related attachments as separate searchable items.
- Productivity apps: search tasks, projects, people, conversations, and recent activity.
- Health, finance, or education apps: expose private local records through natural-language search while preserving on-device privacy.
- Search tabs: use `filterQueries` for scoped views such as images, videos, favorites, archived items, or specific content categories.
- Top Hits sections: use ranked results for the most likely matches, then show broader result lists below.
- Adaptive recency: update `lastUsedDate` when users view or interact with content.

## Risks and Migration Notes

Semantic search depends on machine learning models that may need to be downloaded and can be loaded or unloaded while the app runs. Call the prepare APIs shortly before the search UI appears to reduce first-query latency.

Index consistency is an app responsibility. Because the Spotlight index is local and private, apps must handle corruption recovery, migration, deleted records, and partial reindex requests.

Over-donation can hurt performance, especially for large catalogs. Use client state, batching, and incremental updates instead of reindexing everything repeatedly.

Search results should be treated as references back to canonical app data. The app should gracefully handle stale results, deleted records, inaccessible files, and failed hydration.

## Actionable Takeaways

- Model each user-searchable record as a `CSSearchableItem`.
- Store stable searchable item identifiers in persistent storage.
- Use correct `UTType` values and system attributes to improve semantic indexing.
- Donate text through `title` and `textContent`; donate media through sandbox-accessible `contentURL`.
- Use batch indexing, client state, and `isUpdate` for efficient indexing.
- Add a Core Spotlight Delegate Extension for migration and recovery.
- Build search UI with `CSUserQueryContext`, `CSUserQuery`, ranked results, suggestions, and filters.
- Sort ranked item responses before displaying them.
- Call `CSUserQuery.prepare` before showing search.
- Donate engagement signals with `lastUsedDate` and `query.userEngaged(...)` so ranking improves over time.
<!-- CODEX_ANALYSIS_END -->
