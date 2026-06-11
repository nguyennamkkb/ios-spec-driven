import SwiftUI
import CoreData
import UserNotifications

@main
struct MoodTrackerApp: App {
    let coreDataStack: CoreDataStack = .shared
    @StateObject private var themeManager: ThemeManager = .init()
    @AppStorage("hasSeenOnboarding") private var hasSeenOnboarding: Bool = false
    @State private var showSplash: Bool = true
    @State private var showOnboarding: Bool = false

    init() {
        _ = NotificationService.shared
        DarkModeManager.shared.applyToAllWindows()
    }

    var body: some Scene {
        WindowGroup {
            if showSplash {
                SplashView {
                    showSplash = false
                    if !hasSeenOnboarding {
                        showOnboarding = true
                    }
                }
            } else if showOnboarding {
                OnboardingView {
                    showOnboarding = false
                }
            } else {
                ContentView()
                    .environment(\.managedObjectContext, coreDataStack.container.viewContext)
                    .environmentObject(themeManager)
                    .preferredColorScheme(themeManager.effectiveColorScheme)
            }
        }
    }
}