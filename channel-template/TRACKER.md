# Tracker

## Edit queue (your priorities, in order)
1. …

`python ../yt-toolkit/pipeline/pipeline_status.py --write` refreshes the block below from files on disk +
`data/pipeline_projects.json` (manual steps: approved, uploaded, subs, A/B, scheduled, Shorts, next).
A project with `"done": true` moves to the "Already edited + published" table: **check it before planning anything.**

`data/pipeline_projects.json` entry:
```json
{"name": "Game X co-op ep 1", "folder": "projects/GameX_ep1", "vids": ["VIDEO_ID"],
 "approved": false, "uploaded": "", "scheduled": "", "shorts": "", "next": "write STORY.md", "done": false}
```
