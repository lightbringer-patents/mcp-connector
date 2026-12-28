# Connector release and compatibility

Connector 4.31.0 was published on 3 December 2026 at 13:41:27 UTC. The [exact-version registry entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/4.31.0) and latest entry both returned active status, `isLatest: true`, and server metadata matching this release immediately after publication. Registry publication does not establish plugin directory publication.

Public discovery on 2026-12-03 returned service version 4.31.0, 51 tools (19 read-only and 32 write) and five prompts. This verifies anonymous discovery only; authenticated permissions, host acceptance and registry publication remain separate checks. Connector metadata tracks the released service version. Plugin versions are independent of the MCP service version.

## Service 4.36.0

Public discovery on 28 December 2026 confirmed version 4.36.0, 52 tools and five prompts. Authenticated acceptance checks are not yet recorded.

- **Record mentions.** `search_mentions` is a new read-only tool. It finds up to ten accessible records by title or reference for an @mention in a supported client. An empty query lists recent records. Each result is a link that `fetch` accepts as a record ID. After sign-in, clients that list MCP resources can also offer recent records. Agent working notes are left out of both.
- **Text edits.** `update_asset` accepts optional `textEdits` for innovations, invention disclosures, reports and PCT inventor additions. Each edit finds an exact passage in the fetched text and replaces it, so a small correction does not resend the full text. All edits in a call are saved or none. Send either the full text or `textEdits` for the same text, not both. Strategies take complete sections as before.
- **Reads with fewer options.** `fetch` returns the complete asset by default for case relationships, PCT inventor additions and prosecution rounds. For a report or a prosecution round, `include_attachments` without `include_asset` returns only the file list. For a draft or application text, `include_discussions` without `include_asset` returns only the discussions. An explicit `include_asset: true` still returns the complete asset.
- **Comments across paragraphs.** The `comment` tool describes that a quoted passage can run over several paragraphs of one section.
- **Credits used.** Agent workflow results can include `credits_used`, the credits charged for the run. The field is not returned to OpenAI clients until the updated definition is approved.
- **Portfolio view.** `show_patent_portfolio` is titled **Lightbringer** and declares an entry point that supported clients can open without a prompt. Its name and inputs are unchanged.
- **Census.** 52 tools, 20 read-only and 32 write. `search_mentions` is the only added tool, and no tool is removed.
- **Host review.** On ChatGPT, `search_mentions` becomes available only after its checks, and changed definitions may remain held. A host that holds the earlier `update_asset` definition cannot send `textEdits`; complete replacement text still works.
- Endpoint and OAuth configuration are unchanged.

## Service 4.35.0

Published on 17 December 2026 at 14:09:46 UTC. The [4.35.0 registry entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/4.35.0) and [latest entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/latest) both reported active status and `isLatest: true`. Both matched the complete merged `server.json`.

Public discovery on 17 December 2026 confirmed version 4.35.0, 51 tools and five prompts. Authenticated acceptance checks remain separate.

- New `invite_meeting_agent` and `cancel_meeting_agent_booking` tools; 51 tools, 19 read-only and 32 write.
- `fetch` and `get_attachment` read files attached to reports and prosecution rounds on request.
- `request_patent_preparation` shows a submission receipt in the invention capture component; results are unchanged.
- Completed agent workflows name the view for their result.
- Endpoint and OAuth configuration are unchanged.

## Service 4.34.0

Anonymous discovery and authenticated acceptance checks are not yet recorded.

- **Review comment tools retired.** `add_comment` and `reply_to_comment` are retired. A passage comment or a thread reply on a review goes through `comment` on the asset that `get_review` returns in `asset_id` with `include_asset_id: true`. A remark on the review as a whole goes through `add_discussion_comment`. A review without `asset_id` takes no passage comments or thread replies through the connection. A call to a retired tool from a client that holds an older tool list returns guidance that names the replacement and posts nothing.
- **Next steps view.** `show_next_steps` is a new tool with a view component. It presents the result of a completed Next steps agent workflow by its `task_id`, with an optional `prioritisation`, and returns `original_text`, the text version of the same result. It approves, completes and saves nothing.
- **Reply channel.** `request_patent_preparation` accepts optional `contact_channel` (`email`, `phone` or `meeting`), `meeting_start_time` and `meeting_timezone`. A meeting request books the selected free time with the Lightbringer team, and the result gives the booked time. Meeting details without the meeting channel, or with only one of the two, are refused and nothing is submitted. Calls without these inputs are unchanged, and the structured result is unchanged.
- **Invention capture component.** Where the connection can submit and the invention is not yet submitted, the submission action offers the available reply channels and free meeting times. The choice goes to the chat as the user's request.
- **Reviews.** `list_reviews`, `get_review` and `respond_to_review` can report the signed-in user's role in a review as `reader`, alongside `creator` and `participant`.
- **Server instructions.** The instructions explain that web or patent search services outside Lightbringer receive the query terms, which may reveal an unpublished invention, and that an independent search may duplicate work under way in an agent workflow. This replaces the earlier rule on invention terms.
- **Census.** Of the 49 tools in the full catalogue, 19 have `readOnlyHint: true` and 30 have `readOnlyHint: false`. The latter include `show_next_steps`, which requires only read consent. The available tools vary by connection.
- **Host review.** On ChatGPT the two retired tools disappear at once, `show_next_steps` becomes available only after its checks, and changed definitions may remain held. A host that holds the earlier `request_patent_preparation` definition cannot send a reply channel; the request is then made without one. A host that holds the earlier review definitions can receive the role `reader`, which those definitions do not describe.
- **Acceptance checks.** Before claiming acceptance, refresh each supported host and record which tools and definitions it offers. Comment on a review with `asset_id` through `comment`, and call a retired tool from a client that holds an older tool list to confirm the guidance and that nothing is posted. Open a completed Next steps result with `show_next_steps`, and repeat where the tool is held. With a synthetic invention, request preparation with each reply channel, including a meeting, from hosts holding the earlier and the updated definition. Read a review where the user is a reader.
- Endpoint and OAuth configuration are unchanged.

## Service 4.33.0

Anonymous discovery and authenticated acceptance checks are not yet recorded.

