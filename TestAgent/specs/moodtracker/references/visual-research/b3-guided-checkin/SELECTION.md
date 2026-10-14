# SELECTION: b3-guided-checkin

- trigger: user asked (2026-10-14 — "Tại sao không dùng pinterest-scout để nghiên cứu?")
- collected: 2026-10-14 · queries: `wellness onboarding flow mobile` + `daily check-in app ui calm` (12 each) → merged 19, pools deleted
- contact sheet: `images/contact_sheet.png` (5-col, file-sorted = index order)

| File | pin_url | informs | Verdict | Reason |
|------|---------|---------|---------|--------|
| guided_01_3870349675276753.jpg | https://www.pinterest.com/pin/3870349675276753/ | Concept-C greeting | MAYBE | time-aware greeting-first pattern (Good morning Emma) |
| guided_02_327496204176444517.jpg | https://www.pinterest.com/pin/327496204176444517/ | — | DROP | dense template grid, not a flow |
| guided_03_shahzaibjugwal_New_onboarding_flow_for_a.jpg | https://www.pinterest.com/pin/124834220919552261/ | Concept-C onboarding | KEEP | stepwise wellness onboarding with explicit choices (UC-011 precedent) |
| guided_04_Onboarding_Screenshots_User_Interface_So.jpg | https://www.pinterest.com/pin/11892386514121542/ | Concept-C onboarding | KEEP | real-product (Headspace) onboarding analog, closest category |
| guided_05_shahzaibjugwal_New_onboarding_flow_for_a.jpg | https://www.pinterest.com/pin/23151385580794866/ | — | DROP | same pixels as 03 (identical image_url) — dedupe, keep 03 |
| guided_06_Healthy_Eating_App_Modern_Onboarding_UI_.jpg | https://www.pinterest.com/pin/176766354122448160/ | — | DROP | food-domain illustrated carousel (verified read) — the default pattern UC-011 must avoid |
| guided_07_SOMA_Onboarding_Subscription_Flow_UI.jpg | https://www.pinterest.com/pin/3096293492150097/ | Concept-C paywall | KEEP | onboarding→subscription flow precedent (UC-015 trial framing) |
| guided_08_Meditation_Mobile_App_Onboarding_screens.jpg | https://www.pinterest.com/pin/157696424447933870/ | — | DROP | same meditation-onboarding family as 04, redundant — keep 04 |
| guided_09_Wellness_apps_are_not_calmer_when_every_.jpg | https://www.pinterest.com/pin/1145181011536591722/ | Concept-C thesis | KEEP | "One screen. One question. One primary action." — thesis card + anti-boxing ammo (verified read; Mombo) |
| guided_10_139259813474194969.jpg | https://www.pinterest.com/pin/139259813474194969/ | Concept-C paywall | MAYBE | paywall-with-mascot soft framing (verified read; Mental Help); avoid therapy-commerce tone |
| guided_11_original_0da5ed05b951f1d82b47a0abdf69849.jpg | https://www.pinterest.com/pin/11188699075900211/ | Concept-C buddy | MAYBE | mascot buddy + streak precedent (verified read); ethics flag: streak-anxiety screen at Stage 6 |
| guided_12_687573068150510621.jpg | https://www.pinterest.com/pin/687573068150510621/ | — | DROP | same content as b1-16 (cross-batch) |
| guided_13_CanMindful_App_design.jpg | https://www.pinterest.com/pin/7740630606608953/ | Concept-C locale | MAYBE | fully localized (CN) product precedent for the 5-locale plan (verified read) |
| guided_14_DAYLIGHT_Calm_Wellness_App_UI_Design_Con.jpg | https://www.pinterest.com/pin/95208979617773425/ | Concept-C calm | MAYBE | calm dashboard aesthetic (verified read); avoid dashboard density |
| guided_15_21251429486698241.jpg | https://www.pinterest.com/pin/21251429486698241/ | Concept-C week | MAYBE | week-dot strip + milestones precedent (verified read); redundant with b2 week strips — keep one family at P1 |
| guided_16_Mood_Tracking_App_UI_Daily_Mood_Analytic.jpg | https://www.pinterest.com/pin/583005114304847766/ | — | DROP | analytics dashboard (see b1-02) |
| guided_17_236368680439168629.jpg | https://www.pinterest.com/pin/236368680439168629/ | — | DROP | insight-first (see b1-06) |
| guided_18_Ui_ux_for_the_time_management_app.jpg | https://www.pinterest.com/pin/11259067814694480/ | — | DROP | time-management domain, off-brief |
| guided_19_Mood_and_mental_health_tracker_app_UI_co.jpg | https://www.pinterest.com/pin/3025924746708340/ | — | DROP | same content as b1-05 (verified identical; cross-batch) |

Proposed: KEEP 4 (03, 04, 07, 09) · MAYBE 6 (01, 10, 11, 13, 14, 15) · DROP 9. Awaiting user chốt before finalize.
