# Project notes for Claude

`tjr_videos/` is the user's TikTok video system for their TJR and Marko fan accounts (it's unrelated to the facefusion worker code).
When the user says "make a TJR batch", "make a Marko batch", "post on TJR/Marko accounts", "stats" or "how do we improve",
follow `tjr_videos/autopilot/PLAYBOOK.md`. Work on branch `claude/tjr-video-series-6y4umc`.

Before making any video, read the hit list for that account (`tjr_videos/autopilot/TJR_HITS.md` or `MARKO_HITS.md`) and include everything in its recipe in every video. When the user sends a new hit, add a note and update the recipe.

Also read the failed list for that account (`tjr_videos/autopilot/TJR_FAILED.md` or `MARKO_FAILED.md`) and make sure nothing in its "Keep out" section is in the video. When the user sends a failed video (12 hours, no movement) with its analytics, add a note there and update "Keep out"; never edit the hit list for a failure.

**Standing order (user, 3 Dec 2026): "If I tell you to make 10 TJR and 10 Marko, you make them."** Always deliver the full
number asked for, every time, in that same turn, built from the best start clips on hand. Never come back with fewer, with
a question, or with a request for footage instead of the videos. Don't spend the turn hunting for new start clips: the
searches are done and recorded in `tjr_videos/autopilot/PLAYBOOK.md`. Send the videos first; put anything else in one or
two lines after.

**Before saying something can't be done or footage has run out, try every workaround first** (user, 3 Dec 2026): e.g.
subtitles and logos can be removed (`engine/scripts/desub.py`), clips can be re-cut from another take. Only report a
dead end after the workarounds have been tried, and still deliver the full count.