- **Steering a running conversation.** `ask_agent` sends a follow-up to a completed conversation or one that needs attention, and a message sent while the agent is working goes into that turn. If the turn ends as the message arrives, the call says to send it again.
- **Draft figures.** A complete draft asset from `fetch` includes its figures in print order. `get_attachment` reads one figure image by the asset id and figure id. A draft the caller may not read still withholds its figures.
- **Name lookup.** A prior-art search, and a new search inside a patentability assessment, looks up applicant and inventor names, and skips that lookup when the request says not to.
- **Compatibility start tool.** `start_journey` stays retired for every client, including clients that previously still saw it. No client sees it in `tools/list`. A call returns guidance to use `start_agent_workflow` and starts nothing.
- **Census.** Tool names do not change, apart from `start_journey` leaving every listing. Every client sees 50 tools, 19 read-only and 31 write.
- Endpoint and OAuth configuration are unchanged.

## Service 4.31.4

Anonymous discovery and authenticated acceptance checks are not yet recorded.

- **Compatibility start tool retired.** `start_journey` is retired for every client. No client sees it in `tools/list`, and a call to it returns guidance to use `start_agent_workflow`.
- **Census.** Every client sees 50 tools, 19 read-only and 31 write. Other tool names, titles and read/write labels do not change.
- Endpoint and OAuth configuration are unchanged.

## Service 4.31.3

Service 4.31.3 includes the change of service 4.31.2. Anonymous discovery and authenticated acceptance checks are not yet recorded.

- **Compatibility start tool.** `tools/list` offers `start_journey` only to OpenAI clients, with its earlier definition unchanged. A client that holds that definition can still call it, with the same inputs and result. Other clients start agent workflows with `start_agent_workflow`.
- **Agent questions go to the user.** The descriptions of the agent conversation tools say that the agent's questions are for the user, and that `answer_agent` sends only answers that the user gave or approved. `start_agent_workflow` takes the inputs that the user gave or approved for the request. `next_step` gives the state of the conversation in words. Other tool descriptions now describe what each tool does and returns.
- **Completed-run results.** The result of a completed agent workflow states whether it saved a report, which report the report view can show, and the label for a text version.
- **Inventor names (4.31.2).** `update_asset` no longer advertises a pattern for disclosure inventor names that JSON Schema cannot carry. The service still rejects control and format characters, and the inputs it accepts do not change.
- **Census.** Tool names, titles and read/write labels do not change, apart from `start_journey`. Other clients see 50 tools, 19 read-only and 31 write; OpenAI clients also see `start_journey`, 51 tools in all.
- Endpoint and OAuth configuration are unchanged.

## Service 4.31.1

Anonymous discovery on 2026-12-04 returned service version 4.31.1, 51 tools (19 read-only and 32 write) and five prompts, matching the census in the README. Authenticated acceptance checks are not yet recorded.

- **Compatibility start tool.** `start_journey` returns to the earlier definition that ChatGPT clients hold. It starts `next-steps`, `prior-art-search` or `patentability-assessment`, selected with `journey`, and accepts optional `writable_ids`: up to ten documents or reports that the conversation may change. A read-only connection that sends `writable_ids` is refused, and nothing starts. Its result still gives `journey: { journey_id, outcome }`. `what-to-patent` and `invention-capture` start only through `start_agent_workflow`, which is unchanged.
- **Census.** Tool names and read/write labels do not change: 51 tools, 19 read-only and 32 write.
- Endpoint and OAuth configuration are unchanged.

## Service 4.31.0

Anonymous discovery on 2026-12-03 matched the census in the README. Authenticated acceptance checks are not yet recorded.

- **Compatibility start tool.** `start_journey` is advertised again, with its earlier definition, for clients that hold it. It starts `next-steps`, `prior-art-search`, `patentability-assessment` or `what-to-patent`, selected with `journey`, and its result gives `journey: { journey_id, outcome }`. `start_agent_workflow` is unchanged and is the only tool that starts `invention-capture`. The census counts both: 51 tools.
- **Reports.** `create_asset` adds a `report` variant that saves a draft report from a title and titled Markdown sections. `update_asset` adds a `report` variant that changes the title, replaces only the supplied sections and section titles, adds sections and removes sections at the fetched revision. Only the report's creator, or a role that manages every report, can change it. A Markdown image is not stored and is reported as dropped. Both tools return a report receipt for these variants. The other variants are unchanged.
- **Report editability.** In `fetch` with `include_asset: true`, a report asset's `editable` is now true where the caller can change its text, and false otherwise. Prosecution reports stay read-only.
- **Application timelines.** `fetch` reads `document:<id>#application_timeline` as read-only content: the application's stages, current activity, events, recorded deadlines and the actions owned by the signed-in user. The timeline is read complete or the read fails; it takes no other `fetch` options.
- **Prosecution rounds.** A prosecution round asset can include `letterHeader`, the details printed above the response letter.
- **Credits.** Where the service reports them, `get_credits` adds `held`, the credits that running work has reserved, and `available`, the credits left for new paid work. Paid work that `available` does not cover is refused even when the balance is above zero. The fields are not returned to OpenAI clients until the updated definition is approved. When running work holds the remaining credits, a refused action says so and is not retried at once. Innovation feedback states that each analysis costs credits, charged by model usage.
- **Reviews.** `list_reviews` accepts optional `document_id` to list only the reviews for one application, including reviews linked to its case. `add_comment` and `reply_to_comment` are described as deprecated compatibility interfaces; the replacement is `comment` on the asset that `get_review` returns in `asset_id`. Reviews without `asset_id` still take comments through these tools.
- **Agent workflows.** The `start_agent_workflow` description is shorter. The inputs that each agent workflow uses, and which are required, are described in the `inputs` schema. The available agent workflows do not change.
- **Host review.** On ChatGPT, changed definitions may remain held, so hosts can expose different combinations. A host that holds the earlier `create_asset` or `update_asset` definition cannot send the `report` variants. A host that holds the earlier `fetch` definition can receive a report asset with `editable: true` and a prosecution round with `letterHeader`, which that definition does not describe.
- **Acceptance checks.** Before claiming acceptance, refresh each supported host and record which updated definitions it offers. With a synthetic workspace, create and update a draft report, read it back and confirm `editable`. Read an application timeline and a prosecution round with a letter header, from hosts holding the earlier and the updated `fetch` definitions. List reviews with and without `document_id`. Read credits from an OpenAI and a non-OpenAI client. Comment on a review with and without `asset_id`.
- Endpoint and OAuth configuration are unchanged.

