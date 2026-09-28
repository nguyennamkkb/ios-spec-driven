import SwiftUI

struct NeoDesignTokens {

    // MARK: - Colors
    enum Colors {
        static let background = Color(hex: "#F5F0EB")
        static let surface = Color.white
        static let surfaceElevated = Color("SurfaceElevated")
        static let textPrimary = Color.black
        static let textSecondary = Color(hex: "#5A6877")
        static let accent = Color("ThemeAccent")
        static let accentSoft = Color("AccentSoft")
        static let border = Color.black
        static let muted = Color("Muted")
        static let destructive = Color("Destructive")
        static let colorSuccess = Color("Success")
        static let colorWarning = Color("Warning")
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
        static let width: CGFloat = 1.5
        static let radius: CGFloat = 12
    }

    // MARK: - Typography
    enum Typography {
        static let title = Font.system(size: 28, weight: .black)
        static let heading = Font.system(size: 20, weight: .heavy)
        static let body = Font.system(size: 17, weight: .medium)
        static let caption = Font.system(size: 12, weight: .bold).monospaced()
        static let button = Font.system(size: 16, weight: .black)
        static let tab = Font.system(size: 10, weight: .heavy)
    }
}
