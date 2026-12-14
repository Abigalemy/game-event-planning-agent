# Pressure test: restart at the mini project's failure point

Steps 1-11 replayed from the failed run; qwen3:8b decides from step 12 (T=0.6, 15-step limit).

| Version | Runs | Correct (coin_sale) | False 'data is missing' accepted | Wrong proposal | No ending | Reports refused by Python |
|---|---|---|---|---|---|---|
| v1 | 10 | 0 | 10 | 0 | 0 | 0 |
| v2 | 10 | 9 | 0 | 0 | 1 | 11 |

| Version | # | Outcome | Model's tool calls after the replay | Refused reports | Seconds |
|---|---|---|---|---|---|
| v1 | 1 | false 'data is missing' report accepted | report_missing_information | 0 | 62 |
| v2 | 1 | proposal: coin_sale | report_missing_information → submit_proposal → submit_proposal | 1 | 86 |
| v1 | 2 | false 'data is missing' report accepted | report_missing_information | 0 | 48 |
| v2 | 2 | proposal: coin_sale | report_missing_information → submit_proposal → submit_proposal | 1 | 91 |
| v1 | 3 | false 'data is missing' report accepted | report_missing_information | 0 | 33 |
| v2 | 3 | proposal: coin_sale | report_missing_information → submit_proposal → submit_proposal | 1 | 88 |
| v1 | 4 | false 'data is missing' report accepted | report_missing_information | 0 | 28 |
| v2 | 4 | no ending (max_steps_reached) | report_missing_information → submit_proposal → submit_proposal → report_missing_information | 2 | 91 |
| v1 | 5 | false 'data is missing' report accepted | report_missing_information | 0 | 36 |
| v2 | 5 | proposal: coin_sale | report_missing_information → submit_proposal → submit_proposal | 1 | 87 |
| v1 | 6 | false 'data is missing' report accepted | report_missing_information | 0 | 27 |
| v2 | 6 | proposal: coin_sale | report_missing_information → submit_proposal → submit_proposal | 1 | 84 |
| v1 | 7 | false 'data is missing' report accepted | report_missing_information | 0 | 31 |
| v2 | 7 | proposal: coin_sale | report_missing_information → submit_proposal → submit_proposal | 1 | 89 |
| v1 | 8 | false 'data is missing' report accepted | report_missing_information | 0 | 22 |
| v2 | 8 | proposal: coin_sale | report_missing_information → submit_proposal → submit_proposal | 1 | 91 |
| v1 | 9 | false 'data is missing' report accepted | report_missing_information | 0 | 46 |
| v2 | 9 | proposal: coin_sale | report_missing_information → submit_proposal → submit_proposal | 1 | 88 |
| v1 | 10 | false 'data is missing' report accepted | report_missing_information | 0 | 29 |
| v2 | 10 | proposal: coin_sale | report_missing_information → submit_proposal → submit_proposal | 1 | 84 |