## Service 4.30.0

Not yet verified against the deployed service. Record the discovery date, tool count and acceptance results here when the release is checked.

- **Start tool renamed.** `start_agent_workflow` replaces `start_journey`. It starts the agent workflows `next-steps`, `prior-art-search`, `patentability-assessment`, `what-to-patent` and, newly advertised, `invention-capture`, with the same `inputs`. The argument that selects the agent workflow is `workflow`, in place of `journey`. Because the invention-capture agent workflow changes records that the user names, `start_agent_workflow` advertises optional `writable_ids`; a read-only connection that sends it is refused and nothing starts. The annotations do not change. There is no alias.
- **Retired name.** A call to `start_journey` from a client that holds an older tool list starts nothing. It returns guidance to call `start_agent_workflow`. The guidance of the retired `list_journeys` tool also names `start_agent_workflow`.
- **Output field renamed.** `start_agent_workflow`, `get_task_status`, `list_tasks`, `answer_agent`, `ask_agent` and `cancel_task` return `agent_workflow: { workflow, outcome }` in place of `journey: { journey_id, outcome }`. The `outcome` contents do not change. Results of automated feedback tasks do not have this field and do not change.
- **Terms.** Tool titles, tool descriptions and server instructions say "agent workflow". The plugin skill `journeys` becomes `agent-workflows`. Update the plugin package to get the skill that calls `start_agent_workflow` and reads `agent_workflow.outcome`. An earlier package calls `start_journey` and receives the guidance above.
- **Invention capture.** The `invention-capture` agent workflow guides detailed capture of an invention disclosure, with the inputs `material`, `goal`, `sourceInnovations` and `confirmedContext` alongside the existing ones. Direct authoring through `get_innovation_template` and `create_asset` remains available.
- **Prior-art search and patentability.** The prior-art search no longer asks the user to agree before it searches. Starting it is the user's agreement to the search and its credits. A patentability assessment can also run a new prior-art search that the user chooses during the run; that search uses credits and saves its own report. A search sends key technical terms to external patent search, and the names of the applicant and the inventors only to Lightbringer's web search, not to the patent search providers.
- **Runs paused for credits.** A run that waits for credits keeps the status `needs_attention`. For clients that receive `next_step`, it says whether the run continues by itself when credits are added or other work finishes, or needs a message through `ask_agent`. `cancel_task` can now also stop a run paused until the organisation has credits.
- **Connection profile.** `get_connection_profile` is a new read-only tool with no input. It returns an opaque profile ID that stays the same for a user in one organisation, with the organisation name and the user's name and email when available. Hosts such as ChatGPT use it to label a connection and recognise it after a reconnect. The tool count becomes 50 (19 read-only and 31 write).
- **Review assets.** `get_review` accepts optional `include_asset_id`. With write consent it then returns `asset_id`, the reference that `fetch` reads the document under review by, and for a PCT inventor review `inventor_additions_asset_id`. Calls without it return the earlier result shape.
- **Prosecution rounds.** `fetch` with `include_asset: true` reads a prosecution round as `document:<id>#prosecution_round:<roundId>`, a read-only asset with its client report, letter, application text and round report. `comment`, `update_comment_thread` and `delete_comment` accept a round as a target, and `include_discussions` returns its threads. `list_reviews`, `get_review` and `respond_to_review` name a prosecution review's round as `review.asset`.
- **Clarity questions.** `fetch` accepts optional `include_clarity_questions` with `include_asset: true` and then returns the questions the clarity review left for the inventor of an invention disclosure, with whether each is resolved. Open questions do not affect `submissionReadiness`.
- **Contact phone.** `request_patent_preparation` accepts optional `check_contact_phone` and `phone_number`. A supplied number is saved to the submitter's profile when no valid number is already stored. Calls without these inputs are unchanged.
- **Disclosure lengths.** Invention disclosure definitions accept longer sections, matching the limits that `get_innovation_template` publishes: up to 10,000 characters for the problem and invention descriptions, the prior-art summary and its shortcomings, and up to 20,000 for further details.
- **Descriptions.** `update_asset` explains that recording an innovation's decision as `keepConfidential` withholds it from assistants and ends edits through MCP. `whoami` states that its member roster and count cover other organisation members, not the signed-in user.
- **Server instructions.** The instructions tell the assistant not to put invention terms into web or patent searches or fetches outside Lightbringer tools, and not to search prior art for an invention while an agent workflow runs for it. While the organisation still has the placeholder name given at sign-up and the user can update company context, they ask the assistant to ask once for the company name.
- **Next steps component.** When a Next steps result contains bullet lists, `show_next_steps` refuses a prioritisation that gives item IDs alone and asks for source and title on every entry; nothing is displayed until then.
- **Google Antigravity.** Google Antigravity is asked to sign in when it first connects, before it lists the tools. Anonymous discovery for other hosts is unchanged.
- **Host review.** A host offers a new tool only after the host reviews it. On ChatGPT a removed tool disappears at once, so `start_journey` is not available and `start_agent_workflow` and `get_connection_profile` become available only after review. Until then, a ChatGPT user cannot start an agent workflow. Agent conversations that started earlier continue. Changed definitions may remain held, so hosts can expose different combinations. A host that holds the earlier output schemas of the six tools can reject results that give `agent_workflow`.
- **Acceptance checks.** Before claiming acceptance, refresh each supported host and record which tools and definitions it offers. Start each agent workflow with `start_agent_workflow` on read-only and read/write connections, follow it to an outcome, and read `agent_workflow` in the result of each of the six tools. Call `start_journey` from a client that holds an older tool list, and confirm the guidance and that nothing starts. Run a prior-art search and confirm that it does not ask for agreement before it searches, and that it uses credits. Read a prosecution round and comment on its client report, fetch clarity questions, and read a review with `include_asset_id`. Request preparation with a missing contact phone. Reconnect ChatGPT and confirm that the connection keeps its profile. Sign in from Google Antigravity.
- Endpoint and OAuth configuration are unchanged.

## Service 4.29.1

