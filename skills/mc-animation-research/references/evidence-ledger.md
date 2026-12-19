# Evidence ledger

Use one row per work and keep machine evidence separate from human review.

| field | meaning |
|---|---|
| `work_id` | stable local ID such as `W01` |
| `source_url` | original link, kept in the private project |
| `media_path` | local source file |
| `duration_s` | manifest duration, not the last text timestamp |
| `timebase` | PTS source and extraction method |
| `sheets` | navigation coverage |
| `cut_windows` | candidate windows inspected at original size |
| `chapters` | status plus evidence link |
| `shots` | status and camera-language notes |
| `sound` | signal, ASR hypothesis, or listening status |
| `transfer_functions` | method extracted for original use |
| `copy_risks` | names, order, dialogue, world rules, or visual signatures to avoid |

A row is complete only when every non-empty claim has an evidence link or is explicitly marked `待核`.
