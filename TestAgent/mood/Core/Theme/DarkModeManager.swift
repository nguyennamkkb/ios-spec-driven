import SwiftUI
import UIKit
import Combine

final class DarkModeManager: ObservableObject {
    @Published var mode: DarkMode = .system

    static let shared = DarkModeManager()

    private init() {
        if let saved = UserDefaults.standard.string(forKey: "darkMode"),
           let darkMode = DarkMode(rawValue: saved) {
            mode = darkMode
        }
        applyToAllWindows()
    }

    func setMode(_ newMode: DarkMode) {
        mode = newMode
        UserDefaults.standard.set(newMode.rawValue, forKey: "darkMode")
        applyToAllWindows()
    }

    func applyToAllWindows() {
        for scene in UIApplication.shared.connectedScenes {
            guard let windowScene = scene as? UIWindowScene else { continue }
            for window in windowScene.windows {
                window.overrideUserInterfaceStyle = mode.uiInterfaceStyle
            }
        }
    }
}

enum DarkMode: String, CaseIterable {
    case on
    case off
    case system

    var displayName: String {
        switch self {
        case .on: return "Tối"
        case .off: return "Sáng"
        case .system: return "Theo hệ thống"
        }
    }

    var uiInterfaceStyle: UIUserInterfaceStyle {
        switch self {
        case .on: return .dark
        case .off: return .light
        case .system: return .unspecified
        }
    }
}