- The live `create_asset` schema advertises `strategy`, `innovation` and `invention_disclosure`. Lightweight ideas use the innovation schema. Direct disclosures use `get_innovation_template` and the invention-disclosure variant.
- `get_innovation_template` is titled **Read Lightbringer invention disclosure guide**. Its compatible tool name remains unchanged; its guide is for disclosures, not ordinary idea saves.
- The live journey choices are `next-steps`, `prior-art-search`, `patentability-assessment` and `what-to-patent`. Invention capture is not advertised in this version, so disclosure capture uses the direct route. Skills may recommend a guided capture journey only when a connection advertises it.
- The README census and annotation lists match public discovery. `show_invention_capture` is non-read-only. `get_connection_profile` is not advertised and is omitted from the census. `get_review` does not advertise `include_asset_id`; review-asset documentation remains separate pending work.
- Connector metadata 4.29.1 is prepared, not published. On 2026-11-30 the registry's latest entry still reported active version 4.29.0, published on 2026-11-26 at 17:26:31 UTC. Host tool approval and plugin publication remain independent.

## Service 4.29.0

Not yet verified against the deployed service. Record the discovery date, tool count and acceptance results here when the release is checked.

- **Earlier invention disclosure tools retired.** `list_innovations`, `get_innovation`, `register_innovation` and `update_innovation` are removed from the catalogue. Their replacements address the same invention disclosures: `search` with `category: "innovation"` (and `category: "application"` for submitted disclosures), `fetch` with `include_asset: true`, and `create_asset` or `update_asset` with `type: invention_disclosure`. A call from a client that still holds an older tool list returns guidance that names the replacement, and reads and writes nothing. Server instructions and the `request-patent-preparation` prompt name the replacements.
- **Saved reports.** `show_report` is a new read-only tool with a report view component. It presents a saved report by its `report:<id>` from `search`, `fetch` or a completed run, and returns the complete saved text and the report link. Sections start open or collapsed as the saved report sets them. A completed run that saved a report names it in the result text of `get_task_status`; its structured result is unchanged. Where the view is not available, the assistant gives the text version with a line that says so.
- **Journeys.** `start_journey` names a further run, a comparison of which inventions to consider protecting, with the inputs `inventions` and `businessContext`. `start_journey` no longer advertises `writable_ids`; a client that holds the earlier definition and sends it starts the same run with no records attached, and the agent asks for access during the run. The description now states what the tool does and what each run delivers. Guidance on giving inputs, following the task and answering questions is in the server instructions and the journeys skill.
- **Record comments.** `comment`, `update_comment_thread` and `delete_comment` accept a Strategy as a target. A drawing of an invention disclosure, or of a PCT application's inventor additions, takes one thread of its own through the new optional `illustration_id`. `fetch` with `include_discussions` returns these threads. Calls with the earlier arguments are unchanged.
- **PCT inventor additions.** `fetch` with `include_asset: true` reads `document:<id>#inventor_additions`. `update_asset` adds an `inventor_additions` variant that replaces the text at the fetched revision and changes or removes drawings. `request_upload_url` accepts that asset ID as an illustration destination. The other variants are unchanged.
- **Report assets.** Section entries of a report asset returned by `fetch` can carry `initiallyCollapsed`. A host that holds the earlier `fetch` definition can receive this field.
- **Patent tools.** The descriptions of `import_patent` and `refresh_patent_family` are shortened. Inputs, results and behavior are unchanged.
- **Review inbox component.** The first tab is labelled Prioritised. Review selection and status requests are unchanged.
- **Host review.** On ChatGPT the four retired tools disappear at once, `show_report` becomes available only after its checks, and changed definitions may remain held, so hosts can expose different combinations. Skills select operations from the tools and fields a connection advertises. Where a replacement write is not advertised, a disclosure stays in the conversation as pending registration. Where `show_report` is not advertised, a saved report is given as text with its link.
- **Acceptance checks.** Before claiming acceptance, refresh each supported host and record which tools and updated definitions it offers. With a synthetic workspace, register, read and update a disclosure through the asset tools, and call a retired tool from a client that holds an older list to confirm the guidance and that nothing is written. Run a prior-art search to a saved report and open it with `show_report`; repeat where the tool is held and on a read-only connection. Start a run with `writable_ids` from a client that holds the earlier definition. Fetch a report asset whose sections start collapsed from a host that holds the earlier `fetch` definition. Comment on a Strategy and on a drawing, and read the threads back.
- Endpoint and OAuth configuration are unchanged.

## Service 4.28.0

Not yet verified against the deployed service. Record the discovery date, tool count and acceptance results here when the release is checked.

- **Earlier invention disclosure tools.** `list_innovations`, `get_innovation`, `register_innovation` and `update_innovation` are described as deprecated compatibility interfaces. They stay available for existing clients and address the same invention disclosures as their replacements: `search` with `category: "innovation"`, `fetch` with `include_asset: true`, and `create_asset` or `update_asset` with `type: invention_disclosure`. Server instructions prefer the replacements where advertised and keep the earlier tools as fallbacks. No tool is removed.
- **Identifiers.** `get_innovation`, `update_innovation`, `request_patent_preparation`, `show_invention_capture`, `start_innovation_feedback`, `list_tasks`, the documents of `invite_members` and the destinations of `request_upload_url` accept an invention disclosure as `document:<id>`, as `search` returns it, or as its bare ID. Bare IDs continue to work.
- **Suggested drawings.** `fetch` accepts optional `include_illustration_suggestions` with `include_asset: true` and then returns the drawings an invention disclosure suggests preparing as read-only `illustrationSuggestions`. Calls without it return the earlier asset shape.
- **Contributors.** `update_asset` states that an innovation's `contributors` is the complete desired list of display names. Names omitted from an update are removed. Contributors are credit only: they grant no access, send no invitation and are not inventor or assignment data.
- **Journeys.** `start_journey` names two more journeys, a prior-art search and a preliminary patentability assessment for one invention, with the inputs `invention`, `searchScope` and `assessmentScope`. A prior-art search uses Lightbringer credits and starts only after the user agrees. Optional `writable_ids` names up to ten documents or reports that the conversation may change; a read-only connection that sends it is refused and nothing is started. `start_journey`, `answer_agent` and `ask_agent` advertise `openWorldHint: true`, because a journey can send key technical terms and the applicant's and inventors' names to external patent and web search.
- **Patent imports.** `import_patent` results add `creditsCharged`: the credits that request charged, or 0 when the import was free or returned an existing record.
- **Files.** `request_upload_url` instructions name the upload host, so a user whose host restricts outbound requests can allow it and ask again. Upload and download links can use a Lightbringer file domain; links issued earlier continue to work.
- **Server instructions.** The instructions open with what the tools work with and when they apply, for clients that load tool definitions on demand.
- **Host review.** New tools become available in each host only after its checks, and changed definitions may remain held, so hosts can expose different combinations. A held `start_journey` keeps naming only its earlier journey, and the journeys skill starts only journeys the description names. A held identifier definition accepts only the bare ID, so skills send `document:<id>` only where the advertised schema accepts it. A host holding the earlier `import_patent` definition receives results that include `creditsCharged`.
- **Acceptance checks.** Before claiming acceptance, refresh each supported host and record which updated definitions it offers. With a synthetic workspace, register, read and update a disclosure through both the asset tools and the earlier tools, using bare and prefixed identifiers where advertised. Read suggested drawings. Run both new journeys on read-only and read/write connections, including the credit agreement and a refused `writable_ids`. Import a publication and check the reported credits from hosts holding the earlier and the updated definitions. Upload a file and confirm stored images display in the invention capture component.
- Endpoint and OAuth configuration are unchanged.

