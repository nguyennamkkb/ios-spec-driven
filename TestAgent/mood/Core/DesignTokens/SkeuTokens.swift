import SwiftUI

struct AppTokens {

    // MARK: - Typography

    struct Font {
        static func largeTitle(_ weight: SwiftUI.Font.Weight = .bold) -> SwiftUI.Font {
            .system(size: 34, weight: weight, design: .rounded)
        }

        static func title1(_ weight: SwiftUI.Font.Weight = .bold) -> SwiftUI.Font {
            .system(size: 28, weight: weight, design: .rounded)
        }

        static func title2(_ weight: SwiftUI.Font.Weight = .semibold) -> SwiftUI.Font {
            .system(size: 22, weight: weight, design: .rounded)
        }

        static func title3(_ weight: SwiftUI.Font.Weight = .semibold) -> SwiftUI.Font {
            .system(size: 20, weight: weight, design: .rounded)
        }

        static func headline(_ weight: SwiftUI.Font.Weight = .semibold) -> SwiftUI.Font {
            .system(size: 17, weight: weight)
        }

        static func body(_ weight: SwiftUI.Font.Weight = .regular) -> SwiftUI.Font {
            .system(size: 17, weight: weight)
        }

        static func callout(_ weight: SwiftUI.Font.Weight = .regular) -> SwiftUI.Font {
            .system(size: 16, weight: weight)
        }

        static func subhead(_ weight: SwiftUI.Font.Weight = .regular) -> SwiftUI.Font {
            .system(size: 15, weight: weight)
        }

        static func caption(_ weight: SwiftUI.Font.Weight = .regular) -> SwiftUI.Font {
            .system(size: 12, weight: weight)
        }

        static func caption2(_ weight: SwiftUI.Font.Weight = .regular) -> SwiftUI.Font {
            .system(size: 11, weight: weight)
        }
    }

    // MARK: - Colors

    struct Color {
        // Background
        static let background = SwiftUI.Color(uiColor: UIColor { tc in
            tc.userInterfaceStyle == .dark
                ? UIColor(red: 0.07, green: 0.07, blue: 0.09, alpha: 1)
                : UIColor(red: 0.97, green: 0.97, blue: 0.98, alpha: 1)
        })

        static let surface = SwiftUI.Color(uiColor: UIColor { tc in
            tc.userInterfaceStyle == .dark
                ? UIColor(red: 0.13, green: 0.13, blue: 0.15, alpha: 1)
                : UIColor.white
        })

        static let surfaceElevated = SwiftUI.Color(uiColor: UIColor { tc in
            tc.userInterfaceStyle == .dark
                ? UIColor(red: 0.17, green: 0.17, blue: 0.19, alpha: 1)
                : UIColor.white
        })

        // Text
        static let textPrimary = SwiftUI.Color(uiColor: UIColor { tc in
            tc.userInterfaceStyle == .dark
                ? UIColor(red: 0.96, green: 0.96, blue: 0.97, alpha: 1)
                : UIColor(red: 0.10, green: 0.10, blue: 0.12, alpha: 1)
        })

        static let textSecondary = SwiftUI.Color(uiColor: UIColor { tc in
            tc.userInterfaceStyle == .dark
                ? UIColor(red: 0.55, green: 0.55, blue: 0.58, alpha: 1)
                : UIColor(red: 0.45, green: 0.45, blue: 0.50, alpha: 1)
        })

        static let textTertiary = SwiftUI.Color(uiColor: UIColor { tc in
            tc.userInterfaceStyle == .dark
                ? UIColor(red: 0.38, green: 0.38, blue: 0.42, alpha: 1)
                : UIColor(red: 0.70, green: 0.70, blue: 0.73, alpha: 1)
        })

        // Accent — warm coral
        static let accent = SwiftUI.Color(hex: "#E8634A")
        static let accentDark = SwiftUI.Color(hex: "#C44A32")
        static let accentSoft = SwiftUI.Color(uiColor: UIColor { tc in
            tc.userInterfaceStyle == .dark
                ? UIColor(red: 0.30, green: 0.15, blue: 0.10, alpha: 1)
                : UIColor(red: 1.0, green: 0.93, blue: 0.90, alpha: 1)
        })

        // Semantic
        static let success = SwiftUI.Color(hex: "#2DC653")
        static let successSoft = SwiftUI.Color(hex: "#E8F9ED")
        static let warning = SwiftUI.Color(hex: "#F5A623")
        static let warningSoft = SwiftUI.Color(hex: "#FFF3DC")
        static let error = SwiftUI.Color(hex: "#E74C3C")
        static let errorSoft = SwiftUI.Color(hex: "#FDECEB")
        static let info = SwiftUI.Color(hex: "#4A90D9")
        static let infoSoft = SwiftUI.Color(hex: "#E8F0FA")

        // Border
        static let border = SwiftUI.Color(uiColor: UIColor { tc in
            tc.userInterfaceStyle == .dark
                ? UIColor(red: 0.20, green: 0.20, blue: 0.22, alpha: 1)
                : UIColor(red: 0.90, green: 0.90, blue: 0.92, alpha: 1)
        })

        // Mood Colors — vibrant
        static func mood(_ level: Int) -> SwiftUI.Color {
            switch level {
            case 1: return SwiftUI.Color(hex: "#E74C3C")
            case 2: return SwiftUI.Color(hex: "#F39C12")
            case 3: return SwiftUI.Color(hex: "#F1C40F")
            case 4: return SwiftUI.Color(hex: "#2ECC71")
            case 5: return SwiftUI.Color(hex: "#5DADE2")
            default: return .gray
            }
        }

