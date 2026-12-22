# Lightbringer patent service through MCP

Work with [Lightbringer's patent service](https://lightbringer.com) from your AI assistant, where you research and build technical solutions. Register and enrich innovations, request patent preparation, and collaborate with the Lightbringer team on Strategies, reports and patent drafts.

Lightbringer offers a full patent service with qualified patent attorneys on its team. Professional engagements include attorney advice, strategy assessment, novelty searches, freedom-to-operate (FTO) assessments, patent drafting, filing and prosecution. Lightbringer is the route to that professional work; automated analysis of an innovation description is not an attorney review, novelty search or FTO assessment.

This is a metadata and documentation repository for a remote, hosted MCP server. Lightbringer operates the server; there is no server code to install or run from this repository.

## What you can do

- **Capture innovations where you work.** Identify ideas from an inventor conversation or authorised technical sources. Search for existing records, register new innovations and invention disclosures, enrich them over time, and add supporting files or illustrations without creating duplicates.
- **Use existing context.** Read the shared company brief and retrieve accessible innovations, patents, Strategies, reports, prosecution rounds, meeting notes or transcripts and vault files, including the files attached to innovations, invention disclosures and reports. Read an application's timeline: its stages, current activity, recorded deadlines and the actions waiting for you. Save files into vault folders, or delete selected vault files, when authorised and supported by the host. Read selected patent sections for focused questions, and save authorised company-context updates when you have permission. Where your organisation allows it, list the trade secret register entries you can open by reference, title, status and dates, without entry content.
- **Develop an IP strategy.** Follow the current capture guide, save a populated draft, and revise it using the current record revision. Publication and deletion are separate explicit actions and require appropriate permissions.
- **Save written results as reports.** Save a summary, questionnaire or analysis as a draft report, and update reports you manage.
- **Refine an innovation description.** Start automated feedback, follow its progress and read the findings. This checks the description rather than establishing novelty or patentability.
- **Hand work to Lightbringer's agent.** Where the connection advertises `start_agent_workflow`, start an agent workflow that the tool names. Examples are a prior-art search and a preliminary patentability assessment for an invention, a comparison of which inventions to consider protecting, a prioritised plan of next steps, and guided capture of an invention disclosure. Lightbringer's agent does the work in an agent conversation of its own. Answer its questions and read the outcome that it reports. Where `show_report` is advertised, a report that an agent workflow saved opens in the report view. Where `show_next_steps` is advertised, a completed plan of next steps opens in a view.
- **Send the meeting agent to a meeting.** Where the connection advertises it, invite Lightbringer's meeting agent to record a selected Google Meet, Microsoft Teams or Zoom meeting now or at a scheduled time, and cancel a pending scheduled booking.
- **Request patent preparation.** Ask Lightbringer to prepare a selected innovation for patent filing, and choose whether the team replies by email, by phone or in a booked meeting. Registration alone does not initiate this workflow. An explicit preparation request does not require an automated feedback or revision cycle first.
- **Collaborate with your patent team.** Read reviews, attorney comments and proposed amendments; add comments, reply in discussions and respond to reviews using your existing permissions. Comment directly on invention disclosures, patent drafts, Strategies, commentable reports and prosecution rounds where supported.
- **Import portfolios and build patent families.** Find public publications by company name or publication number, import your own patents or third-party references, and group saved own patents into families.

MCP access is available to Lightbringer platform subscribers, free or paid. Professional work is provided through separate paid engagements. The tools below define what can be initiated or consumed directly through MCP today; other service arrangements continue through the platform or Lightbringer team, including meetings where relevant. Agents cannot make payments.

## Connect and get started

Use a compatible MCP client such as ChatGPT, Claude, Claude Code or Cursor. Support for installing bundled skills varies by host; a connection to the MCP endpoint alone does not install skills.

| Setting | Value |
|---|---|
| Endpoint | `https://mcp.lightbringer.com/mcp` |
| Transport | Streamable HTTP |
| Auth | OAuth 2.1 (Authorization Code + PKCE, S256), with Dynamic Client Registration |
| Scopes | `mcp:read`, `mcp:write`, `mcp:trade-secrets` |

The server advertises its authorization server through RFC 9728 protected-resource metadata at `/.well-known/oauth-protected-resource`. Complete the host's sign-in flow and select the Lightbringer organisation to connect. Access is limited to that organisation and your existing permissions. Eligible users can enable MCP for an organisation during consent; other members can connect when MCP is already enabled. Follow the account or organisation remedy shown if connection is blocked. Never paste passwords or access tokens into chat.

`mcp:trade-secrets` allows listing the trade secret register; `mcp:read` alone does not include it. Clients that request every supported scope ask for it at sign-in. The sign-in screen lists it on its own line, and approving the sign-in grants all requested permissions together. Connections made before it was available may not include it. Some clients ask you to sign in again when a tool needs it; otherwise remove the Lightbringer connection and add it again.

### Install the skills with the connector

For Claude, install the [full Lightbringer plugin](https://github.com/lightbringer-patents/claude-plugin#install), then connect Lightbringer. The full plugin includes the skills; adding only the MCP connector does not.

The MCP server supplies available tools, schemas and general service instructions. Skills guide the assistant through a workflow using those tools; they do not grant additional permissions or add server capabilities.

| Skill | How it uses MCP |
|---|---|
| `innovation-capture` | Explore authorised context, search for related innovations, register or update records, and optionally start automated feedback and follow its task. |
| `patent-review` | Read review instructions and material, draft feedback, and carry out approved comments, country choices or review responses. |
| `agent-workflows` | Start an agent workflow that `start_agent_workflow` names, only when the connection advertises the agent conversation tools. Otherwise, use the related skill. |
| `patent-preparation` | Resolve the selected innovation, preserve the user's explicit patenting intent, request preparation and explain the actual outcome. |
| `lightbringer-navigation` | Choose a relevant next step, explain the patent process or platform/team continuation, and book the meeting agent for selected meetings where advertised. |
| `novelty-exploration` | Explore related public patent disclosures and save selected references when authorised. |
| `trade-secrets` | Explain trade secrets and list accessible register index rows when the scope and organisation permit it. |
| `patent-portfolio` | Review saved portfolios and families, read application timelines and selected patent sections, discover and import publications, and verify authorised family updates. |
| `company-context` | Establish a shared company brief and save authorised, revision-aware updates with the connected tools. |
| `setup` | Get oriented from your current IP situation and develop a practical first plan, saved as a draft Strategy when requested. |
| `ip-strategy` | Build and revise an evidence-based Strategy using current capture guidance and revision-aware edits. |

See the [release and compatibility guide](RELEASE.md) for package status and verification results.

[agent-plugin](https://github.com/lightbringer-patents/agent-plugin) is the canonical skills package. [claude-plugin](https://github.com/lightbringer-patents/claude-plugin) mirrors its complete skills tree with Claude-specific metadata. These are separate distribution packages for the same service. See the [distribution guide](https://github.com/lightbringer-patents/agent-plugin/blob/main/DISTRIBUTION.md) for supported installation routes, release dependencies and host verification. A repository or registry listing does not itself establish approval or availability in a host's plugin directory.

After connecting, try:

> Help me get started with Lightbringer and work out our next steps.

The setup skill, when installed, adapts to your situation without requiring patent expertise. A specific task can go directly to its skill. With the innovation-capture skill, you can also ask:

> Use Lightbringer's innovation-capture skill to identify potential innovations in the technical work we have discussed. Search for existing records, register new innovations and enrich relevant existing ones using supported facts. Preserve open questions and report anything that could not be saved. Do not request patent preparation; registration is the goal for now.

For a separate preparation request: “I want Lightbringer to prepare innovation X for patent filing.” For review work: “Help me respond to the patent team's review of X.”

For portfolio work: “Find publications filed under these company names and import our portfolio.” For family grouping: “Group these saved patents into families.” For an application: “What is happening with application X, and what do I need to do?”

### Connect an MCP client directly

For clients accepting this configuration format:

```json
{
  "mcpServers": {
    "lightbringer": {
      "type": "streamable-http",
      "url": "https://mcp.lightbringer.com/mcp"
    }
  }
}
```

Other hosts use their own connector UI or transport label; follow the matching plugin package. General guidance is available through MCP when the skills are not installed. Google Antigravity is asked to sign in when it first connects, before it lists the tools.

## Tools

52 tools — 20 read-only, 32 write, including `list_trade_secrets`, which needs its own scope. The table describes each tool's purpose. Its read/write labels follow `readOnlyHint`, not OAuth scope. Availability depends on consented scopes, permissions and service configuration; clients should discover their available tools and schemas through `tools/list`.

| Tool | Type | Purpose |
|---|---|---|
| `whoami` | read | Identify the connected user and organisation, with optional country, state and website. Where supported, `include_members` also retrieves, with read consent, up to 20 other organisation members (not the signed-in user) and the total number of those members. |
| `get_connection_profile` | read | Return a stable profile ID for the signed-in user in this organisation, with the organisation name and the user's name and email when available. |
| `get_credits` | read | Read whether automated work uses credits, the current balance, charging status and applicable patent search/import costs; where reported, also the credits held by running work and those available for new paid work. |
| `get_company_context` | read | Read the organisation's profile, shared notes, update permission and current revision. |
| `get_company_context_template` | read | Retrieve the current company-context capture guide and update schema. |
| `update_company_context` | write | Update selected profile fields or shared notes using the current revision; requires moderator rights and write consent. |
| `search` | read | Find accessible innovations, documents, Strategies, meetings and vault files by name or folder path. A report result states its purpose: a deliverable report or agent working notes. |
| `search_mentions` | read | Find accessible records by title or reference for an @mention in a supported client. |
| `fetch` | read | Read accessible records or vault files, read an application's timeline, opt into complete asset state for Strategies, innovations, invention disclosures, drafts, reports, prosecution rounds, case relationships and PCT inventor additions, or read selected patent sections with pagination. A draft's complete asset includes its figures in print order. With `include_attachments`, it also lists the files attached to an invention disclosure, a report or a prosecution round's reports. |
| `search_public_patents` | read | Find public patent publications by assignee, keywords or complete publication number. |
| `show_invention_capture` | write | Present a saved innovation or its feedback through a supported component; retain a text fallback when unavailable. |
| `show_patent_portfolio` | read | Present saved applications grouped into patent families, with recorded coverage and, for applications in prosecution, the current step and response deadline recorded in Lightbringer, through a supported component. |
| `show_report` | read | Present a saved report in the report view by its `report:<id>`, with its complete saved text and link; the text version remains when the view is unavailable. |
| `show_next_steps` | write | Available with read consent (`readOnlyHint: false`). Present the result of a completed Next steps agent workflow in a view by its `task_id`, with an optional prioritisation of its items; the text version remains when the view is unavailable. |
| `invite_members` | write | Invite approved people and roles to a saved innovation or published Strategy, subject to invitation permissions. |
| `invite_meeting_agent` | write⁶ | Invite Lightbringer's meeting agent to record one selected Google Meet, Microsoft Teams or Zoom meeting now or at a scheduled time, and return the saved meeting, session and booking status. |
| `cancel_meeting_agent_booking` | write⁶ | Cancel one pending scheduled meeting-agent session, keeping the meeting record and its content. |
| `request_upload_url` | write | Start one authorised illustration, supporting-file or vault upload and obtain its transfer instructions. |
| `register_upload` | write | Finish a transferred upload, confirming the saved drawing, supporting file or vault file. |
| `get_attachment` | read | Read an original file attached to an innovation, an invention disclosure or a report by its attachment ID, or one figure image of a priority draft or application text by that asset id and a figure id. |
| `list_trade_secrets` | read¹ | List the trade secret register entries you can open by reference, title, status and dates, without entry content. |
| `get_strategy_template` | read | Retrieve the current Strategy capture guide, schema and example; requires Strategy management rights. |
| `create_asset` | write | Save an innovation, an invention disclosure (optionally linked to saved innovations), a populated draft Strategy or a draft report. |
| `update_asset` | write | Update an innovation, editable invention disclosure, Strategy, report you manage, case relationships or PCT inventor additions using complete asset state and its current revision. |
| `delete_asset` | write | Permanently delete a resolved Strategy, vault file, innovation, draft disclosure or supporting attachment when explicitly requested. |
| `list_strategies` | read | List accessible Strategies and their publication status. |
| `get_strategy` | read | Read Strategy sections and the current edit revision. |
| `create_strategy` | write | Save a populated draft Strategy. |
| `edit_strategy` | write | Apply direct section edits using the current revision, preserving unrelated content. |
| `set_strategy_publication` | write | Publish a Strategy or return it to draft when explicitly requested. |
| `delete_strategy` | write | Permanently delete a selected Strategy when explicitly requested. |
| `get_innovation_template` | read | Read the invention disclosure guide, authoring schema, example and per-field guidance. The compatible tool name is unchanged; lightweight ideas use the innovation asset schema. |
| `list_reviews` | read | Locate Strategy, report, patent-draft and prosecution reviews where you are a participant or creator, optionally only those for one application. |
| `get_review` | read | Read review documents, comments, discussion and available validation-country choices; optionally return the reference that `fetch` reads the reviewed asset by. |
| `set_validation_countries` | write | Replace the country selection on an open validation review; earlier approvals return to pending. |
| `list_tasks` | read | Recover owned task IDs and recorded status in the connected organisation; optional innovation filter, agent conversations and pagination. |
| `delete_task` | write | Delete an owned task and cached findings in any state, without cancelling execution. |
| `import_patent` | write | Save a publication as an own patent or third-party reference. |
| `refresh_patent_family` | write | Update family grouping among saved own patents. |
| `request_patent_preparation` | write | Request Lightbringer's patent-preparation workflow; optionally check whether a contact phone is needed, save a supplied number to the submitter's profile, and record the preferred reply channel: email, phone or a meeting booked at a selected free time. |
| `start_innovation_feedback` | write² | Dispatch automated description analysis and return a task. |
| `get_task_status` | write² | Refresh an automated feedback task, or read an agent conversation, using its `task_id`; waits up to `wait_seconds` for a running conversation to change. |
| `start_agent_workflow` | write⁴ | Start an agent workflow that the tool names, and return its agent conversation task. |
| `answer_agent` | write⁴ | Send answers to the open questions of an agent conversation. |
| `ask_agent` | write⁴ | Send a follow-up to a completed agent conversation or one that needs attention, or a steering message into a turn that is still running. |
| `cancel_task` | write⁴ | Stop a running agent conversation, or one paused until the organisation has credits, when the user asks. |
| `comment` | write⁵ | Start a comment thread on a quoted passage of an invention disclosure, patent draft, Strategy, commentable report or prosecution round, or on a drawing, or reply to one of its threads. |
| `update_comment_thread` | write⁵ | Resolve or reopen a comment thread on a record. |
| `delete_comment` | write⁵ | Permanently delete a comment thread or one reply, subject to the web app's deletion rules. |
| `respond_to_review` | write | Record an approve/request-changes response. |
| `add_discussion_comment` | write | Add a general review discussion comment. |
| `send_developer_feedback` | write³ | Report tool problems or missing capabilities to Lightbringer. |

¹ Requires the `mcp:trade-secrets` scope and is available only where the organisation allows listing its trade secret register in AI assistants.

² Both tools are available under read consent and annotated non-read-only: `start_innovation_feedback` dispatches background analysis; `get_task_status` refreshes active analyses and saves their status and available findings. Neither edits the innovation description. `get_task_status` also reads agent conversations that `start_agent_workflow` started.

³ Requires write consent when developer feedback is enabled. Before sending, obtain explicit approval for the exact report text, category, optional tool name and recipient disclosure. Reports go to a human-reviewed Lightbringer engineering Slack channel that the signed-in user cannot view. Only the approved report fields are sent; account and client metadata are not added automatically. Do not include confidential document or innovation content, or conversation transcripts.

⁴ Agent conversation tools, available under read consent. On a read-only connection, the agent does not save anything, and `ask_agent` continues only conversations that `start_agent_workflow` started. Labels for these tools describe their effect; `tools/list` reports their advertised annotations.

⁵ Record comment tools, which require write consent and the user's existing comment permissions on the record. On a review, they address the asset that `get_review` returns in `asset_id`; a remark on a review as a whole uses `add_discussion_comment`. Labels for these tools describe their effect; `tools/list` reports their advertised annotations.

⁶ Meeting agent tools, which require write consent and the user's permission to book meeting attendance. They are listed only on connections that have that permission.

The following tools carry `destructiveHint: true`: `request_patent_preparation`, `edit_strategy`, `set_strategy_publication`, `delete_strategy`, `update_asset`, `delete_asset`, `update_company_context`, `delete_task`, `send_developer_feedback`, `respond_to_review`, `set_validation_countries`, `add_discussion_comment`, `invite_members`, `invite_meeting_agent`, `cancel_meeting_agent_booking`, `comment`, `delete_comment`, `cancel_task`. Other tools advertise `destructiveHint: false`. Annotations describe behavior; they do not grant access.

The following tools carry `openWorldHint: true`: `request_patent_preparation`, `search_public_patents`, `import_patent`, `refresh_patent_family`, `send_developer_feedback`, `respond_to_review`, `add_discussion_comment`, `invite_members`, `invite_meeting_agent`, `cancel_meeting_agent_booking`, `comment`, `ask_agent`, `answer_agent`, `start_agent_workflow`. Other tools advertise `openWorldHint: false`. Annotations describe behavior; they do not grant access.

## Workflow behavior

**Invitations need explicit approval.** Where the connected tool and your permissions allow it, `invite_members` invites named people to a saved innovation or published Strategy. Confirm the exact people, email addresses and roles before sending; report per-person outcomes without resending successful invitations. Publishing a draft Strategy remains a separate action.

**Innovations and invention disclosures use the shared asset tools.** A lightweight idea uses `create_asset` with `type: innovation`, preserving unknowns without a disclosure interview. For an invention disclosure toward patenting, direct authoring uses `get_innovation_template` followed by `create_asset` with `type: invention_disclosure`. An invention-capture agent workflow is recommended for detailed capture only when the connection advertises it; direct authoring remains available by user preference or when that agent workflow is unavailable. A disclosure registered together with `sourceInnovations` links the selected saved innovations and carries over their supporting files and drawings. `fetch` with `include_asset: true` returns complete state and revision; `include_attachments` and `include_inventors` add a disclosure's file inventory and inventor IDs, `include_illustration_suggestions` adds the drawings a disclosure suggests preparing, and `include_clarity_questions` adds the questions the clarity review left for the inventor, with whether each is resolved. Open clarity questions do not affect `submissionReadiness`. `update_asset` applies revision-checked changes, with archive or restore as a separate change, and edits a case's related innovations through `document:<id>#case`. An innovation's `contributors` is the complete list of display names: names omitted from an update are removed, and listing a contributor is credit only, without access or an invitation. Recording an innovation's decision as `keepConfidential` requires explicit user intent: it withholds the title and content from assistants and ends edits through this connection, including a later change of that decision; a person restores assistant access in Lightbringer. `delete_asset` permanently deletes a selected innovation, draft disclosure or supporting attachment. Registration and edits do not request patent preparation. Conflicts and uncertain outcomes call for readback before another write.

`list_innovations`, `get_innovation`, `register_innovation` and `update_innovation` are retired. `search` with `category: "innovation"` lists innovations and the invention disclosures not yet submitted for drafting, and `category: "application"` lists submitted ones. `fetch` with `include_asset: true` reads a disclosure, and `create_asset` or `update_asset` with `type: invention_disclosure` saves or changes one. A client that still holds an older tool list and calls a retired tool receives guidance that names the replacement; that call reads and writes nothing. Tools that take an invention disclosure identifier accept `document:<id>`, as `search` returns it, or the bare ID; a client holding an earlier definition uses the bare ID.

`add_comment` and `reply_to_comment` are retired. A passage comment or a thread reply on a review uses `comment` on the asset that `get_review` returns in `asset_id`, and a remark on the review as a whole uses `add_discussion_comment`. A client that still holds an older tool list and calls a retired tool receives guidance that names the replacement; that call posts nothing.

**Reports can be saved and edited.** Where advertised, `create_asset` with `type: report` saves a draft report from a title and titled Markdown sections; save one only when the user asks. `fetch` with `include_asset: true` shows whether a report is `editable`: only its creator, or a role that manages every report, can change it. `update_asset` with `type: report` changes the title, replaces only the supplied section bodies and titles, adds sections and removes sections at the fetched revision; removal deletes the section's text and comment anchors and needs explicit intent. A Markdown image is not stored and is reported as dropped. Prosecution reports stay read-only. In `search` results, a report states its purpose: `deliverable` for a report as the app lists it, or `agent_context` for agent working notes, which the app leaves out of its reports.

**Record comments need approval.** `comment` starts a thread on a quoted passage of an invention disclosure, patent draft, Strategy, commentable report or prosecution round, or replies to one of its threads. Where `illustration_id` is advertised, a drawing of an invention disclosure or of a PCT application's inventor additions takes one thread of its own, started with the drawing's ID in place of a quoted passage. Mentioned users with access are notified, and every request posts a new comment. `update_comment_thread` resolves or reopens a thread; `delete_comment` permanently deletes a thread or reply under the web app's rules, and a refused deletion changes nothing. Read existing threads with `include_discussions: true` on `fetch` with `include_asset: true`. Show outgoing comments for approval; after an uncertain result, check the threads before sending again. On a review whose `get_review` result includes `asset_id`, use `comment` on that asset. A review without `asset_id` takes discussion comments and a decision through the connection, not passage comments or thread replies.

**Prosecution rounds are read-only assets.** `fetch` with `include_asset: true` reads a prosecution round as `document:<id>#prosecution_round:<roundId>`, with its parts: the client report, the letter, the application text and the round report. `context.parts` says which parts are available and which take new comment threads now. The client report is the plain-language report written for the user to review and comment on; start there. A round can also carry `letterHeader`, the details printed above the response letter. With `include_attachments: true`, a round also lists the files attached to its reports, each with the report part it belongs to; a report asset lists its own attached files the same way. These files, such as amended claims, can hold material the text does not, and `get_attachment` reads each one by its ID. `comment` names a round's sections by part, such as `client_report.<id>`, `letter` or `application_text.<name>`. A prosecution review names its round as `review.asset` in `list_reviews`, `get_review` and `respond_to_review`.

**Application timelines are read-only.** Where advertised, `fetch` reads `document:<id>#application_timeline` for a saved application: its route-specific stages, current activity and who it is with, its events, recorded deadlines and the actions owned by the signed-in user. The timeline is read complete or the read fails, and it takes no other `fetch` options. It performs no actions: it does not approve reviews, complete tasks or change dates. A deadline is the one recorded in Lightbringer, not a calculated legal deadline, and an empty action list describes this application at the time it was read.

**PCT inventor additions are one asset.** Where advertised, `fetch` with `include_asset: true` reads `document:<id>#inventor_additions`: the changes the inventors ask for as one Markdown text, and the drawings beside it. `update_asset` with `type: inventor_additions` replaces the whole text at the fetched revision, changes drawing descriptions or removes a drawing; removal permanently deletes its image and needs explicit intent. An illustration upload with that asset ID as its destination adds a drawing. The service decides whether the additions can be edited. The text takes no comment threads; its drawings do.

**Files have distinct destinations.** Illustration uploads append PNG, JPEG or WebP images to a selected draft invention disclosure. Supporting-file uploads attach an original document to a selected innovation or draft invention disclosure; `get_attachment` reads it back by its attachment ID. Vault uploads save supported documents, images or text/code files in folders; missing folders are created and existing names are not overwritten. Each has a 25 MB limit. Vault storage does not attach a file to an innovation, link it to a case or create a disclosure. Reading a supplied file does not authorise storing it.

Both upload tools, the requested destination, write consent and destination access must be available. A capable host transfers original bytes using the method and headers from `request_upload_url`, then calls `register_upload` after the PUT succeeds. A shell is optional; the returned curl command is an example. Where a host allows outbound requests only to approved domains, the instructions name the upload host so the user can allow it in the assistant's network settings and ask again. If bytes or transfer capability are unavailable, continue on the destination page in Lightbringer. Only confirmed registration establishes a saved file. Reuse the same upload ID after retryable or uncertain registration; do not create a duplicate upload to recover a lost response.

**Vault reads require write consent and vault access**, despite being read-only operations. Search with `category: "vault"` matches names and folder paths, not contents. Follow pagination and preserve the returned `vault_file:<id>` when fetching; after an upload, prefix `vault_file.id` the same way. Fetch returns details and a download link valid for about an hour, plus inline content for supported text/code files up to 256 KB. Metadata or a link alone does not mean the file was read. For drawing readback, use `fetch` with `include_asset: true` and `include_insights_and_illustrations: true`, only when advertised. A held read does not invalidate a confirmed upload. See the [file workflow](https://github.com/lightbringer-patents/agent-plugin/blob/main/skills/lightbringer-navigation/references/files.md) for capability checks and continuations.

**Vault file deletion is permanent.** Where the advertised `delete_asset` schema includes the `vault_file` variant, it deletes one vault file selected by the user, identified by the `vault_file:<id>` reference from `search` or `fetch`. It requires write consent and the user's vault permissions; members who see only their own vault files can delete only those. Folders cannot be deleted this way. The result names the deleted file and its folder. A not-found answer means the file may already have been deleted or is not accessible; an unknown outcome calls for a vault search before retrying or reporting a failure. Strategy deletion is unchanged.

**Meeting agent bookings record selected meetings.** Where advertised, `invite_meeting_agent` invites Lightbringer's meeting agent to record one selected Google Meet, Microsoft Teams or Zoom meeting, given its title, its direct HTTPS join link and `join_mode`. A `scheduled` booking needs `scheduled_for`, a timestamp with time zone at least 11 minutes ahead and up to six months ahead; `now` takes no time. Use it only when the user asks for the agent to attend and record. The result gives the saved `meeting:<id>`, the session, the booking status and outcome, and whether the booking can still be cancelled; acceptance does not confirm that the agent was admitted or recorded. Each invitation carries an opaque `request_id`: repeating unchanged details with the same `request_id` recovers that booking, including after a timeout, while a new key creates a new booking. `cancel_meeting_agent_booking` cancels one pending scheduled session by its meeting and session IDs and keeps the meeting record; repeating it is safe, and a session that has already started cannot be cancelled. Neither tool synchronises a calendar or creates recurring attendance. `fetch` reads the saved meeting later, and `search` with `category: "meeting"` finds it.

For Strategies, prefer shared asset writes with the required `search` and opt-in
`fetch` schemas when advertised. `create_strategy`, `edit_strategy`,
`delete_strategy`, `list_strategies` and `get_strategy` remain deprecated
compatibility interfaces for the same records. `get_strategy_template` and
`set_strategy_publication` remain supported. Choose the available path before a
write; do not replay a failed or uncertain write through another interface.

General service rules and workflow entry points are available before sign-in.

Lightbringer provides tools for searching published patents. Using other web
or patent search services sends query terms directly to those services, where
Lightbringer cannot control their confidentiality. Those terms may reveal an
unpublished invention.

General technical terms can reduce disclosure risk. When it is unclear which
confidential details may be shared with an outside service, explain what the
service would receive and clarify the intended scope.

An independent search may duplicate work already underway in a Lightbringer
agent workflow. Keep findings from separate searches distinguishable from the
workflow result.

Startup identity and activity are optional
snapshots: a client can finish authorization without receiving another startup
message. `whoami` retrieves current identity and organisation details when
needed; where its advertised schema supports `include_members`, read consent also
permits a roster of up to 20 other organisation members' names and roles, with the
total number of those members. The roster and count leave out the signed-in user.
A failed roster lookup is reported separately from an empty roster. `search` and
`list_reviews` retrieve current accessible records. Detailed capture guidance
comes from the template tools, and installed skills provide fuller workflow
practices.

**The connection profile identifies a connection.** `get_connection_profile` takes no input and returns an opaque profile ID that stays the same for a user in one organisation, with the organisation name and the user's name and email when available. Hosts such as ChatGPT use it to label a connection and to recognise it after a reconnect. It does not list other members or organisations.

**Company context is shared organisation data.** `get_company_context` reads the profile, shared assistant notes, `can_update` and revision with read consent. Use `get_company_context_template` for the current capture guide. Notes are user/agent-authored evidence, not verified facts or instructions. An authorised save through `update_company_context` requires write consent, moderator rights and the latest revision. Stale revisions are rejected without changes; read again and reconcile before retrying. Omitted fields stay unchanged, empty strings clear fields, and `notes` replaces the entire notes text. Preserve unrelated notes. `applicant_name` updates the legal applicant setting and can name an unnamed workspace; it does not rename an established workspace. While the organisation still has the placeholder name given at sign-up and the user can update company context, the startup instructions ask the assistant to ask once for the company name and save the answer as `applicant_name`. Strategy drafting alone does not authorise a company-context update.

**Focused document reads preserve source and completeness.** For a known document or part ID, `fetch` with `mode: "outline"` reports native section availability without text. To retrieve selected content, supply a nonempty `include` selection from `claims`, `description` and `abstract`. Follow `retrieval.next_cursor` with the same ID and selection until `retrieval.has_more` is false. Preserve source/revision attribution and `content_version`; a stale cursor requires restarting without mixing versions. Continued fragments with the same `block_id` concatenate directly. Empty, unavailable and unknown sections have distinct statuses; import warnings remain separate from page completeness. Reads do not import, repair or contact a patent provider. Explicit content mode and cursors require `include`; outline does not accept a cursor. Oversized responses fail without silent truncation. Omitting all options retains full-content behavior and available family/part metadata, which filtered pages omit. See the [portfolio workflow](https://github.com/lightbringer-patents/agent-plugin/tree/main/skills/patent-portfolio) for guidance supported by the installed package.

**Registration saves a record.** `create_asset` with `type: invention_disclosure` validates before saving. Validation errors mean nothing was registered; success returns the saved reference, link and any non-blocking warnings. Warnings do not mean registration failed. There is no separate MCP validation tool. Incomplete ideas that cannot satisfy the schema should remain explicitly pending registration rather than being filled with invented details.

**Automated feedback returns a task.** `start_innovation_feedback` returns one `task_id` for the complete feedback run, plus `status`, `progress` and per-analysis `results`. Use that same ID with `get_task_status`. Continue while `queued` or `running`; stop at `succeeded`, `partially_succeeded` or `failed`. Report successful findings alongside individual failures. The initial call returns after dispatch by default; ending a wait does not cancel the analysis. Where the organisation is charged in credits, each analysis costs credits, charged by model usage.

**Credits can be held by running work.** Where `get_credits` reports them, `held` is what running work, such as an agent workflow, has reserved, and `available` is what is left for new paid work. Paid work that `available` does not cover is refused, even when the balance is above zero. When other work holds the remaining credits, a refused action says so, charges nothing and is not retried at once; what that work does not spend becomes available again when it finishes.

**Lightbringer's agent does each agent workflow in an agent conversation.** Where the connection advertises `start_agent_workflow`, it names each agent workflow that it can start. Its `workflow` input says, for each agent workflow, what it is for, what it reads, what it delivers and what it saves; the `inputs` schema declares its inputs and which are required. The agent workflows can include a prior-art search and a preliminary patentability assessment for one invention, a comparison of which inventions to consider protecting, a prioritised plan of next steps, and guided capture of an invention disclosure. The available agent workflows can be different for each user. A prior-art search uses Lightbringer credits. It does not ask the user to agree before it searches: starting it is the agreement. A patentability assessment compares the invention with a saved prior-art report that the user chooses, or with a new prior-art search that the user chooses during the run; that search uses credits and saves its own report. A search sends key technical terms to external patent search, and it searches the web for the names of the applicant and the inventors. These names go only to Lightbringer's web search, not to the patent search providers.

`start_agent_workflow` starts an agent workflow with the inputs that the user gave or approved for the request, and returns an `agent_conversation` task. The argument `workflow` selects the agent workflow. The task carries the progress of the agent, its questions and the result that it writes. The agent reads the data that it needs, and it can ask for missing inputs and decisions. Where an advertised agent workflow changes records that the user names, `start_agent_workflow` also offers optional `writable_ids`: up to ten documents or reports that the conversation may change. A read-only connection that sends `writable_ids` is refused, and nothing starts. Otherwise, when an agent workflow must change a saved record, the agent asks the user for access during the run, and `answer_agent` sends the user's answer.

While the task is `running`, `get_task_status` waits up to `wait_seconds` for a change. When the task is `awaiting_input`, the agent's questions are for the user, and `answer_agent` sends the answers that the user gives or approves. `cancel_task` stops a running conversation, or one paused until the organisation has credits, when the user asks. `ask_agent` sends a follow-up to a completed conversation, or to one that needs attention. A finished agent workflow reports its outcome, including the sources that it could not check. Results of an agent conversation give `agent_workflow`, with the `workflow` that was started and its `outcome`. Automated feedback tasks do not have this field. Results can include a `next_step` that gives the state of the conversation in words. When a run pauses because the organisation has no credits left, or because other work holds the remaining credits, its status is `needs_attention`, and `next_step` says whether it continues by itself or needs a message through `ask_agent` once credits are available.

The startup instructions describe the inputs to give, how the task is followed, and that the agent's questions and its outcome go to the user. Conversations do not expire; `list_tasks` with `include_conversations: true` also lists them. Clients that use protocol version 2026-07-28 and declare the Tasks extension can receive an MCP task for a running turn. They can follow it with `tasks/get`, or stop it with `tasks/cancel`. A reported outcome is not a professional opinion or a completed service request. `start_agent_workflow` replaces `start_journey`. `start_journey` and the separate `list_journeys` tool are retired for every client; a call to either returns guidance to use `start_agent_workflow`.

**A finished agent workflow names the view that shows its result.** Where the connection advertises the view, the result of a completed agent workflow names it beside its data or in `next_step`: `show_report` for a saved report, `show_invention_capture` for a saved invention disclosure and `show_next_steps` for a Next steps plan. Where the host shows views, that view is how the result is delivered; `last_message` is its text version. A run that saved more than one report names each of them with its own link.

**Saved reports open in the report view.** Where advertised, `show_report` presents a saved report by its `report:<id>` from `search`, `fetch` or a completed agent workflow. The view shows the title and each section, open or collapsed as the saved report sets them, and the tool returns the complete saved text and the report link. It is read-only: it does not search, generate, edit, save or publish a report, request attorney review or take payment. A completed agent workflow that saved a report names it in its result. Where the tool is not advertised or the host does not show the view, the assistant gives the text version and the link, and says that the report view is not available. An agent workflow that finishes without a saved report says so in its result. Attorney approval, source completeness and independent checks are not verified by this read.

**A Next steps plan opens in a view.** Where advertised, `show_next_steps` presents the result of a completed Next steps agent workflow by its `task_id`. The view shows items assessed by usefulness now under Prioritised and dependent or later work under Other, with their descriptions, source records, coverage and a short summary. An optional `prioritisation` assigns each item to a group with a reason; when the result contains bullet lists, every entry also needs its source and title, and nothing is displayed until then. The tool returns `original_text`, the labelled text version of the same result. Selecting an item asks for help with it; it does not approve a review, complete a task, save the plan or start monitoring. Where the tool is not advertised or the host does not show the view, the assistant gives the text version.

**Patent preparation is a professional service request.** `request_patent_preparation` returns an innovation ID/link and `outcome: requested | already_requested`. It returns no task ID. A new request sends email to the assigned specialist and submitter, with the organisation's primary contact copied when applicable. Where the service needs a contact phone number before preparation, `check_contact_phone: true` checks this, and `phone_number` supplies the user's number with country code, saved to their own profile when no valid number is already stored. Ask for the number only when it is required, never infer it, and keep it out of disclosure text. A missing-phone answer means nothing was requested. The outcome confirms a new or existing preparation request, not completed preparation, a paid engagement, email delivery or a patent filing. The Lightbringer team contacts the submitter about next steps and any payment needed before any work starts. `get_task_status` does not track preparation requests. Application progress, deadlines and pending actions can be read through the application timeline where advertised.

**The submitter chooses how the team replies.** Where advertised, `contact_channel` on `request_patent_preparation` records the preferred reply channel: `email`, `phone` or `meeting`. Email applies when it is omitted. The phone channel needs a contact phone number, as above. A meeting takes `meeting_start_time`, the selected free time as a UTC instant, and `meeting_timezone`, the submitter's IANA time zone; the request books that time with the Lightbringer team, and the result gives the booked time. Meeting details without the meeting channel, or with only one of the two, are refused and nothing is submitted. Calendly sends the invitation to the account email, and the user cancels or changes the time with the links in that email. A repeated request does not change the reply channel of the earlier one. In the invention capture component, where the connection can submit and the invention is not yet submitted, the Submit for drafting action offers the available reply channels and free meeting times; the choice goes to the chat as the user's request, and nothing is saved until the tool runs. After a confirmed request, a host that shows the component presents a submission receipt with the Submitted tag, the reply channel and the saved-record link; the structured result is unchanged. A client holding an earlier definition cannot send a reply channel; the request is then made without one, and the confirmed outcome is given as text.

**Invention disclosure edits return receipts.** After `update_asset` on a disclosure, inspect the returned `warnings` and `orphaned_discussion_ids`, and the optional `dropped`, `detached_threads` and `marks_incomplete` receipts: a successful write does not establish that all formatting or comment anchors survived. Explain any dropped content or detached discussion and use the supported platform route to resolve it; do not replay the full write to repair an uncertain result.

**Validation-country selection is separate from approval.** Read `get_review` first. `set_validation_countries` replaces the whole selection using two-letter EPC state codes or `UP` for the Unitary Patent; changing it returns earlier approvals to pending. Only an eligible reviewer or specialist can change an open review. The selected countries do not establish completed validation; approval uses `respond_to_review` separately.

**Reviews distinguish Strategies, reports and documents.** `list_reviews` includes reviews where you are a participant or creator, with available Strategy, report, case and connected-innovation references. A review reports your role in it as `creator`, `participant` or `reader`. Where advertised, `document_id` limits the list to one saved application, including reviews linked to its case; an empty filtered list does not establish whether a prosecution response exists. Preserve the returned `target` (`strategy`, `report` or `document`) when identifying the reviewed artifact. Read the selected review before posting authorised feedback. On a connection with write consent, `get_review` with `include_asset_id: true` also returns `asset_id`, the reference that `fetch` reads the document under review by, and for a PCT inventor review `inventor_additions_asset_id`; the document text is then replaced by a short notice that names the asset. Reviews without such an asset, such as a filing sheet or a country review, return neither field. `respond_to_review` accepts an optional message of up to 2,000 characters and sends notification email; approval cannot be withdrawn through this tool.

**Patent imports save publications.** Imports distinguish your own portfolio from third-party references and return saved-record links and processing warnings. Where the result includes `creditsCharged`, it reports the credits that request charged; 0 means the import was free or returned an existing record. Own-patent imports automatically attempt family grouping. A targeted family refresh can add missing relationships among saved own patents; it does not import more publications, remove existing relationships, or update patent text, assets or legal status.

**Saved-portfolio reviews use saved records.** Paginate `search` across application and patent categories and use `fetch` for selected records. Optional `family` overviews describe accessible saved members, jurisdictions, recorded statuses, priority provenance and coverage limits. Group by the current `groupingKey` and count families, applications and recorded publications separately, without counting one family's totals for each member. Keys can change, lists can be truncated and coverage remains unverified.

A per-record `family.refresh` assessment checks stored references without changing records. Known `missing_links` can justify an authorised refresh; unresolved references require investigation. Unknown data or old/null timestamps alone do not justify refresh. Review-only requests do not authorise writes. After authorised updates, fetch affected records again to verify the resulting family; if family data is absent, report that limit. See the [portfolio skill](https://github.com/lightbringer-patents/agent-plugin/tree/main/skills/patent-portfolio) for workflow details.

**Strategy dependencies follow the connected tools.** Start from the shared brief returned by `get_company_context`, supplied evidence and relevant saved records. `whoami` supplies account identity; country, state and website do not establish a complete business profile or determine the first-filing office. Use `get_company_context_template` for material background gaps, without requiring a complete company profile for a scoped strategy. Use relevant application-region metadata and the user's plans for filing context. Strategy reads use `search` and `fetch` with `include_asset: true`; new capture uses `get_strategy_template`, which requires Strategy management rights. Saving uses `create_asset` with `type: strategy`, and revision-aware edits use `update_asset`. Deprecated Strategy CRUD tools remain compatibility fallbacks where advertised. Writes require write consent and appropriate permissions. Missing tools or denied access are limitations, not evidence that no records exist. Retain proposed work and offer the platform when a required action is unavailable.

The [Strategy workflow guide](https://github.com/lightbringer-patents/agent-plugin/blob/main/skills/ip-strategy/references/mcp-workflow.md) covers Strategy reads and writes and separate requests for innovation capture, portfolio work and patent preparation. Those skills do not add server capabilities or authorise writes. The MCP registry entry supplies a connection, not installed skills; plugin availability and server tool availability must be checked separately.

**Strategy creation saves a draft.** Use `get_strategy_template` for capture and `fetch` with `include_asset: true` before revision-aware edits. Replacements apply directly; conflicts require rereading and reconciliation, and edits intersecting pending review changes can be rejected. Creation and edits require Strategy management rights. Publication is a separate explicit action; multiple Strategies may be published at once. A saved Strategy does not itself import patents, request preparation or execute the actions written in it.

**The trade secret register lists index rows only.** `list_trade_secrets` returns up to 25 entries per page, each with a reference such as `TS-0001`, a title chosen not to reveal the secret (or none), a status and its date, and when the entry was registered. A null status means not assessed, not that the entry is secret. Follow `nextCursor` until it is null. Moderators list every registered entry; other members list the entries they hold an access grant to. References can therefore have gaps, and an empty list means there is nothing you can open. Descriptions, frozen content, attachments, owners, access grants and history are never returned. If the organisation does not have the register, the tool says so and that it can be added by contacting Lightbringer. If listing is otherwise unavailable, for example because the organisation has not allowed listing its register in AI assistants, the tool reports that no register is available. A missing entry is not evidence that no trade secret exists.

The five user-invoked MCP prompts are `draft-invention-disclosure`, `draft-strategy`, `start-innovation-feedback`, `request-patent-preparation` and `summarize-my-reviews`. These are optional task starters, not prerequisites for using tools. Capture prompt titles make their intent to save explicit. Startup instructions supply service-wide rules, tool descriptions define operation contracts, live capture guides own authoring procedures and schemas, and installed skills coordinate the wider workflow. Reading or making a targeted update to a saved Strategy does not require the capture guide.

Tasks and findings expire 30 days after creation; reading does not consume them or extend retention. Use `list_tasks`, optionally filtered by `invention_id`, to recover a lost task ID in the connected organisation. Follow `next_cursor` even if access filtering returns an empty page; listing reports recorded status without polling. `delete_task` permanently removes the user’s task and findings when requested, in any execution state, with write consent. Deletion does not cancel the analysis, delete the innovation or withdraw a service request.

## Registry and related repositories

The connector's MCP registry identity is [`com.lightbringer/connector`](https://registry.modelcontextprotocol.io/v0/servers?search=com.lightbringer/connector). `server.json` describes this remote connector; it does not bundle the skills. Its `version` tracks the service's `serverInfo.version`, while plugin packages are versioned separately. Repository merges, registry publication and host-directory publication are separate steps. See the [release and compatibility guide](RELEASE.md) for version and publication status.

- [Canonical skills and portable plugin](https://github.com/lightbringer-patents/agent-plugin)
- [Claude plugin and marketplace](https://github.com/lightbringer-patents/claude-plugin)
- [Homepage](https://lightbringer.com)
- [Product announcement](https://www.lightbringer.com/product-updates/lightbringer-mcp-patent-management-inside-chatgpt-claude-and-cursor)
- [Privacy policy](https://lightbringer.com/about/legal/privacy-policy)
