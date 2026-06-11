import SwiftUI
import Combine

final class ThemeManager: ObservableObject {
    enum ThemeMode: String, CaseIterable {
        case system
        case light
        case dark
    }

    @Published var mode: ThemeMode {
        didSet {
            UserDefaults.standard.set(mode.rawValue, forKey: "theme_mode")
        }
    }

    var effectiveColorScheme: ColorScheme? {
        switch mode {
        case .system: return nil
        case .light: return .light
        case .dark: return .dark
        }
    }

    init() {
        let saved = UserDefaults.standard.string(forKey: "theme_mode") ?? ThemeMode.system.rawValue
        mode = ThemeMode(rawValue: saved) ?? .system
    }

    func switchTheme(to newMode: ThemeMode) {
        mode = newMode
    }
}
