# Start Article Flow in ChatGPT Work

Use a fresh signed-in **ChatGPT Work** conversation for a new article. Select the
requested model and effort in the Work composer. Keep that conversation for
writing, draft revisions and Jo's voice choice. Article Flow on JO owns the Run,
its files, validation and publication. A local Codex session can serve as that
owner while Work writes the draft, voice alternatives and edit. Codex also
remains a separate entry point when Jo asks to author there.

> Start Article Flow on JO from this Work conversation. Preserve my seed verbatim
> and keep the selected model and effort. Use the approved Article Flow owner
> if this conversation can reach it. Otherwise prepare the private Work request
> for the owner on JO and continue from the returned Run and packet. Present the
> controller's exact voice options when they are ready. Here is my seed …

Check the actual execution location with `article-flow context` through an
approved native JO tool. In desktop Work, use local execution when the signed-in
client and workspace allow it. For Work in a browser, an existing scoped
connector can carry the operations only when its actual Article Flow receiving
owner and exact return route qualify. An OA JO binding proves the connector's
location. Check its actual repository, route and owner receipts separately.
When the owner is out of reach, use the private file exchange below. This route
requires a person or authorized local session on JO to relay files.
ChatGPT's private Library can carry exact files when both clients can use it.

## Reserve the Run on JO

Work supplies one UTF-8 JSON request. Use a new UUID for each distinct request,
and retain that UUID and the exact JSON values across retries. The conversation
URL comes from the actual signed-in Work conversation.

~~~json
{
  "interface": "article-flow-work-session-v1",
  "request_id": "81d18a90-c351-4c6c-a199-e11c04bdde9c",
  "conversation_url": "https://chatgpt.com/c/01234567-89ab-cdef-0123-456789abcdef",
  "model": "gpt-6.2-sol",
  "effort": "max",
  "seed": "Verbatim article idea"
}
~~~

The JO owner independently observes the conversation, selected model and effort
before entering the matching flags. The visible label is operator-observed
product evidence. The inference model and effort can only be independently
attested by a provider receipt. Configure an enabled `chatgpt-work`
`agent-hosted` provider for the exact observed model and effort in the native
controller's existing private registry. Declare only the three writing stages
`DRAFT`, `VOICE_PROBE` and `EDIT` with long-form and structured-output capability.
This is a transport registration for Work output. It needs no API key. Keep
the existing verifier routes and publication credentials in the native owner.

~~~text
article-flow work-session launch --request REQUEST.json --observed-conversation WORK_URL --observed-model MODEL --observed-effort EFFORT --observed-label LABEL --json
article-flow work-session status REQUEST_ID --json
~~~

Use `--hold-before-publish` for a publication hold or a private canary. A
successful launch returns a request digest, exact Run ID, run revision, source
commit and execution namespace, and a native continuation command. If the
reply is lost, read `status` and retry the original request and observations
only. A reserved identity with incomplete files belongs to that same Run.

## Carry writing and human decisions

1. Run the returned `advance` on JO. At a Work writing task, export a portable
   packet. Read the eligible IDs first and include only task inputs reviewed for
   this Work conversation. Review the resulting JSON before transferring it.
   Send required source material through its authorized route and wait if a
   required input cannot be shared. Raw local source observations, private
   evidence files, runtime paths and provider credentials stay with the owner.
2. In the same Work conversation ask for the one expected UTF-8 output as a file
   using the packet's schema, source scope and constraints. Keep the exact
   Run ID, stage, attempt, handoff digest and file SHA-256 with the output. The artifact has
   no authority to select a voice, pass a gate or publish. At DRAFT, the owner
   may use `--existing-draft` to offer a preserved, previously authored file
   against the current packet. Confirm that scope and preserve its exact bytes.
3. The same native host returns the original downloaded file with the packet digest and a
   fresh observation of the Work conversation and settings. The controller
   binds the exact bytes before its native stage validation. Repeat the
   identical return after a lost reply to read the existing outcome. A stale
   packet or changed output for the same attempt requires reconciliation.
4. At an actual human decision, present the exact A/B/C passages in the same
   Work conversation. Preserve the question ID, revision and source hash.
   The JO owner runs the controller's matching bound selection command only
   after Jo answers. For a material clarification, relay the exact answer
   through the returned question-bound command. Record the actual response
   and receiving receipt if the route supplies one.
5. The native owner continues through claims, checks, packaging and authorized
   publication. Record the exact live URL only after `verify-live` succeeds.
   Pending work and verification findings stay attached to the same Run.

~~~text
article-flow work-session packet RUN_ID --output PACKET.json --include-input BRIEF_INPUT_ID --json
article-flow work-session return RUN_ID --packet HANDOFF_SHA256 --file RETURNED_FILE --output-sha256 WORK_OUTPUT_SHA256 --observed-conversation WORK_URL --observed-model MODEL --observed-effort EFFORT --observed-label LABEL --json
~~~

The native gate and Work receipt hashes are private. Work's application label,
the handoff receipt, and the controller owner's source commit each record a
different part of the journey. Package attribution retains the bound Work
return evidence alongside the native verification records.

## Install and qualify

Use the normal `article-flow install` from the approved controller checkout on
JO. Verify Windows and WSL `context` agree on the source commit, shared capture
directory and intended publication repository after translating paths. Keep
existing run and configuration data. From both launchers run the manifest
check, `conformance`, and `doctor --scope release`. These checks cover native
controller behavior. Git attributes preserve the protected release input bytes
on both hosts. For Work acceptance, use the real signed-in conversation
to exchange a private fixture through the installed controller. Check exact
route and model observation, unchanged bytes on replay, a question-bound human
pause and continuation, and the native publish hold. Use a public article only
when it is already authorized and all release gates pass.
