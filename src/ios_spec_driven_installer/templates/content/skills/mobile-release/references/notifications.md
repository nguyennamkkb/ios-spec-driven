# Local notifications

## Design

- **Every notification has a reason in the user's data.** Common kinds: a date the user set, a habit the user chose, the end of a trial, a finished recap, one gentle return after days away.
- **Ask for permission in context**: when the user sets the date or turns the reminder on, never on the first screen. A refusal leaves the feature working and shows how to change it in Settings.
- **At most one a day**, none in quiet hours (22:00–08:00), and silence after a few ignored ones (for example days 3, 5, 7 and 14 away, then stop).
- **Skip what is already done**: today's reminder disappears once the user has acted.
- **Trial reminder**: when the paywall promises "we remind you 2 days before", schedule it at purchase, cancel it when the plan ends. Date and price come from the store.
- **Lock Screen is public**: no title, mood, name or note content. Set `hiddenPreviewsBodyPlaceholder` for each category.

## Structure

```
NotificationPlanner   pure: context in (now, calendar, data, settings) → list of planned notifications
NotificationEngine    removes its own pending requests, adds the planned ones
NotificationRouter    the UNUserNotificationCenterDelegate; turns a tap into a route
```

- The planner is a plain struct with `now` and `calendar` injected. All rules are tested there without the system.
- Identifiers start with a prefix the app owns, so rescheduling removes only its own requests and never creates duplicates.
- Reschedule when: the app becomes active, the data changes, the reminder setting changes, the language changes.
- iOS keeps 64 pending requests. Plan a short horizon (14 days) and refill it; with one notification per item, schedule the nearest ones first.
- Use `UNCalendarNotificationTrigger` with date components, so the hour stays right across time zones and daylight saving.
- Each request carries a `route` in `userInfo`. A route that opens paid content goes through the same gate as a tap in the app.
- After an update, rewrite requests scheduled by the old version: they keep old texts and old identifiers.

## The crash to avoid

Set `UNUserNotificationCenter.current().delegate` during launch, before the first screen, or a tap from a killed app is lost. Keep the delegate methods on the main actor:

```swift
@MainActor
final class NotificationRouter: NSObject, UNUserNotificationCenterDelegate {
    func userNotificationCenter(_ center: UNUserNotificationCenter,
                                didReceive response: UNNotificationResponse) async {
        open(response.notification.request.content.userInfo)
    }
}
```

`nonisolated func … async` compiles, but the system's completion handler is then called off the main thread and iOS 27 aborts with "Call must be made on main thread".

## Proof

Planner tests: done today, quiet hours, days away, month change, 64 limit, language change. By hand on a device: allow, refuse, tap with the app open, in the background and **killed**.
