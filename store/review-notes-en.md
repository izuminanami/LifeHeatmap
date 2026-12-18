# App Review Notes v1.1（ASC「App Review に関する情報」→「メモ」）

初出は v1.0 の Guideline 2.1 Information Needed への回答（画面収録は「App Reviewに返信」で添付済み）。v1.1.0 から AdMob バナーを追加したため 4 を更新（ASC入力済みの文面と同じ）。

---

1. Screen recording
The screen recording (captured on a physical iPhone running the latest iOS) is attached to our reply in App Review. It starts from the home screen with the app's widgets placed, then launches the app and shows: onboarding, the HealthKit and Photos permission prompts, the heatmaps filled with real data, changing the color (the widgets on the home screen update to the new color), and tapping a day to see its value. The app has no account registration, login, user-generated content, or paid content.

2. Purpose and target audience
Life Heatmap shows data already recorded on the iPhone (daily step count, sleep time, and the number of photos taken) as a GitHub-style heatmap, one cell per day, in the app and in home screen widgets. It is for people who want to see their daily rhythm and habits at a glance without any manual input. Each cell's shade is based on the user's own past year of records, so users can compare each day with their usual self.

3. How to use the main features
- No login or sample files are required.
- On first launch, tap "アクセスを許可してはじめる" (Allow access and start) and allow Health (Steps, Sleep) and Photos access.
- The home screen of the app shows heatmaps for steps, sleep time, and photos taken.
- Tap the color button to change the heatmap color (presets or color picker).
- Widgets: long-press the home screen, tap "+" (Edit > Add Widget), search "生活ヒートマップ", and add the Steps, Sleep, or Photos widget in small, medium, or large size.
- If the device has no Health or Photos data, each card shows a "no data" message. The heatmap fills in on a device with existing Health/Photos records.

4. External services
- Google AdMob (new in 1.1.0): a banner ad is shown at the bottom of the app's home screen. The app does not request App Tracking Transparency permission, does not use the IDFA and does not track users across apps. HealthKit and Photos data are never passed to AdMob or any other third party; ads are not based on health data.
- Otherwise the app uses only Apple frameworks on device: HealthKit (read-only: step count and sleep analysis; it never writes to HealthKit), PhotoKit (reads only the creation dates of photos to count them per day; it does not read image content), and WidgetKit. Health and Photos data never leave the device. There is no server, authentication service, payment processor, separate analytics tool, or AI service.

5. Regional differences
The app functions identically in all regions where it is available.

6. Regulated industry / third-party material
Not applicable. The app is not a medical device, does not provide diagnosis or medical advice, and contains no protected third-party material.