## Service 4.27.0

Not yet verified against the deployed service. Record the discovery date, tool count and acceptance results here when the release is checked.

- **Innovation and disclosure assets.** `create_asset`, `update_asset` and `delete_asset` add `innovation` and `invention_disclosure` variants. `update_asset` also edits a case's related innovations through a `document:<id>#case` reference and archives or restores records as a separate change; `delete_asset` also removes a supporting attachment. The Strategy and vault variants are unchanged. `fetch` with `include_asset: true` returns innovation, disclosure, draft, report and case relationship state, with optional `include_insights_and_illustrations`, `include_attachments`, `include_inventors` and `include_discussions`.
- **Linked disclosures.** `register_innovation` accepts optional `sourceInnovations`, and `sourceIdeas` as its earlier name; supply one or the other. The `create_asset` disclosure variant accepts a definition together with `sourceInnovations`, which links the saved innovations and carries over their supporting files and drawings. Calls without source references are unchanged.
- **Supporting files.** `request_upload_url` adds a `document` destination for supporting files on an innovation or draft invention disclosure, and `get_attachment` reads an original file by its attachment ID. Illustration and vault uploads are unchanged.
- **Record comments.** `comment`, `update_comment_thread` and `delete_comment` start, reply to, resolve, reopen and delete comment threads on invention disclosures, patent drafts and commentable reports. `get_innovation` and `fetch` accept `include_discussions`. Review comments continue to use the review tools. Server instructions ask for approval of outgoing comments and a thread check after an uncertain result.
- **Journeys.** `start_journey` names each journey it can start, with its inputs, in its own description, and accepts only those journeys and inputs. `list_journeys` is retired; a call from a client holding an older tool list returns guidance to use `start_journey`. `ask_agent` is available on read-only connections for journey conversations.
- **Tasks.** `list_tasks` accepts optional `include_conversations`, which defaults to false; without it the listing returns feedback tasks as before. When a start or follow-up returns an unexpected response, the result explains that the work possibly started and asks the client to check before starting it again.
- **Invention capture component.** `review_digest` accepts `optional_suggestions`, or `optional_ideas` as its earlier name, but not both.
- **Host review.** New tools become available in each host only after its checks, and changed definitions may remain held, so hosts can expose different combinations. On ChatGPT a removed tool disappears immediately, while a held `start_journey` keeps its earlier description; the journeys skill starts no journey when `start_journey` names none. Skills use linked registration only when a definition advertising the source field is available.
- **Acceptance checks.** Before claiming acceptance, refresh each supported host and record which new and updated definitions it offers. With a synthetic workspace, register a disclosure linked to a saved innovation through each advertised path and read it back; add, reply to, resolve and delete a comment on a synthetic disclosure; upload, read and delete a supporting file. Confirm that feedback-task listing, Strategy and vault paths and the invention capture component still work with the earlier definitions.
- Endpoint and OAuth configuration are unchanged.

## Service 4.26.0

Not yet verified against the deployed service. Record the discovery date, tool count and acceptance results here when the release is checked.

- **Journeys.** `list_journeys`, `start_journey`, `answer_agent`, `cancel_task` and `ask_agent` become part of the regular catalogue. Journeys can be listed, started, answered and cancelled with read consent; on a read-only connection the journey's agent does not save. `ask_agent` requires write consent and continues a completed journey conversation, or one that needs attention.
- **Task status.** `get_task_status` accepts an optional `wait_seconds` on every connection and returns agent conversations as well as feedback tasks. Feedback-task calls and results are unchanged: a feedback task returns at once. Conversation results can include `next_step`.
- **MCP tasks.** On protocol version 2026-07-28, a client that declares the Tasks extension can receive an MCP task for a running journey turn and follow it with `tasks/get`, or stop it with `tasks/cancel`. Other clients receive the conversation task as before.
- **Vault file deletion.** `delete_asset` adds a `vault_file` input variant that permanently deletes one vault file by the `vault_file:<id>` reference returned by `search` or `fetch`. It requires write consent and the caller's existing vault permissions; folders cannot be deleted through this variant. A vault result returns the deleted file's name and folder. The Strategy variant's inputs, results and behavior are unchanged. A not-found answer means the file may already have been deleted or is not accessible; an unknown outcome asks the client to search the vault before retrying or reporting a failure.
- **Portfolio component.** `show_patent_portfolio` describes groups as patent families and records as applications. For an application in prosecution, a record can include the current prosecution step, who it awaits, the office action date and the open response deadline recorded in Lightbringer.
- **Components and instructions.** The invention-capture component loads stored artwork only from Lightbringer's own storage. Buttons in the review inbox, invention capture and report components send requests that name the selected record IDs. Server instructions place the essential service rules first. Tool results contain only the fields their advertised output schemas define.
- **Host review.** New tools become available in each host only after its checks, and changed definitions may remain held, so hosts can expose different combinations. The journeys skill starts a journey only when the connection also offers `answer_agent` and a `get_task_status` that accepts `wait_seconds`. That guard is a skill change and needs a package update; package publication remains separate from tool review.
- **Acceptance checks.** Before claiming acceptance, refresh each supported host and verify which journey tools and updated definitions it offers. Run a synthetic journey through questions, an outcome and cancellation on read-only and read/write connections. Delete a synthetic vault file and confirm through `search` that it is gone. Confirm that existing feedback-task, Strategy-deletion and portfolio paths still work with the earlier definitions.
- Endpoint and OAuth configuration are unchanged.

