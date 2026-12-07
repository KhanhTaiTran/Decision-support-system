# Sensitivity Analysis and Dominance Results

Reference output for **Chapter 4** and **Chapter 6**, generated directly from `data/rooms_sample.csv` (30 synthetic rooms) using `housing_dss.topsis.rank_rooms`.

## 1. Weight Sensitivity Across Preset Profiles (Budget = 4,000,000 VND; 24 Eligible Rooms)

| Rank | Balanced (20/20/20/20/20) | Budget-First (60/10/10/10/10) | Campus-Proximity (10/60/10/10/10) | Comfort & Space (10/10/35/20/25) |
| ---: | :--- | :--- | :--- | :--- |
| 1 | `R03` Campus View Studio (`0.7654`) | `R20` Shared House Room (`0.7123`) | `R03` Campus View Studio (`0.9351`) | `R03` Campus View Studio (`0.8504`) |
| 2 | `R11` Metro Apartment (`0.7384`) | `R17` Student Home (`0.6785`) | `R11` Metro Apartment (`0.9095`) | `R24` Bright Apartment (`0.7983`) |
| 3 | `R13` Willow Studio (`0.7140`) | `R27` Value Room (`0.6693`) | `R05` Lotus Apartment (`0.8726`) | `R13` Willow Studio (`0.7694`) |
| 4 | `R02` Cedar Room (`0.7136`) | `R06` Budget Corner (`0.6627`) | `R25` Campus Edge Room (`0.8715`) | `R11` Metro Apartment (`0.7655`) |
| 5 | `R05` Lotus Apartment (`0.7061`) | `R14` Compact Room (`0.6428`) | `R18` Station Room (`0.8217`) | `R05` Lotus Apartment (`0.7252`) |

Key observation:
- Under **Budget-First**, `R03` (4,000,000 VND) drops out of the Top 5 and low-cost rooms (`R20`, `R17`, `R27`, `R06`, `R14`) rise to the top.
- Under **Campus-Proximity**, `R03` (0.8 km), `R11` (1.2 km), `R05` (1.5 km), and `R25` (0.9 km) dominate.
- Under **Comfort & Space**, larger, well-equipped rooms (`R03`, `R24`, `R13`, `R11`) lead.

## 2. Budget Sensitivity (`Balanced` Profile)

| Max Budget (VND) | Eligible Rooms | Rank #1 | Rank #2 | Rank #3 |
| ---: | ---: | :--- | :--- | :--- |
| 3,000,000 | 14 | `R08` Garden Room (`0.7249`) | `R25` Campus Edge Room (`0.6650`) | `R21` Corner Studio (`0.6279`) |
| 4,000,000 | 24 | `R03` Campus View Studio (`0.7654`) | `R11` Metro Apartment (`0.7384`) | `R13` Willow Studio (`0.7140`) |
| 5,000,000 | 30 | `R03` Campus View Studio (`0.7653`) | `R07` Riverside Suite (`0.7550`) | `R11` Metro Apartment (`0.7274`) |

Key observation:
- Increasing budget from 4.0M to 5.0M admits `R07` (`4,500,000 VND`, 0.5 km, 30 m², 5/5 scores), which immediately takes #2 and slightly shifts `R03`'s relative closeness score (`0.7654` → `0.7653`) because the ideal/normalized candidate set changed.

## 3. Dominated Rooms Consistency Check (All 30 Rooms)

Four rooms in `data/rooms_sample.csv` are equal or worse on every criterion than a dominating room (`docs/data-validation.md`). Across all four preset profiles, every dominated room ranks strictly lower than its dominating counterpart:

| Dominated → Dominating | Balanced | Budget-First | Campus-Proximity | Comfort & Space |
| :--- | :--- | :--- | :--- | :--- |
| `R15` → `R03` | #6 (`0.7049`) < #1 (`0.7653`) | #25 (`0.3837`) < #23 (`0.4378`) | #4 (`0.9064`) < #2 (`0.9267`) | #12 (`0.6283`) < #4 (`0.7541`) |
| `R23` → `R06` | #29 (`0.3025`) < #27 (`0.3443`) | #9 (`0.6855`) < #3 (`0.7151`) | #28 (`0.1703`) < #27 (`0.2244`) | #29 (`0.2339`) < #27 (`0.2666`) |
| `R22` → `R07` | #5 (`0.7082`) < #2 (`0.7550`) | #29 (`0.2954`) < #27 (`0.3586`) | #5 (`0.8950`) < #1 (`0.9350`) | #3 (`0.7859`) < #1 (`0.8225`) |
| `R10` → `R08` | #15 (`0.5989`) < #13 (`0.6473`) | #15 (`0.6101`) < #13 (`0.6456`) | #16 (`0.6672`) < #14 (`0.7103`) | #18 (`0.5046`) < #15 (`0.5902`) |
