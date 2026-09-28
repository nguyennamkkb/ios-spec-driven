import SwiftUI

struct AuroraDesignTokens {

    enum Palette {
        static let backgroundStart = Color(hex: "#F5F3FF")
        static let backgroundEnd = Color(hex: "#FDF2F8")
        static let background = Color(hex: "#F8F6FF")
        static let surface = Color.white
        static let surfaceElevated = Color.white
        static let glassBackground = Color.white.opacity(0.7)
        static let glassBorder = Color.white.opacity(0.5)
        static let textPrimary = Color(hex: "#1E1B4B")
        static let textSecondary = Color(hex: "#6B7280")
        static let textTertiary = Color(hex: "#9CA3AF")

        static let accent = accentStart
        static let accentStart = Color(hex: "#C084FC")
        static let accentMid = Color(hex: "#E879F9")
        static let accentEnd = Color(hex: "#F472B6")
        static let accentSoft = Color(hex: "#F3E8FF")

        static let bluePastel = Color(hex: "#60A5FA")
        static let blueSoft = Color(hex: "#EFF6FF")
        static let greenPastel = Color(hex: "#4ADE80")
        static let greenSoft = Color(hex: "#F0FDF4")
        static let amberPastel = Color(hex: "#FBBF24")
        static let rosePastel = Color(hex: "#FB7185")

        static let border = Color.white.opacity(0.2)
        static let divider = Color.white.opacity(0.15)
        static let muted = Color(hex: "#D1D5DB")
        static let colorInfo = Color(hex: "#60A5FA")
        static let colorSuccess = Color(hex: "#4ADE80")
        static let colorWarning = Color(hex: "#FBBF24")
        static let destructive = Color(hex: "#FB7185")
    }

    enum Spacing {
        static let xs: CGFloat = 6
        static let sm: CGFloat = 12
        static let md: CGFloat = 20
        static let lg: CGFloat = 28
        static let xl: CGFloat = 36
        static let xxl: CGFloat = 52
    }

    enum Border {
        static let width: CGFloat = 1
        static let radius: CGFloat = 24
        static let radiusSmall: CGFloat = 14
        static let radiusLarge: CGFloat = 32
    }

    enum Typography {
        static let title = Font.system(size: 30, weight: .bold, design: .rounded)
        static let heading = Font.system(size: 22, weight: .semibold, design: .rounded)
        static let subheadline = Font.system(size: 16, weight: .medium, design: .rounded)
        static let body = Font.system(size: 17, weight: .regular, design: .rounded)
        static let caption = Font.system(size: 12, weight: .semibold, design: .rounded)
        static let button = Font.system(size: 17, weight: .semibold, design: .rounded)
        static let tab = Font.system(size: 10, weight: .semibold, design: .rounded)
        static let largeNumber = Font.system(size: 36, weight: .bold, design: .rounded).monospacedDigit()
    }

    enum Shadow {
        static let card = Color.black.opacity(0.08)
        static let elevated = Color.black.opacity(0.12)
        static let glow = Color(hex: "#C084FC").opacity(0.25)
    }

    enum Animation {
        static let spring = SwiftUI.Animation.interactiveSpring(response: 0.5, dampingFraction: 0.7)
    }
}
