import SwiftUI

struct AuroraHabitData: Identifiable {
    let id: String
    let icon: String
    let title: String
    let subtitle: String
    let streak: Int
    var progress: Double
    var isDone: Bool
    let gradientColors: [Color]

    init(icon: String, title: String, subtitle: String, streak: Int, progress: Double = 0, isDone: Bool = false, gradientColors: [Color] = [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd]) {
        self.id = title
        self.icon = icon
        self.title = title
        self.subtitle = subtitle
        self.streak = streak
        self.progress = progress
        self.isDone = isDone
        self.gradientColors = gradientColors
    }
}

struct AuroraHabitCard: View {
    let habit: AuroraHabitData
    let onToggle: () -> Void

    init(habit: AuroraHabitData, onToggle: @escaping () -> Void = {}) {
        self.habit = habit
        self.onToggle = onToggle
    }

    var body: some View {
        HStack(spacing: AuroraTheme.Spacing.sm) {
            ZStack {
                Circle()
                    .stroke(AuroraTheme.Colors.border, lineWidth: 3)
                    .frame(width: 52, height: 52)

                Circle()
                    .trim(from: 0, to: habit.progress)
                    .stroke(
                        LinearGradient(
                            colors: habit.gradientColors,
                            startPoint: .topLeading,
                            endPoint: .bottomTrailing
                        ),
                        style: StrokeStyle(lineWidth: 3, lineCap: .round)
                    )
                    .rotationEffect(.degrees(-90))
                    .frame(width: 52, height: 52)

                Image(systemName: habit.icon)
                    .font(.system(size: 18, weight: .semibold))
                    .foregroundStyle(
                        LinearGradient(
                            colors: habit.gradientColors,
                            startPoint: .topLeading,
                            endPoint: .bottomTrailing
                        ).opacity(0.7)
                    )
            }

            VStack(alignment: .leading, spacing: 2) {
                Text(habit.title)
                    .font(AuroraTheme.Typography.subheadline)
                    .foregroundColor(AuroraTheme.Colors.textPrimary)

                HStack(spacing: 4) {
                    Image(systemName: "flame.fill")
                        .font(.system(size: 9, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.amberPastel)
                    Text("\(habit.streak) day streak")
                        .font(.system(size: 11, weight: .medium, design: .rounded))
                        .foregroundColor(AuroraTheme.Colors.textTertiary)
                }
            }

            Spacer(minLength: 0)

            Button(action: onToggle) {
                Image(systemName: habit.isDone ? "checkmark.circle.fill" : "circle")
                    .font(.system(size: 28, weight: .semibold))
                    .foregroundStyle(
                        habit.isDone
                            ? LinearGradient(colors: habit.gradientColors, startPoint: .topLeading, endPoint: .bottomTrailing)
                            : LinearGradient(colors: [AuroraTheme.Colors.muted, AuroraTheme.Colors.muted], startPoint: .topLeading, endPoint: .bottomTrailing)
                    )
            }
            .buttonStyle(PlainButtonStyle())
        }
        .padding(AuroraTheme.Spacing.md)
        .background(AuroraTheme.Colors.glassBackground)
        .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
        .overlay(
            RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall)
                .stroke(AuroraTheme.Colors.glassBorder, lineWidth: 1)
        )
        .shadow(color: AuroraDesignTokens.Shadow.card, radius: 8, x: 0, y: 2)
    }
}

#Preview {
    AuroraGradientBackground {
        VStack(spacing: AuroraTheme.Spacing.sm) {
            AuroraHabitCard(
                habit: AuroraHabitData(icon: "lungs.fill", title: "Meditate", subtitle: "10 minutes", streak: 12, progress: 1, isDone: true, gradientColors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd]),
                onToggle: {}
            )
            AuroraHabitCard(
                habit: AuroraHabitData(icon: "book.fill", title: "Read", subtitle: "20 pages", streak: 5, progress: 0.6, gradientColors: [AuroraTheme.Colors.bluePastel, AuroraTheme.Colors.accentStart]),
                onToggle: {}
            )
            AuroraHabitCard(
                habit: AuroraHabitData(icon: "figure.run", title: "Exercise", subtitle: "30 min", streak: 3, progress: 0.3, gradientColors: [AuroraTheme.Colors.accentEnd, AuroraTheme.Colors.amberPastel]),
                onToggle: {}
            )
        }
        .padding()
    }
}
