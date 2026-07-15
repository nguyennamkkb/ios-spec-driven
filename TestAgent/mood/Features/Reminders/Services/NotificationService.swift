import UserNotifications
import UIKit

final class NotificationService: NSObject {
    static let shared = NotificationService()

    override init() {
        super.init()
        UNUserNotificationCenter.current().delegate = self
        registerActions()
    }

    private func registerActions() {
        let snoozeAction = UNNotificationAction(
            identifier: "SNOOZE_ACTION",
            title: "Báo lại 1 giờ",
            options: .foreground
        )
        let category = UNNotificationCategory(
            identifier: "REMINDER_CATEGORY",
            actions: [snoozeAction],
            intentIdentifiers: []
        )
        UNUserNotificationCenter.current().setNotificationCategories([category])
    }

    func requestPermission() async -> (Bool, Error?) {
        await withCheckedContinuation { continuation in
            UNUserNotificationCenter.current().requestAuthorization(options: [.alert, .sound, .badge]) { granted, error in
                continuation.resume(returning: (granted, error))
            }
        }
    }

    func scheduleDaily(hour: Int, minute: Int) {
        cancelAll()

        let content = UNMutableNotificationContent()
        content.title = "MoodTracker"
        content.body = "Đã đến lúc check-in! Hôm nay bạn thế nào? 🌟"
        content.sound = .default
        content.categoryIdentifier = "REMINDER_CATEGORY"

        var dateComponents = DateComponents()
        dateComponents.hour = hour
        dateComponents.minute = minute

        let trigger = UNCalendarNotificationTrigger(dateMatching: dateComponents, repeats: true)
        let request = UNNotificationRequest(identifier: "daily-reminder", content: content, trigger: trigger)
        UNUserNotificationCenter.current().add(request)
    }

    func cancelAll() {
        UNUserNotificationCenter.current().removePendingNotificationRequests(withIdentifiers: ["daily-reminder", "snooze-reminder"])
    }

    func scheduleSnooze() {
        UNUserNotificationCenter.current().removePendingNotificationRequests(withIdentifiers: ["snooze-reminder"])

        let content = UNMutableNotificationContent()
        content.title = "MoodTracker"
        content.body = "Đã 1 giờ rồi! Hãy check-in ngay 🌟"
        content.sound = .default
        content.categoryIdentifier = "REMINDER_CATEGORY"

        let trigger = UNTimeIntervalNotificationTrigger(timeInterval: 3600, repeats: false)
        let request = UNNotificationRequest(identifier: "snooze-reminder", content: content, trigger: trigger)
        UNUserNotificationCenter.current().add(request)
    }

    func getPendingNotifications() async -> [UNNotificationRequest] {
        await UNUserNotificationCenter.current().pendingNotificationRequests()
    }
}

extension NotificationService: UNUserNotificationCenterDelegate {
    func userNotificationCenter(_ center: UNUserNotificationCenter, didReceive response: UNNotificationResponse) async {
        if response.actionIdentifier == "SNOOZE_ACTION" {
            scheduleSnooze()
        }
    }

    func userNotificationCenter(_ center: UNUserNotificationCenter, willPresent notification: UNNotification) async -> UNNotificationPresentationOptions {
        [.banner, .sound]
    }
}