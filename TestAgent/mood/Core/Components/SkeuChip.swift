import SwiftUI

struct SkeuChip: View {
    let text: String
    let isSelected: Bool
    let onTap: () -> Void

    var body: some View {
        Button(action: onTap) {
            Text(text)
                .font(AppTokens.Font.subhead(.medium))
                .foregroundColor(isSelected ? Color.appAccent : Color.appTextSecondary)
                .padding(.horizontal, AppTokens.Spacing.md)
                .frame(height: 36)
                .background(isSelected ? Color.appAccentSoft : Color.appSurface)
                .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.full, style: .continuous))
        }
        .buttonStyle(.plain)
    }
}
