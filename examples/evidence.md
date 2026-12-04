# Evidence slice · Recover a source blob

**Decision: retain as a calibration example.** The artifact criterion is objective and the error is observable. A capable fresh agent solved it directly. There is no evidence here of a frontier capability gap or expert-level difficulty.

| Stage | Evidence and decision |
|---|---|
| Find | During development the authoring agent requested a document through an MCP tool. Reading only the first text block produced the literal acknowledgement `Action completed.`. A second inspection of the same response structure recovered the requested document. The needed data had already been returned. This was an agent-observed defect; there was no user complaint or historical human correction. |
| Extract | Start immediately before choosing a response field; stop at the acknowledgement. The later inspection diagnoses the error. Neither private documents nor the original session are distributed. |
| Reconstruct | Replay the same decision on a live public GitHub fetch of Roller's version.py. The unmodified tool response, including its Git blob ID, is in [version.json](recover-blobs/environment/receipts/version.json). A file manifest and three **synthetic** controls cover binary bytes, mixed line endings/Unicode and an empty file. Paths, encodings and required outputs are solver-visible. Expected identities and the reference implementation belong to the author. |
| Rollout | A fresh agent received only instruction.md, environment/ and host path translations. Its Windows PowerShell solution wrote four files. It self-checked their blob IDs. This host trial used a separate conversation with a shared filesystem and restricted reading instructions; it is distinct from a Harbor container trial. |
| Verify | A separate verifier image receives Harbor artifacts. The grader compares the exact file set and Git identities. The host replay exercises a partial answer, the observed wrong answer, a forged extra file and two ways to restore correct bytes. |

## Public tool exchange

1. The agent called `github_fetch_file` for `Valen-Team/Roller`, path `src/roller/version.py`. It saved the returned object unchanged and evaluated `response.content[0].text`.
2. Actual output: `Action completed.`
3. The agent inspected `response.structuredContent` in the saved object. The result contained the file text, UTF-8 encoding and blob ID `777f190df03d48e701d05325d5765e8d520ecaa4`. The receipt is a real public tool response. This exchange deliberately replayed the earlier decision and is identified as such. It is an excerpt, not a native historical session export.
4. Exclude the other discovery failure encountered during development: package installation failed on an unavailable network. It measures environment access rather than source recovery.

**Feedback incorporated.** Inspecting the normalized display alone lost the file even though the underlying tool had succeeded. The Find step now requires comparing the raw tool call and paired result with the normalized view. The public replay recovers the 22-byte source and rejects the acknowledgement. This repairs an evidence-handling rule without changing the benchmark rubric.
