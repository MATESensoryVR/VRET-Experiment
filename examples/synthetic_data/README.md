# Synthetic illustration only

[example.csv](example.csv) is a hand-specified parser fixture for a **proposed** schema. It is not a recording, participant, SDK export, validated output or application input. The six records illustrate a half-open presentation window, a valid target hit, a duplicate poll, a valid miss and tracking loss. `Timestamp` is an invented relative capture or marker time in microseconds. `Frame_ID` is an artificial frame index. Rows with `Event_Type=sample` are the only candidate samples.

Expected: four sample rows, three distinct sample times, two distinct valid observations, one valid hit and one valid miss. A duplicate shares its capture time but not its read frame. Blank AOI on invalid gaze is not a measured miss. No fixation count can be calculated. These artificial intervals do not describe the headset.

Do not replace this file with real data or attach real exports to this directory.
