# Shanghai Port FC (SIPG) Club-Grade Technical R&D Report (v2.0)
## Part 1: Game-Model Decision Tools & Broadcast Video Cues

Prepared by: Tactical Analytics & R&D Portfolio (`TL-tactics`)  
Reference Date: December 15, 2026  
Scope: 2026-27 AFC Champions League Elite (MD1-MD6), 2026 CFA Cup Final (Suzhou 5-1), 2026 CFA Cup Semifinal (Guoan 2-0), and 2026 CSL R19 (Yuxi 2-2)

## Executive Brief

Shanghai Port FC's (SIPG) late-2026 schedule produced a sharp five-day tactical contrast. On December 1, SIPG lost 1-2 away at Pohang Steelers despite holding 60% possession (0 Opta Big Chances, 0.72 npxG). Five days later in Suzhou, the same coaching staff and core squad defeated Yunnan Yukun 5-1 in the CFA Cup Final on 57% possession (7 Big Chances, 3.84 xG). Across MD1-MD6 of the 2026-27 ACLE league phase, SIPG scored 17 goals and conceded 13 (3W-1D-2L, 10 points, +4 GD, 0 clean sheets).

Part 1 isolates the spatial and body-orientation cues separating SIPG's productive transition matches from its high-possession stalemates, translating those patterns into touchline and training-ground decision rules.

## 1. Possession-Regime Split & The Sterility Delta

Across MD1-MD6 of the 2026-27 ACLE, SIPG's attacking efficiency did not scale with ball possession. We define the Sterility Delta as:

`Sterility Delta (pp) = Possession (%) - Box-Touch Share (%)`

where `Box-Touch Share = SIPG Box Touches / (SIPG Box Touches + Opponent Box Touches) * 100`. Grouping the six continental matches by possession tier reveals a stark performance split between matches at or below 55.0% possession and matches at or above 60.0% possession:

| Regime | Matches (n) | Record & Points | Avg Poss. | Total Passes | Box Touches | Passes / Box Touch | Passes / Goal | Big Chances | Avg Sterility Delta |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **<= 55.0% Vertical Transition** | 3 (MD1, MD4, MD5) | 3W-0D-0L (9/9 pts) | 51.67% | 1,480 | 67 | 22.09 | 113.85 | 13 | -2.77 pp |
| **>= 60.0% Sterility Trap** | 3 (MD2, MD3, MD6) | 0W-1D-2L (1/9 pts) | 63.00% | 1,654 | 60 | 27.57 | 413.50 | 6 | +16.10 pp |

Moving from the <= 55.0% regime into the >= 60.0% regime inflated SIPG's circulation cost from 113.85 passes per goal to 413.50 passes per goal (a 3.63x increase), while points per match dropped from 3.00 to 0.33.

Against K League 1 mid-blocks (Daejeon Hana Citizen on MD2, 64% possession, 1-1; Pohang Steelers on MD6, 60% possession, 1-2), SIPG averaged 62.0% possession and completed 919 of 1,084 passes. Yet Sterility Delta climbed to +18.6 pp against Daejeon (exact: +18.55 pp) and +18.3 pp at Pohang (exact: +18.33 pp), with 61.4% of accurate passes in Pohang (261 of 425) occurring inside SIPG's own half.

## 2. Actionable Game-Model Decision Tools

Because proprietary optical tracking is unavailable for these fixtures, the decision rules below rely strictly on event-feed thresholds and broadcast-observable spatial cues.