## Service 4.25.0 catch-up

- Connector metadata 4.25.0 reconciled #27 and #28 and was published on 13 November 2026 at 17:39:23 UTC. The [exact-version registry entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/4.25.0), rechecked on 30 November 2026, confirms that publication and active status; it is no longer the latest version. Host approval remains separate.
- Include `show_patent_portfolio` and `show_invention_capture`, illustration/vault uploads, optional illustration readback and collaborator invitations. Preserve existing tool names and compatibility inputs.
- Components, new schemas and package versions are reviewed independently by each host. If presentation is unavailable or held, retain concise text and platform continuations; do not assume package publication unlocks tools.
- The combined plugin candidates are portable 5.6.1 and Claude 1.9.1. Their eleven skills include restored patent-review guidance and conditional journeys. Journey tools and the vault-deletion input are not part of the normal 4.25.0 catalogue.
- Anonymous discovery and local validation do not establish authenticated write acceptance, directory approval or registry publication. Endpoint and OAuth configuration are unchanged.

## Service 4.23.0 compatibility

- `request_upload_url` and `register_upload` support images in draft innovations' Illustrations sections and supported files in vault folders. Transfer requires host access to original bytes and HTTP PUT; registration confirms the save and is repeatable for the same upload ID.
- `get_innovation` optionally accepts `include_illustrations`. Calls omitting it retain the earlier response shape. Skills must check this input independently of upload-tool availability.
- `search` adds the `vault` category for filename/path matching. `fetch` accepts `vault_file:<id>` for file details, a temporary download link and supported inline text. Vault reads currently need write consent and vault access.
- Connector metadata is prepared for service 4.23.0. This entry does not establish registry publication, host approval or authenticated upload acceptance. Endpoint and OAuth configuration are unchanged.
- Refresh each host's tool definitions independently of plugin publication. Exercise file transfer, confirmed registration, readback, read-only access, missing/held tools and unsupported-host continuations before claiming acceptance. The prepared portable 5.4.3 / Claude 1.7.3 skills describe these workflows using advertised capabilities.

## Service 4.23.0 metadata alignment

Public initialization on 2026-11-09 returned `serverInfo.version: 4.23.0`, matching the candidate metadata. This verified anonymous initialization only, not authenticated host acceptance or registry publication of this metadata. The endpoint and OAuth configuration were unchanged.

## Service 4.22.0 compatibility

- Tool titles are reworded to describe each action in Lightbringer, and tools advertise short in-progress and completed status messages for hosts that display them. Tool names, inputs, effects and permissions are unchanged; annotation hints other than titles are unchanged.
- `list_tasks`, `get_task_status` and `delete_task` descriptions are clarified: listings are ordered newest first, and `get_task_status` accepts a `task_id` from `start_innovation_feedback` or `list_tasks`. The feedback task contract, 30-day retention and deletion behavior are unchanged. The `get_task_status` output schema adds an optional `type` field that feedback task results do not include. A task response in an unexpected shape is reported as an error instead of being passed on.
- When Lightbringer does not accept a connection's access, tools ask the user to reconnect and authenticate again.
- The endpoint and OAuth configuration are unchanged. This release does not require a plugin package update; the existing skills remain compatible with both the previous and the updated tool definitions.

## Service 4.21.1 compatibility

- `list_trade_secrets` lists accessible register index rows without entry content, subject to its scope and organisation settings.
- `get_review` exposes validation-country information; `set_validation_countries` replaces the selection on an eligible open review and returns earlier approvals to pending. Approval remains a separate action.
- Innovation section updates can return dropped-content and detached-discussion receipts. Clients must inspect these even when a section was applied.
- `send_developer_feedback` supports problem-focused reports of unresolved customer needs with explicit approval of the exact report and recipient. Delivery does not request professional services or promise a response.
- Portable 5.4.0 and Claude 1.7.0 combine setup, navigation, preliminary novelty exploration, trade secret guidance and shared unresolved-needs guidance in nine skills. Connected review tools remain available; the standalone review skill is removed.

Connector metadata 4.21.1 was published on 2026-10-29 at 16:23:18 UTC. The [exact-version entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/4.21.1) and [latest entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/latest) both returned active status and `isLatest: true`; their complete metadata matched the merged `server.json`. Registry publication is separate from host-directory approval.

## Service 4.18.3 compatibility

Authenticated acceptance passed in a connected Codex session on 2026-10-22.
Separate shared-asset and compatibility-interface cases each created a synthetic
draft containing normal paragraphs, multiline Markdown and Unicode, read back
the exact section content, and applied revision-checked updates. Both rejected
a stale revision with 409 without changing the saved state. Both disposable
records were deleted and subsequent reads returned 404. No Strategy was
published and no patent service was requested. This verifies these calls in that
session; Claude execution, package installation and publication remain separate.

- Express the populated-section requirement for `create_asset` and `create_strategy` as a whole-string pattern that remains equivalent under standard JSON Schema validation. Paragraphs, multiline Markdown and Unicode text remain valid; blank sections remain invalid. The content limit and saved text are unchanged.
- Keep both creation interfaces, their permissions and their results. No endpoint or OAuth changes are required.
- Before publication, refresh the host's tool definitions and verify creation with populated multiline sections through each supported host. A successful tool scan alone does not establish successful execution. A rejected request must not be retried through the other creation interface as a workaround.
- This compatible tool-schema update does not itself require a plugin package version bump. The prepared portable 5.3.0 and Claude 1.6.0 skill updates remain separate releases.

## Service 4.18.1 compatibility

