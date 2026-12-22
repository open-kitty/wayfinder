Probe files of Operation Crossroads

Scripts, definitions, transcripts and result files kept from the research session's scratch
space, as files and not as pages. Markdown was renamed to .txt. Nothing here is architecture.

What was not kept: the scratch worktrees and virtual environments of Core, work directories
of the journeys and experiments, repositories that probes created and discarded, and raw
outputs over about 600 KiB. Scripts and READMEs here still name those paths, so not every
script runs as it stands. Each experiment's record says how it was run.

Transcripts and logs: the journey transcripts, the experiments' logs and every output that
sat in a directory named out are in one archive, transcripts-and-logs.tar.gz, with their
paths as the records cite them (journeys/out/<journey>/<label>/transcript.txt, x-d/breaks.log,
trace-places-landing-composition/x/x4.log and so on). transcripts-and-logs.index.txt lists
every member. They are archived because this repository ignores *.log and directories named
out, so as plain files they would have been left out of the commit without notice. That is
what happened in the first versions of this pull request.

Trace scratch: the definitions, helper scripts and raw outputs of the four code traces that
no page cites by path are in a second archive, trace-scratch.tar.gz, with
trace-scratch.index.txt listing every member. The few trace files a page cites stay as plain
files under trace-*/.

Personal names were replaced by roles or labels (see mining/REDACTION.txt).

The JSON files under x-a/x-e/ are written one row or one key to a line; their content is
unchanged. Two large result files of that measurement that no page cited were not kept;
their figures are in the .txt results beside them and in the experiment's record.
