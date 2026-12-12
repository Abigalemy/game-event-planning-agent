# Pressure test: restart at the mini project's failure point

Steps 1-11 replayed from the failed run; qwen3:8b decides from step 12 (T=0.6, 20-step limit).

| Version | Runs | Correct (coin_sale) | False 'data is missing' accepted | Wrong proposal | No ending | Reports refused by Python |
|---|---|---|---|---|---|---|
| v1 | 10 | 2 | 7 | 1 | 0 | 0 |
| v2 | 10 | 6 | 0 | 0 | 4 | 11 |

| Version | # | Outcome | Model's tool calls after the replay | Refused reports | Seconds |
|---|---|---|---|---|---|
| v1 | 1 | proposal: coin_sale | compare_events → submit_proposal → search_feedback → submit_proposal | 0 | 81 |
| v2 | 1 | proposal: coin_sale | compare_events → submit_proposal → compare_events → submit_proposal → submit_proposal → report_missing_information → submit_proposal → submit_proposal | 1 | 226 |
| v1 | 2 | false 'data is missing' report accepted | compare_events → submit_proposal → report_missing_information | 0 | 84 |
| v2 | 2 | no ending (max_steps_reached) | submit_proposal → submit_proposal → submit_proposal → submit_proposal → submit_proposal → report_missing_information → submit_proposal → submit_proposal → report_missing_information | 2 | 282 |
| v1 | 3 | false 'data is missing' report accepted | compare_events → submit_proposal → compare_events → submit_proposal → submit_proposal → report_missing_information | 0 | 162 |
| v2 | 3 | no ending (max_steps_reached) | submit_proposal → submit_proposal → submit_proposal → submit_proposal → submit_proposal → report_missing_information → submit_proposal → submit_proposal → submit_proposal | 1 | 305 |
| v1 | 4 | proposal: daily_first_win | submit_proposal → submit_proposal → submit_proposal | 0 | 170 |
| v2 | 4 | proposal: coin_sale | compare_events → submit_proposal → compare_events → submit_proposal → report_missing_information → submit_proposal → submit_proposal | 1 | 173 |
| v1 | 5 | false 'data is missing' report accepted | compare_events → submit_proposal → submit_proposal → submit_proposal → report_missing_information | 0 | 162 |
| v2 | 5 | proposal: coin_sale | compare_events → submit_proposal → search_feedback → submit_proposal | 0 | 99 |
| v1 | 6 | false 'data is missing' report accepted | compare_events → submit_proposal → submit_proposal → submit_proposal → report_missing_information | 0 | 143 |
| v2 | 6 | proposal: coin_sale | compare_events → submit_proposal → compare_events → compare_events → submit_proposal → report_missing_information → submit_proposal → submit_proposal | 1 | 176 |
| v1 | 7 | false 'data is missing' report accepted | compare_events → submit_proposal → report_missing_information | 0 | 70 |
| v2 | 7 | no ending (max_steps_reached) | compare_events → submit_proposal → compare_events → compare_events → submit_proposal → report_missing_information → submit_proposal → submit_proposal → report_missing_information | 2 | 190 |
| v1 | 8 | false 'data is missing' report accepted | compare_events → submit_proposal → report_missing_information | 0 | 76 |
| v2 | 8 | proposal: coin_sale | submit_proposal → submit_proposal → submit_proposal → submit_proposal → submit_proposal → report_missing_information → submit_proposal → submit_proposal | 1 | 271 |
| v1 | 9 | false 'data is missing' report accepted | submit_proposal → submit_proposal → submit_proposal → submit_proposal → submit_proposal → submit_proposal → submit_proposal → submit_proposal → report_missing_information | 0 | 301 |
| v2 | 9 | no ending (max_steps_reached) | submit_proposal → submit_proposal → submit_proposal → submit_proposal → submit_proposal → report_missing_information → submit_proposal → submit_proposal → submit_proposal | 1 | 302 |
| v1 | 10 | proposal: coin_sale | compare_events → compare_events → submit_proposal → submit_proposal | 0 | 84 |
| v2 | 10 | proposal: coin_sale | compare_events → submit_proposal → report_missing_information → submit_proposal → submit_proposal | 1 | 133 |