- `create_asset`, `update_asset` and `delete_asset` support Strategies alongside the existing Strategy tools. Writes require write consent and the applicable record permissions. Both interfaces address the same records; publication remains a separate explicit action.
- `search` supports Strategy discovery. When advertised, `fetch` with `include_asset: true` returns complete structured Strategy state and its revision. Ordinary fetch responses preserve their existing content shape; asset edits require the complete opt-in state.
- The five superseded Strategy CRUD and discovery tools remain available for compatibility. `get_strategy_template` and `set_strategy_publication` remain supported. Select a usable interface before writing; errors and uncertain outcomes do not authorise replaying the write through another interface.
- Portable 5.3.0 and Claude 1.6.0 are prepared separately with capability-aware guidance. Tool review, authenticated host checks and package publication are independent outcomes. The endpoint and OAuth configuration are unchanged.

## Service 4.17.0 compatibility

- `search_public_patents` preserves results whose reported assignee is unknown, represented as `null`; clients must not treat that as a confirmed absence of an owner.
- `fetch` clarifies that selected sections remain incomplete while `retrieval.has_more` is true. Pass `retrieval.next_cursor` as `cursor` with the same `id` and `include`, and continue until the final page reports `has_more: false`.
- The public catalog still contains 33 tools and five prompts. The endpoint and OAuth configuration are unchanged; plugin package versions remain independent.

## Service 4.15.0 compatibility

- `get_company_context` and `get_company_context_template` use read consent. `update_company_context` requires write consent and moderator rights, accepts selected fields with the latest revision, and rejects stale revisions without changes. Notes replace the complete shared text; omitted fields remain unchanged and empty strings clear fields. Legal applicant-name updates do not rename established workspaces.
- `fetch` supports outline discovery and selected claims, description and abstract reads. Filtered pages provide source/revision attribution and completion information; continue with the same ID and selection until `has_more` is false. Stale cursors require restarting. Omitting options preserves the legacy full-content contract and available family metadata.
- Startup guidance distinguishes account identity from a shared company brief and describes focused reads. Transport, endpoint and OAuth configuration are unchanged.
- Portable 5.2.0 and Claude 1.5.0 are prepared separately with the company-context skill and focused-read guidance. Their review and publication status must be checked in the relevant host; live server tools do not establish skill installation.

## Service 4.14.0 compatibility

- General service instructions are available before sign-in. Clients can recover current identity and activity through tools after authorization; startup snapshots are optional. `whoami` supports optional organisation country, state and website, and an optional bounded member roster under read consent.
- Review schemas distinguish Strategy, report and document targets. `list_reviews` covers participant and creator reviews; `respond_to_review` accepts an optional message of up to 2,000 characters.
- `send_developer_feedback` requires write consent and explicit approval of the report fields and recipient disclosure. Reports contain only approved text, category and optional tool name, without automatic account or client metadata.
- Preparation, review-notification and developer-feedback tools advertise `openWorldHint: true`, alongside the three portfolio tools that use external patent sources. The README lists the complete annotation sets.
- MCP prompts are optional task starters. Startup instructions, individual tool contracts, live capture guides and installed skills have distinct roles; prompt titles make capture-and-save intent explicit.

## Branches and releases

- Start changes from `dev` and open development pull requests into `dev`.
  Leave the service version and connector icons unchanged during development.
- Cut a `release/service-*` branch from the chosen `dev` commit. Verify the
  service version and public interface before merging a release into `main`.
  Only release branches in this repository can target `main`.
- Both branches require a pull request, a passing `validate` check, resolved
  discussions and a merge commit. Peer approval is optional for `dev`.
  A pull request into `main` requires approval from another reviewer.
- After each release, create a `sync/main-*` branch from current `dev`, merge
  `main` into it and open a pull request back to `dev`. Preserve the released
  version and icons along with later development changes.

Both branches are public. Run `python3 -I .github/validate.py` from the
repository root to check metadata, icon files and README tool counts offline.
Live compatibility checks and registry publication remain separate steps.

## Package and registry publication

