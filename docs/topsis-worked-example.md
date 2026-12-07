# TOPSIS Worked Example (3-Room Mathematical Benchmark)

Reference benchmark for **Chapter 4** and **NFR-04** (`tests/test_topsis.py`).  
All values are verified against `housing_dss.topsis.rank_rooms` using the first three rooms from `data/rooms_sample.csv`.

## 1. Candidate Rooms and Weights

| Room ID | Name | Monthly Cost (VND, Cost) | Distance (km, Cost) | Area (m², Benefit) | Security (1–5, Benefit) | Amenities (1–5, Benefit) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| `R01` | Maple Studio | 2,500,000 | 4.5 | 18 | 3 | 3 |
| `R02` | Cedar Room | 3,200,000 | 2.0 | 22 | 4 | 4 |
| `R03` | Campus View Studio | 4,000,000 | 0.8 | 26 | 5 | 5 |

Selected weights:

$$w = [0.35,\; 0.25,\; 0.15,\; 0.15,\; 0.10] \quad (\text{sum} = 1.00)$$

## 2. Step 1 — Decision Matrix $X$ and Column Norms

$$\|x_j\|_2 = \sqrt{\sum_{i=1}^{3} x_{ij}^2}$$

- Monthly cost: $\sqrt{2{,}500{,}000^2 + 3{,}200{,}000^2 + 4{,}000{,}000^2} = 5{,}700{,}000.000000$
- Distance: $\sqrt{4.5^2 + 2.0^2 + 0.8^2} = \sqrt{24.89} \approx 4.988988$
- Area: $\sqrt{18^2 + 22^2 + 26^2} = \sqrt{1484} \approx 38.522721$
- Security: $\sqrt{3^2 + 4^2 + 5^2} = \sqrt{50} \approx 7.071068$
- Amenities: $\sqrt{3^2 + 4^2 + 5^2} = \sqrt{50} \approx 7.071068$

## 3. Step 2 — Vector-Normalized Matrix $R$ ($r_{ij} = x_{ij} / \|x_j\|_2$)

| Room ID | Cost ($r_{i1}$) | Distance ($r_{i2}$) | Area ($r_{i3}$) | Security ($r_{i4}$) | Amenities ($r_{i5}$) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `R01` | 0.438596 | 0.901987 | 0.467257 | 0.424264 | 0.424264 |
| `R02` | 0.561404 | 0.400883 | 0.571092 | 0.565685 | 0.565685 |
| `R03` | 0.701754 | 0.160353 | 0.674926 | 0.707107 | 0.707107 |

## 4. Step 3 — Weighted Normalized Matrix $V$ ($v_{ij} = r_{ij} \cdot w_j$)

| Room ID | Cost ($v_{i1}$) | Distance ($v_{i2}$) | Area ($v_{i3}$) | Security ($v_{i4}$) | Amenities ($v_{i5}$) |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `R01` | 0.153509 | 0.225497 | 0.070089 | 0.063640 | 0.042426 |
| `R02` | 0.196491 | 0.100221 | 0.085664 | 0.084853 | 0.056569 |
| `R03` | 0.245614 | 0.040088 | 0.101239 | 0.106066 | 0.070711 |

## 5. Step 4 — Ideal ($A^+$) and Anti-Ideal ($A^-$) Solutions

- **Cost criteria** (`monthly_cost_vnd`, `distance_km`): $A^+$ uses `min`, $A^-$ uses `max`.
- **Benefit criteria** (`area_m2`, `security_score`, `amenities_score`): $A^+$ uses `max`, $A^-$ uses `min`.

| Solution | Cost | Distance | Area | Security | Amenities |
| :--- | ---: | ---: | ---: | ---: | ---: |
| $A^+$ | 0.153509 | 0.040088 | 0.101239 | 0.106066 | 0.070711 |
| $A^-$ | 0.245614 | 0.225497 | 0.070089 | 0.063640 | 0.042426 |

## 6. Step 5 & 6 — Euclidean Distances and Closeness Score $C_i$

$$D_i^+ = \sqrt{\sum_{j=1}^{5}(v_{ij} - v_j^+)^2}, \qquad D_i^- = \sqrt{\sum_{j=1}^{5}(v_{ij} - v_j^-)^2}, \qquad C_i = \frac{D_i^-}{D_i^+ + D_i^-}$$

| Rank | Room ID | Room Name | $D_i^+$ | $D_i^-$ | $C_i$ (6 d.p.) | $C_i$ (4 d.p. UI) |
| ---: | :--- | :--- | ---: | ---: | ---: | ---: |
| 1 | `R03` | Campus View Studio | 0.092105 | 0.194799 | 0.678969 | 0.6790 |
| 2 | `R02` | Cedar Room | 0.079724 | 0.137839 | 0.633558 | 0.6336 |
| 3 | `R01` | Maple Studio | 0.194799 | 0.092105 | 0.321031 | 0.3210 |
