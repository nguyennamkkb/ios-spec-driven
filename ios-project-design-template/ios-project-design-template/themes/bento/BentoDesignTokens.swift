import SwiftUI

struct BentoDesignTokens {

    // MARK: - Colors (Cool Palette)
    enum Palette {
        static let background = Color(hex: "#F5F7FA")
        static let surface = Color.white
        static let surfaceElevated = Color("SurfaceElevated")
        static let textPrimary = Color(hex: "#1E293B")
        static let textSecondary = Color(hex: "#64748B")
        static let textTertiary = Color(hex: "#94A3B8")
        static let accent = Color(hex: "#0D9488")
        static let accentSoft = Color(hex: "#F0FDFA")
        static let border = Color(hex: "#E2E8F0")
        static let divider = Color(hex: "#CBD5E1")
        static let muted = Color(hex: "#94A3B8")
        static let destructive = Color(hex: "#EF4444")
        static let colorSuccess = Color(hex: "#10B981")
        static let colorWarning = Color(hex: "#F59E0B")
        static let colorInfo = Color(hex: "#3B82F6")

        static let cardMint = Color(hex: "#ECFDF5")
        static let cardLavender = Color(hex: "#F0F0FF")
        static let cardSky = Color(hex: "#F0F9FF")
        static let cardTeal = Color(hex: "#E6F7F5")
        static let cardSlate = Color(hex: "#F8FAFC")
        static let cardIndigo = Color(hex: "#EEF2FF")
    }

    // MARK: - Spacing
    enum Spacing {
        static let xs: CGFloat = 4
        static let sm: CGFloat = 8
        static let md: CGFloat = 16
        static let lg: CGFloat = 24
        static let xl: CGFloat = 32
        static let xxl: CGFloat = 48
    }

    // MARK: - Border
    enum Border {
        static let width: CGFloat = 0.5
        static let radius: CGFloat = 20
        static let radiusSmall: CGFloat = 12
    }

    // MARK: - Typography
    enum Typography {
        static let title = Font.system(size: 28, weight: .bold)
        static let heading = Font.system(size: 20, weight: .bold)
        static let subheadline = Font.system(size: 15, weight: .medium)
        static let body = Font.system(size: 17, weight: .regular)
        static let caption = Font.system(size: 11, weight: .bold)
        static let button = Font.system(size: 16, weight: .semibold)
        static let tab = Font.system(size: 10, weight: .bold)
        static let largeNumber = Font.system(size: 28, weight: .bold).monospacedDigit()
    }

    // MARK: - Shadow
    enum Shadow {
        static let card = Color.black.opacity(0.06)
    }
}