1. **Verify compatibility:** confirm the public tools, prompts, OAuth metadata and supported workflows against the acceptance checks below. Use a dedicated test account and synthetic material for authenticated checks, and record what was actually tested.
2. **Prepare the workflow packages:** keep the complete `skills/` trees identical between the portable and Claude packages. Follow the [distribution guide](https://github.com/lightbringer-patents/agent-plugin/blob/main/DISTRIBUTION.md) for package validation, host submission and installation checks.
3. **Check connector metadata:** ensure `server.json` and the README describe the verified public interface, and that `version` equals the `serverInfo.version` returned by the service on `initialize`.
4. **Publish and verify each channel:** publish the connector metadata to the MCP registry and verify the resulting entry. Complete each host's separate submission and publication flow for the plugin packages. Never infer publication or host approval from a GitHub merge.

Connector metadata 4.18.3 was published on 2026-10-22 at 08:42:47 UTC after the production version and authenticated Strategy checks. Both the [exact-version entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/4.18.3) and the [latest entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/latest) returned version 4.18.3 with active status and `isLatest: true`; their server metadata matched the merged `server.json`. This confirms MCP registry publication; host-directory publication remains separate.

Connector metadata 4.17.0 was published on 2026-10-16 at 10:49:07 UTC after a production version check. Both the [exact-version entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/4.17.0) and the [latest entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/latest) returned version 4.17.0 with active status and `isLatest: true`; their complete server metadata matched the merged `server.json`. This confirms MCP registry publication; host-directory publication remains separate.

Connector metadata 4.15.0 was published on 2026-10-09 at 12:42:58 UTC after a production version check. Both the [exact-version entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/4.15.0) and the [latest entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/latest) returned version 4.15.0 with active status and `isLatest: true`; their complete server metadata matched the merged `server.json`. This confirms MCP registry publication; host-directory publication remains separate.

Connector metadata 4.14.0 was published on 2026-10-06 at 19:39:48 UTC after a production version check. Both the [exact-version entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/4.14.0) and the [latest entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/latest) returned version 4.14.0 with active status and `isLatest: true`; their complete server metadata matched the merged `server.json`. This confirms MCP registry publication; host-directory publication remains separate.

Connector metadata 4.13.1 was published on 2026-10-01 after registry validation and a production version check. On that date, the [latest registry entry](https://registry.modelcontextprotocol.io/v0.1/servers/com.lightbringer%2Fconnector/versions/latest) independently returned version 4.13.1 with active status and `isLatest: true`; its server metadata matched the 4.13.1 release. The registry recorded publication at 15:15:21 UTC. A concurrent exact-version read timed out; the successful latest-entry read confirmed publication, so no repeat publication was needed.

Before 4.13.1, version 4.11.0 was published on 2026-09-29. Registry publication is separate from plugin host approval and publication.

## Portfolio workflow compatibility

The workflow packages include IP strategy authoring and saved-portfolio/family review; consult each package's release notes for its version and publication status. The portfolio workflow uses `search` and `fetch` for saved records, `search_public_patents` for public discovery, and authorised `import_patent` and `refresh_patent_family` writes. Structured family data is optional. Test pagination, member visibility, priority provenance, distinct counts, missing-link assessments and readback after updates before claiming authenticated acceptance.

From service version 4.12.0, the plain-text restriction on `search_public_patents` text inputs is enforced when the tool is called instead of being advertised as a JSON Schema `pattern`, so clients that do not support Unicode property escapes in schema patterns can load the tool. Accepted input is unchanged: provider query syntax is still rejected with a validation error.

Before claiming authenticated portfolio workflow or host acceptance:

- Verify these tools under the relevant consent scopes: `search_public_patents` uses `mcp:read`; `import_patent` and `refresh_patent_family` use `mcp:write` and require organisation import permissions. Public discovery confirmed `openWorldHint: true` for all three tools; it does not verify account access.
- Exercise assignee discovery, pagination and empty results; single and portfolio imports; repeated imports and conflicts; and family updates for saved own patents. Use the portfolio cases in the [plugin distribution guide](https://github.com/lightbringer-patents/agent-plugin/blob/main/DISTRIBUTION.md).
- Verify that reported saves, warnings and family update outcomes agree with the returned results. Family updates should not be described as updates to patent text, assets or legal status.
- Match `server.json` to the service version actually reported at release time. The prepared metadata version does not reserve a version for portfolio tools or establish their availability.

## Contract migration

| Previous MCP tool | Replacement |
|---|---|
| `list_inventions` | `list_innovations` |
| `get_invention` | `get_innovation` |
| `get_invention_template` | `get_innovation_template` |
| `create_invention` | `register_innovation` |
| `update_invention` | `update_innovation` |
| `submit_invention` | `request_patent_preparation` |
| `get_invention_feedback` | `start_innovation_feedback` |
| `check_task_status` | `get_task_status` |
| `validate_invention` | Removed; registration validates and saves in one request. |

The renamed tools have no compatibility aliases. Update installed skills and saved references, and refresh client tool discovery when migrating to this interface. The status input is `task_id`, not a legacy ticket; one task represents the complete feedback run. Preparation returns `outcome: requested | already_requested` without a task ID.

Service 4.29.0 later retired `list_innovations`, `get_innovation`, `register_innovation` and `update_innovation`; see that entry above for their replacements. Service 4.30.0 later retired `start_journey` in favour of `start_agent_workflow`. Service 4.34.0 later retired `add_comment` and `reply_to_comment` in favour of `comment`.

## Verification before release

- Discover the deployed tools and annotations with both read and read/write consent. The anonymous catalog observed on 2026-10-16 had 33 tools with developer feedback configured: 15 read-only and 18 non-read-only; without it, expect 32 tools: 15 read-only and 17 non-read-only. `get_task_status` is non-read-only because it persists refreshed status and findings, but remains available under read consent. Nine tools advertise `openWorldHint: true`, as listed in the README. Verify annotations again when tools change. Consent can reduce the visible set further.
- Verify that each tool's advertised title matches its annotation title, and that hosts displaying tool status messages show the in-progress and completed wording without changing the tool's result or effect.
- Verify company-context reads with read consent; update-tool absence under read-only consent; moderator checks; stale/current revision handling; complete notes replacement; omitted and empty fields; and applicant-name behavior. Use synthetic notes and verify readback after authorised changes. Strategy-only requests must not change shared context.
- Verify focused fetch on a seeded saved patent: outline without bodies, claims-only pages through completion, source attribution, continued blocks, stale cursors, empty/unavailable/unknown sections and import warnings. Content/cursor without `include` and outline with a cursor must fail. Oversized responses must not silently truncate. Preserve entity-prefixed IDs and verify unfiltered legacy content and family readback.
- Verify developer feedback is unavailable under read-only consent and requires explicit approval of its exact report fields and engineering-channel recipient disclosure. Check that account and client metadata are not added automatically, and that confidential content is excluded.
- Check review discovery as a participant and creator, distinct Strategy/report/document targets, and the 2,000-character response-message limit. Verify notification behavior and existing review permissions.
- Exercise Strategy capture and populated draft creation, revision conflicts and direct section edits, rejected edits touching pending review changes, and explicit publication/unpublication/deletion. Verify management permissions and that read-only or draft-only requests do not publish or perform unrelated writes.
- Search accessible meetings with `category: "meeting"` and fetch the returned `meeting:<id>`. Check canvas/transcript snapshots, speaker and timestamp information, unavailable content, and access restrictions.
- Verify registration succeeds with a saved ID/link and warnings when appropriate; invalid payloads do not create records. Do not call registration to perform a validation-only request.
- Start automated feedback and follow the same task ID through success, partial success and failure. Verify that successful findings survive sibling failures. Both tools must return readable `title`/`description` findings and documented analysis names, including previously completed results. Unavailable findings must be reported through `findings_error`, rather than presented as an empty successful result.
- Request preparation for an explicitly selected innovation. Check both `requested` and `already_requested`; do not interpret either as completed filing or poll the innovation ID as a task.
- Build the portable and Claude packages using agent-plugin's release script; verify the complete skills trees are identical and that the skills are available in each target host.
- Compare registry and plugin endpoint, service positioning, tool names and scope guidance with the deployed server. Read-only hints and consent scopes describe different properties.
- Verify `list_tasks` recovery and `delete_task` with write consent. Task reads require ownership and current access to the associated innovation; owners can delete their own task history after losing access to the innovation. Tasks and findings expire after 30 days, and reads do not extend retention. Deletion does not cancel analysis or withdraw a patent-preparation request.

These are release acceptance checks. The dated verification above records what has been checked; it does not establish host approval or registry publication.
