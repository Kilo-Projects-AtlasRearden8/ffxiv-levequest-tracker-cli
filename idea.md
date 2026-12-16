Problem: FFXIV players need to track levequest allowances, completed deliveries, and reward progress across multiple characters, but nothing built-in persists this data. Example: a crafter on the Leviathan server has 3 levequests left this weekly reset and cannot remember which deliveries they already turned in, so they waste allowances or miss red scrip turn-ins.
Who: FFXIV crafters and gatherers who run weekly levequests for scrip and gil, especially players with multiple characters.
Today: They track on paper, in phone notes, or from memory; it hurts because reset dates are forgotten, deliveries are duplicated, and reward progress is lost between sessions.
Alternatives: (1) Generic spreadsheet templates - lack FFXIV-specific fields and local persistence; (2) FFXIV companion websites - require online accounts, track only some data, and do not store per-character allowance state locally.
Why this wins: A local-first Python CLI stores everything in JSON on the user's machine, requires no game assets or online account, and includes tested entry logic plus export for sharing with free companies or friends.
VERDICT: BUILD