        static func moodSoft(_ level: Int) -> SwiftUI.Color {
            switch level {
            case 1: return SwiftUI.Color(hex: "#FDECEB")
            case 2: return SwiftUI.Color(hex: "#FEF5E7")
            case 3: return SwiftUI.Color(hex: "#FEF9E7")
            case 4: return SwiftUI.Color(hex: "#E8F8F0")
            case 5: return SwiftUI.Color(hex: "#EBF5FB")
            default: return .gray.opacity(0.1)
            }
        }

        // Gradients
        static let accentGradient = LinearGradient(
            colors: [SwiftUI.Color(hex: "#E8634A"), SwiftUI.Color(hex: "#F39C12")],
            startPoint: .topLeading,
            endPoint: .bottomTrailing
        )

        static let heroGradient = LinearGradient(
            colors: [SwiftUI.Color(hex: "#E8634A"), SwiftUI.Color(hex: "#C44A32")],
            startPoint: .topLeading,
            endPoint: .bottomTrailing
        )
    }

    // MARK: - Spacing

    struct Spacing {
        static let xs: CGFloat = 4
        static let sm: CGFloat = 8
        static let md: CGFloat = 16
        static let lg: CGFloat = 24
        static let xl: CGFloat = 32
        static let xxl: CGFloat = 48
        static let pageMargin: CGFloat = 20
        static let sectionGap: CGFloat = 24
        static let cardPadding: CGFloat = 16
    }

    // MARK: - Radius

    struct Radius {
        static let sm: CGFloat = 8
        static let md: CGFloat = 12
        static let lg: CGFloat = 16
        static let xl: CGFloat = 24
        static let full: CGFloat = 9999
    }

    // MARK: - Shadow

    struct Shadow {
        static let color = SwiftUI.Color.black.opacity(0.08)
        static let colorDark = SwiftUI.Color.black.opacity(0.25)
    }

    // MARK: - Animation

    struct Animation {
        static let duration: Double = 0.25
        static let spring = SwiftUI.Animation.spring(response: 0.4, dampingFraction: 0.85)
        static let easeOut = SwiftUI.Animation.easeOut(duration: 0.25)
    }
}

// MARK: - Convenience Color Aliases

extension SwiftUI.Color {
    static let appBackground = AppTokens.Color.background
    static let appSurface = AppTokens.Color.surface
    static let appSurfaceElevated = AppTokens.Color.surfaceElevated
    static let appTextPrimary = AppTokens.Color.textPrimary
    static let appTextSecondary = AppTokens.Color.textSecondary
    static let appTextTertiary = AppTokens.Color.textTertiary
    static let appAccent = AppTokens.Color.accent
    static let appAccentDark = AppTokens.Color.accentDark
    static let appAccentSoft = AppTokens.Color.accentSoft
    static let appSuccess = AppTokens.Color.success
    static let appSuccessSoft = AppTokens.Color.successSoft
    static let appWarning = AppTokens.Color.warning
    static let appWarningSoft = AppTokens.Color.warningSoft
    static let appError = AppTokens.Color.error
    static let appErrorSoft = AppTokens.Color.errorSoft
    static let appInfo = AppTokens.Color.info
    static let appInfoSoft = AppTokens.Color.infoSoft
    static let appBorder = AppTokens.Color.border

    static func appMood(_ level: Int) -> SwiftUI.Color {
        AppTokens.Color.mood(level)
    }

    static func appMoodSoft(_ level: Int) -> SwiftUI.Color {
        AppTokens.Color.moodSoft(level)
    }
}

// MARK: - Backward Compatibility

struct SkeuTokens {
    typealias Typography = AppTokens.Font
    typealias ColorPalette = AppTokens.Color
    typealias Spacing = AppTokens.Spacing
    typealias Radius = AppTokens.Radius
    typealias Shadow = AppTokens.Shadow
    typealias Animation = AppTokens.Animation
}

extension SwiftUI.Color {
    static let skeuBackground = AppTokens.Color.background
    static let skeuSurface = AppTokens.Color.surface
    static let skeuSurfaceVariant = AppTokens.Color.surface
    static let skeuSurfaceElevated = AppTokens.Color.surfaceElevated
    static let skeuTextPrimary = AppTokens.Color.textPrimary
    static let skeuTextSecondary = AppTokens.Color.textSecondary
    static let skeuTextTertiary = AppTokens.Color.textTertiary
    static let skeuAccent = AppTokens.Color.accent
    static let skeuAccentVariant = AppTokens.Color.accentDark
    static let skeuAccentSubtle = AppTokens.Color.accentSoft
    static let skeuSuccess = AppTokens.Color.success
    static let skeuSuccessBg = AppTokens.Color.successSoft
    static let skeuWarning = AppTokens.Color.warning
    static let skeuWarningBg = AppTokens.Color.warningSoft
    static let skeuError = AppTokens.Color.error
    static let skeuErrorBg = AppTokens.Color.errorSoft
    static let skeuInfo = AppTokens.Color.info
    static let skeuInfoBg = AppTokens.Color.infoSoft
    static let skeuBorder = AppTokens.Color.border
    static let skeuBorderLight = AppTokens.Color.border
    static let skeuHandle = AppTokens.Color.textTertiary
    static let skeuSheetBg = AppTokens.Color.surfaceElevated

    static func skeuMoodColor(_ level: Int) -> SwiftUI.Color {
        AppTokens.Color.mood(level)
    }
}
