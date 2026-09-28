import SwiftUI

struct SkeuInput: View {
    @Binding var text: String
    let placeholder: String
    var error: String? = nil
    var maxLength: Int? = nil

    @FocusState private var isFocused: Bool

    private var borderColor: Color {
        if let error = error, !error.isEmpty {
            return Color.appError
        }
        return isFocused ? Color.appAccent : Color.appBorder
    }

    var body: some View {
        VStack(alignment: .leading, spacing: AppTokens.Spacing.xs) {
            TextField("", text: $text)
                .font(AppTokens.Font.body())
                .foregroundColor(Color.appTextPrimary)
                .tint(Color.appAccent)
                .padding(.horizontal, AppTokens.Spacing.md)
                .frame(height: 48)
                .background(Color.appSurface)
                .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
                .overlay(
                    RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous)
                        .stroke(borderColor, lineWidth: isFocused ? 1.5 : 1)
                )
                .overlay(alignment: .leading) {
                    if text.isEmpty {
                        Text(placeholder)
                            .font(AppTokens.Font.body())
                            .foregroundColor(Color.appTextTertiary)
                            .padding(.horizontal, AppTokens.Spacing.md)
                            .allowsHitTesting(false)
                    }
                }
                .focused($isFocused)
                .onChange(of: text) { _, newValue in
                    if let max = maxLength, newValue.count > max {
                        text = String(newValue.prefix(max))
                    }
                }

            HStack {
                if let error = error, !error.isEmpty {
                    Text(error)
                        .font(AppTokens.Font.caption())
                        .foregroundColor(Color.appError)
                }
                Spacer()
                if let max = maxLength {
                    Text("\(text.count)/\(max)")
                        .font(AppTokens.Font.caption())
                        .foregroundColor(text.count > max - 20 ? Color.appError : Color.appTextTertiary)
                }
            }
        }
    }
}