| Tactical Dimension | Green-Zone Target | Red-Flag Trigger | Live Staff / Pitch Action |
| :--- | :--- | :--- | :--- |
| **Own-Half Pass Share** | At or below 45% of accurate passes in own half (Suzhou: 39.5%) | Above 55% own-half pass share by 25' (Pohang: 61.4%) | Drop one Inside-10 (Liu Zhurun or Vital) into the half-space pocket to break central cover shadows. |
| **Circulation Cost** | At or below 22.0 passes per box touch (Suzhou: 10.30) | Above 28.0 passes per box touch (Pohang: 33.53; Daejeon: 38.73) | Break U-shaped circulation with direct diagonal progression behind the opposing wing-back. |
| **Sterility Delta** | At or below +5.0 pp | Above +15.0 pp sustained through 30' (Pohang: +18.3 pp) | Shift flat 3-4-3 front three into 3-4-2-1 box midfield; push wing-backs onto the opposing last line. |
| **Rest-Defense Band** | Compact 3+2 or 2+3 central shield behind ball | Single-CB isolation with wide unguarded channel void (Pohang 23') | Anchor a natural #6 (Zhang Yuan or Jean-Claude in DM) behind the advancing #8 (Vital or Melendo). |
| **2nd-Phase Set-Piece Edge** | Weak-side wing-back closes corner-arc rebounder immediately | Wide unpressed flank pocket after clearance (Pohang 18') | Assign ball-far #10 or #8 to sprint-close the corner-arc receiver before cross delivery. |
| **Booked-Pivot Exploit** | Immediate Zone 14 vertical feed after opposing #6 caution | Failure to test booked #6 in central corridor | Instruct Vital and Melendo to receive head-up in Zone 14 and trigger blind-side runs (Suzhou 32'). |

## 3. Broadcast Biomechanics & The 120-Hour Controlled Comparison

### 3.1 Closed-Hip Reception Vulnerability (Pohang 21:54-22:03, Goal 2)
Broadcast footage of Pohang's second goal illustrates the structural risk of deploying central defensive midfielder Kodjo Jean-Claude (5.2 FotMob rating) as an emergency right centre-back in a high line. Specialist outside centre-backs (Tyias Browning, Umidjan Yusup, Wei Zhen) typically drop half a step before receiving a square pass so their hips open downfield, keeping both the touchline wing-back and the interior pivot in peripheral view. At 21:54, Jean-Claude stepped toward the ball with a closed, touchline-facing hip posture and no forward sightline. Pohang midfielder Kento Nishiya read the closed body shape, stepped out of the flat four to intercept the interior pass, and triggered a 3v1 break down the unguarded right defensive channel.

### 3.2 Weak-Side Blind-Shoulder Failure (Pohang 17:49-17:56, Goal 1)
Five minutes earlier (17:49), after a second-phase set-piece clearance, six SIPG defenders collapsed toward the penalty spot while RWB Yang Xi tucked narrow, leaving Wanderson unpressed in a wide left-flank pocket. At 17:53, Jeon Min-kwang attacked LWB Li Shuai's blind shoulder at the far post while central defenders Wei Zhen and Umidjan squared their chests toward the ball without scanning behind them, allowing An Jae-joon to head home unmarked.

### 3.3 The 120-Hour Controlled Comparison (Dec 1 Pohang vs Dec 6 Suzhou)

| Controlled Dimension (120h Apart) | Dec 1: Pohang 2-1 SIPG (ACLE MD6) | Dec 6: SIPG 5-1 Yunnan (CFA Cup Final) | Structural Shift |
| :--- | :---: | :---: | :--- |
| **Base Shape & Back Three** | Flat 3-4-3 (Jean Claude, Wei, Umidjan) | Box 3-4-2-1 (Wei, Browning, Umidjan) | Natural CBs restored open-hip progression and central sweep cover |
| **Zone 14 / Half-Space Engine** | Front 3 pinned 3v5; Zone 14 empty | Liu Zhurun (8.9) + Ampem (8.5) inside-10s | Unlocked Vital (9.0) and Melendo (8.5) vertical feeds |
| **Possession & Total Passes** | 60% (503 passes, 425 acc, 84%) | 57% (443 passes, 392 acc, 88%) | 60 fewer passes; +4 pp higher pass accuracy |
| **Own-Half vs Opp-Half Passes** | 261 Own (61.4%) / 164 Opp (38.6%) | 155 Own (39.5%) / 237 Opp (60.5%) | +21.9 pp territorial shift into opposition half |
| **Long-Ball Accuracy & Box Touches** | 55% long balls / 15 box touches | 73% long balls / 43 box touches | 33.53 to 10.30 passes per box touch (3.26x faster) |
| **Shots (In Box) & Big Chances** | 9 shots (4 in) / 0-6 Big Chances | 27 shots (19 in) / 7-0 Big Chances | +13 net Big Chance swing in five days |
