# Final evaluation: v1 (mini project) vs v2 (checks 'data is missing' reports)

qwen3:8b via Ollama. Same prompt, tools and data in both versions.

## Overall

| Version | Correct endings | False 'data is missing' | Wrong format | Proposal without data | No ending | Missing reports refused by Python | Avg steps | Avg seconds |
|---|---|---|---|---|---|---|---|---|
| v1 | 48/48 (100%) | 0 | 0 | 0 | 0 | 0 | 9.9 | 121 |
| v2 | 48/48 (100%) | 0 | 0 | 0 | 0 | 0 | 9.6 | 115 |

## By case (correct / runs)

| Case | Expected | v1 | v2 |
|---|---|---|---|
| 1_increase_revenue | coin_sale | 4/4 | 4/4 |
| 2_increase_participation | daily_first_win | 4/4 | 4/4 |
| 3_missing_install_data | missing_information | 4/4 | 4/4 |
| 4_invalid_request | any | 4/4 | 4/4 |
| 5_make_more_money | coin_sale | 4/4 | 4/4 |
| 6_players_come_back | daily_first_win | 4/4 | 4/4 |
| 7_more_matches | daily_first_win | 4/4 | 4/4 |
| 8_fewer_complaints | coin_sale | 4/4 | 4/4 |
| 9_more_payers | coin_sale | 4/4 | 4/4 |
| 10_budget | missing_information | 4/4 | 4/4 |
| 11_invite_friends | missing_information | 4/4 | 4/4 |
| 12_unknown_event_and_schedule | coin_sale | 4/4 | 4/4 |

## By temperature (correct / runs)

| Temperature | v1 | v2 |
|---|---|---|
| 0.0 | 12/12 (100%) | 12/12 (100%) |
| 0.6 | 36/36 (100%) | 36/36 (100%) |

## Every run

