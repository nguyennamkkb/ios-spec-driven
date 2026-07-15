import SwiftUI
import Combine

final class LanguageManager: ObservableObject {
    @Published var currentLanguage: AppLanguage

    static let shared = LanguageManager()

    private init() {
        if let override = UserDefaults.standard.string(forKey: "overrideLanguage"),
           let lang = AppLanguage(rawValue: override) {
            currentLanguage = lang
        } else {
            let preferred = Bundle.main.preferredLocalizations.first ?? "vi"
            currentLanguage = AppLanguage(rawValue: preferred) ?? .vietnamese
        }
    }

    func setLanguage(_ language: AppLanguage) {
        currentLanguage = language
        UserDefaults.standard.set(language.rawValue, forKey: "overrideLanguage")
        UserDefaults.standard.set([language.rawValue], forKey: "AppleLanguages")
        UserDefaults.standard.synchronize()
        NotificationCenter.default.post(name: Notification.Name("LanguageChanged"), object: nil)
    }

    func localized(_ key: String) -> String {
        NSLocalizedString(key, comment: "")
    }

    func resetToSystem() {
        UserDefaults.standard.removeObject(forKey: "overrideLanguage")
        UserDefaults.standard.synchronize()
        let preferred = Bundle.main.preferredLocalizations.first ?? "vi"
        currentLanguage = AppLanguage(rawValue: preferred) ?? .vietnamese
        NotificationCenter.default.post(name: Notification.Name("LanguageChanged"), object: nil)
    }
}

enum AppLanguage: String, CaseIterable {
    case vietnamese = "vi"
    case english = "en"

    var displayName: String {
        switch self {
        case .vietnamese: return "Tiếng Việt"
        case .english: return "English"
        }
    }
}