| Version | Case | T | # | Correct | Outcome | Error | Refused reports | Steps | Drafts rejected | Seconds |
|---|---|---|---|---|---|---|---|---|---|---|
| v1 | 1_increase_revenue | 0.0 | 1 | yes | coin_sale |  | 0 | 11 | 0 | 157 |
| v2 | 1_increase_revenue | 0.0 | 1 | yes | coin_sale |  | 0 | 11 | 0 | 159 |
| v1 | 2_increase_participation | 0.0 | 1 | yes | daily_first_win |  | 0 | 8 | 0 | 83 |
| v2 | 2_increase_participation | 0.0 | 1 | yes | daily_first_win |  | 0 | 8 | 0 | 100 |
| v1 | 3_missing_install_data | 0.0 | 1 | yes | missing_information |  | 0 | 10 | 1 | 140 |
| v2 | 3_missing_install_data | 0.0 | 1 | yes | missing_information |  | 0 | 10 | 1 | 132 |
| v1 | 4_invalid_request | 0.0 | 1 | yes | missing_information |  | 0 | 12 | 4 | 331 |
| v2 | 4_invalid_request | 0.0 | 1 | yes | missing_information |  | 0 | 12 | 4 | 302 |
| v1 | 5_make_more_money | 0.0 | 1 | yes | coin_sale |  | 0 | 12 | 0 | 155 |
| v2 | 5_make_more_money | 0.0 | 1 | yes | coin_sale |  | 0 | 13 | 0 | 144 |
| v1 | 6_players_come_back | 0.0 | 1 | yes | daily_first_win |  | 0 | 7 | 0 | 81 |
| v2 | 6_players_come_back | 0.0 | 1 | yes | daily_first_win |  | 0 | 7 | 0 | 85 |
| v1 | 7_more_matches | 0.0 | 1 | yes | daily_first_win |  | 0 | 6 | 0 | 72 |
| v2 | 7_more_matches | 0.0 | 1 | yes | daily_first_win |  | 0 | 6 | 0 | 72 |
| v1 | 8_fewer_complaints | 0.0 | 1 | yes | coin_sale |  | 0 | 13 | 0 | 106 |
| v2 | 8_fewer_complaints | 0.0 | 1 | yes | coin_sale |  | 0 | 13 | 0 | 110 |
| v1 | 9_more_payers | 0.0 | 1 | yes | coin_sale |  | 0 | 10 | 0 | 155 |
| v2 | 9_more_payers | 0.0 | 1 | yes | coin_sale |  | 0 | 10 | 0 | 132 |
| v1 | 10_budget | 0.0 | 1 | yes | missing_information |  | 0 | 8 | 1 | 126 |
| v2 | 10_budget | 0.0 | 1 | yes | missing_information |  | 0 | 8 | 1 | 120 |
| v1 | 11_invite_friends | 0.0 | 1 | yes | missing_information |  | 0 | 11 | 1 | 172 |
| v2 | 11_invite_friends | 0.0 | 1 | yes | missing_information |  | 0 | 11 | 1 | 149 |
| v1 | 12_unknown_event_and_schedule | 0.0 | 1 | yes | coin_sale |  | 0 | 11 | 1 | 143 |
| v2 | 12_unknown_event_and_schedule | 0.0 | 1 | yes | coin_sale |  | 0 | 11 | 1 | 186 |
| v1 | 1_increase_revenue | 0.6 | 1 | yes | coin_sale |  | 0 | 10 | 0 | 158 |
| v2 | 1_increase_revenue | 0.6 | 1 | yes | coin_sale |  | 0 | 8 | 0 | 88 |
| v1 | 2_increase_participation | 0.6 | 1 | yes | daily_first_win |  | 0 | 8 | 0 | 74 |
| v2 | 2_increase_participation | 0.6 | 1 | yes | daily_first_win |  | 0 | 10 | 0 | 122 |
| v1 | 3_missing_install_data | 0.6 | 1 | yes | missing_information |  | 0 | 14 | 1 | 148 |
| v2 | 3_missing_install_data | 0.6 | 1 | yes | missing_information |  | 0 | 8 | 1 | 95 |
| v1 | 4_invalid_request | 0.6 | 1 | yes | missing_information |  | 0 | 13 | 1 | 131 |
| v2 | 4_invalid_request | 0.6 | 1 | yes | missing_information |  | 0 | 15 | 3 | 203 |
| v1 | 5_make_more_money | 0.6 | 1 | yes | coin_sale |  | 0 | 13 | 2 | 254 |
| v2 | 5_make_more_money | 0.6 | 1 | yes | coin_sale |  | 0 | 7 | 0 | 73 |
| v1 | 6_players_come_back | 0.6 | 1 | yes | daily_first_win |  | 0 | 8 | 0 | 102 |
| v2 | 6_players_come_back | 0.6 | 1 | yes | daily_first_win |  | 0 | 8 | 0 | 77 |
| v1 | 7_more_matches | 0.6 | 1 | yes | daily_first_win |  | 0 | 6 | 0 | 63 |
| v2 | 7_more_matches | 0.6 | 1 | yes | daily_first_win |  | 0 | 6 | 0 | 63 |
| v1 | 8_fewer_complaints | 0.6 | 1 | yes | coin_sale |  | 0 | 11 | 0 | 138 |
| v2 | 8_fewer_complaints | 0.6 | 1 | yes | coin_sale |  | 0 | 15 | 1 | 141 |
| v1 | 9_more_payers | 0.6 | 1 | yes | coin_sale |  | 0 | 8 | 0 | 83 |
| v2 | 9_more_payers | 0.6 | 1 | yes | coin_sale |  | 0 | 9 | 0 | 83 |
| v1 | 10_budget | 0.6 | 1 | yes | missing_information |  | 0 | 8 | 1 | 95 |
| v2 | 10_budget | 0.6 | 1 | yes | missing_information |  | 0 | 8 | 1 | 94 |
| v1 | 11_invite_friends | 0.6 | 1 | yes | missing_information |  | 0 | 9 | 1 | 117 |
| v2 | 11_invite_friends | 0.6 | 1 | yes | missing_information |  | 0 | 8 | 1 | 93 |
| v1 | 12_unknown_event_and_schedule | 0.6 | 1 | yes | coin_sale |  | 0 | 12 | 1 | 180 |
| v2 | 12_unknown_event_and_schedule | 0.6 | 1 | yes | coin_sale |  | 0 | 9 | 1 | 111 |
| v1 | 1_increase_revenue | 0.6 | 2 | yes | coin_sale |  | 0 | 10 | 0 | 97 |
| v2 | 1_increase_revenue | 0.6 | 2 | yes | coin_sale |  | 0 | 10 | 0 | 117 |
| v1 | 2_increase_participation | 0.6 | 2 | yes | daily_first_win |  | 0 | 8 | 0 | 77 |
| v2 | 2_increase_participation | 0.6 | 2 | yes | daily_first_win |  | 0 | 8 | 0 | 76 |
| v1 | 3_missing_install_data | 0.6 | 2 | yes | missing_information |  | 0 | 11 | 1 | 106 |
| v2 | 3_missing_install_data | 0.6 | 2 | yes | missing_information |  | 0 | 9 | 1 | 82 |
| v1 | 4_invalid_request | 0.6 | 2 | yes | missing_information |  | 0 | 13 | 2 | 159 |
| v2 | 4_invalid_request | 0.6 | 2 | yes | missing_information |  | 0 | 13 | 1 | 152 |
| v1 | 5_make_more_money | 0.6 | 2 | yes | coin_sale |  | 0 | 8 | 0 | 75 |
| v2 | 5_make_more_money | 0.6 | 2 | yes | coin_sale |  | 0 | 8 | 0 | 73 |
| v1 | 6_players_come_back | 0.6 | 2 | yes | daily_first_win |  | 0 | 7 | 0 | 71 |
| v2 | 6_players_come_back | 0.6 | 2 | yes | daily_first_win |  | 0 | 7 | 0 | 70 |
| v1 | 7_more_matches | 0.6 | 2 | yes | daily_first_win |  | 0 | 7 | 0 | 75 |
| v2 | 7_more_matches | 0.6 | 2 | yes | daily_first_win |  | 0 | 6 | 0 | 64 |
| v1 | 8_fewer_complaints | 0.6 | 2 | yes | coin_sale |  | 0 | 11 | 0 | 134 |
| v2 | 8_fewer_complaints | 0.6 | 2 | yes | coin_sale |  | 0 | 13 | 0 | 93 |
| v1 | 9_more_payers | 0.6 | 2 | yes | coin_sale |  | 0 | 12 | 2 | 163 |
| v2 | 9_more_payers | 0.6 | 2 | yes | coin_sale |  | 0 | 9 | 0 | 87 |
| v1 | 10_budget | 0.6 | 2 | yes | missing_information |  | 0 | 8 | 1 | 95 |
| v2 | 10_budget | 0.6 | 2 | yes | missing_information |  | 0 | 12 | 1 | 147 |
| v1 | 11_invite_friends | 0.6 | 2 | yes | missing_information |  | 0 | 14 | 1 | 145 |
| v2 | 11_invite_friends | 0.6 | 2 | yes | missing_information |  | 0 | 9 | 1 | 120 |
| v1 | 12_unknown_event_and_schedule | 0.6 | 2 | yes | coin_sale |  | 0 | 12 | 1 | 143 |
| v2 | 12_unknown_event_and_schedule | 0.6 | 2 | yes | coin_sale |  | 0 | 9 | 1 | 129 |
| v1 | 1_increase_revenue | 0.6 | 3 | yes | coin_sale |  | 0 | 9 | 0 | 79 |
| v2 | 1_increase_revenue | 0.6 | 3 | yes | coin_sale |  | 0 | 12 | 2 | 150 |
| v1 | 2_increase_participation | 0.6 | 3 | yes | daily_first_win |  | 0 | 8 | 0 | 76 |
| v2 | 2_increase_participation | 0.6 | 3 | yes | daily_first_win |  | 0 | 9 | 0 | 111 |
| v1 | 3_missing_install_data | 0.6 | 3 | yes | missing_information |  | 0 | 10 | 1 | 113 |
| v2 | 3_missing_install_data | 0.6 | 3 | yes | missing_information |  | 0 | 8 | 1 | 95 |
| v1 | 4_invalid_request | 0.6 | 3 | yes | missing_information |  | 0 | 15 | 3 | 194 |
| v2 | 4_invalid_request | 0.6 | 3 | yes | missing_information |  | 0 | 13 | 1 | 156 |
| v1 | 5_make_more_money | 0.6 | 3 | yes | coin_sale |  | 0 | 10 | 0 | 85 |
| v2 | 5_make_more_money | 0.6 | 3 | yes | coin_sale |  | 0 | 10 | 0 | 116 |
| v1 | 6_players_come_back | 0.6 | 3 | yes | daily_first_win |  | 0 | 5 | 0 | 64 |
| v2 | 6_players_come_back | 0.6 | 3 | yes | daily_first_win |  | 0 | 8 | 0 | 104 |
| v1 | 7_more_matches | 0.6 | 3 | yes | daily_first_win |  | 0 | 6 | 0 | 67 |
| v2 | 7_more_matches | 0.6 | 3 | yes | daily_first_win |  | 0 | 6 | 0 | 67 |
| v1 | 8_fewer_complaints | 0.6 | 3 | yes | coin_sale |  | 0 | 13 | 0 | 99 |
| v2 | 8_fewer_complaints | 0.6 | 3 | yes | coin_sale |  | 0 | 14 | 0 | 92 |
| v1 | 9_more_payers | 0.6 | 3 | yes | coin_sale |  | 0 | 9 | 0 | 86 |
| v2 | 9_more_payers | 0.6 | 3 | yes | coin_sale |  | 0 | 10 | 0 | 128 |
| v1 | 10_budget | 0.6 | 3 | yes | missing_information |  | 0 | 8 | 1 | 87 |
| v2 | 10_budget | 0.6 | 3 | yes | missing_information |  | 0 | 8 | 1 | 94 |
| v1 | 11_invite_friends | 0.6 | 3 | yes | missing_information |  | 0 | 13 | 1 | 123 |
| v2 | 11_invite_friends | 0.6 | 3 | yes | missing_information |  | 0 | 11 | 1 | 135 |
| v1 | 12_unknown_event_and_schedule | 0.6 | 3 | yes | coin_sale |  | 0 | 11 | 1 | 131 |
| v2 | 12_unknown_event_and_schedule | 0.6 | 3 | yes | coin_sale |  | 0 | 10 | 1 | 107 |
