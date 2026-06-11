import SwiftUI

struct AuroraShowcase: View {
    @State private var habits = sampleHabits
    @State private var overallProgress: Double = 0.6

    var body: some View {
        AuroraGradientBackground {
            ScrollView(showsIndicators: false) {
                VStack(spacing: AuroraTheme.Spacing.lg) {
                    headerSection
                    progressSection
                    habitsSection
                    ctaSection
                }
                .padding(AuroraTheme.Spacing.lg)
            }
        }
    }

    private var headerSection: some View {
        VStack(alignment: .leading, spacing: 8) {
            HStack {
                VStack(alignment: .leading, spacing: 4) {
                    Text("Aurora")
                        .font(AuroraTheme.Typography.title)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                    Text("Your daily wellness companion")
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textTertiary)
                }
                Spacer()

                Image(systemName: "person.circle.fill")
                    .font(.system(size: 40, weight: .semibold))
                    .foregroundStyle(
                        LinearGradient(
                            colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd],
                            startPoint: .topLeading,
                            endPoint: .bottomTrailing
                        )
                    )
            }

            AuroraGlassCard {
                HStack(spacing: AuroraTheme.Spacing.sm) {
                    Image(systemName: "sparkles")
                        .font(.system(size: 16, weight: .semibold))
                        .foregroundColor(AuroraTheme.Colors.amberPastel)
                    Text("You're on a 7-day streak! Keep the momentum going.")
                        .font(.system(size: 13, weight: .regular, design: .rounded))
                        .foregroundColor(AuroraTheme.Colors.textSecondary)
                }
            }
        }
    }

    private var progressSection: some View {
        AuroraGlassCard {
            HStack(spacing: AuroraTheme.Spacing.lg) {
                ZStack {
                    Circle()
                        .stroke(AuroraTheme.Colors.border, lineWidth: 8)
                        .frame(width: 100, height: 100)

                    Circle()
                        .trim(from: 0, to: overallProgress)
                        .stroke(
                            LinearGradient(
                                colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentMid, AuroraTheme.Colors.accentEnd],
                                startPoint: .topLeading,
                                endPoint: .bottomTrailing
                            ),
                            style: StrokeStyle(lineWidth: 8, lineCap: .round)
                        )
                        .rotationEffect(.degrees(-90))
                        .frame(width: 100, height: 100)

                    VStack(spacing: 0) {
                        Text("\(Int(overallProgress * 100))")
                            .font(AuroraDesignTokens.Typography.largeNumber)
                            .foregroundColor(AuroraTheme.Colors.textPrimary)
                        Text("%")
                            .font(.system(size: 14, weight: .semibold, design: .rounded))
                            .foregroundColor(AuroraTheme.Colors.textTertiary)
                    }
                }

                VStack(alignment: .leading, spacing: 4) {
                    Text("Daily Progress")
                        .font(AuroraTheme.Typography.subheadline)
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                    Text("3 of 5 habits completed")
                        .font(AuroraTheme.Typography.caption)
                        .foregroundColor(AuroraTheme.Colors.textTertiary)

                    Button(action: { withAnimation(.interactiveSpring()) { overallProgress = min(1, overallProgress + 0.2) } }) {
                        Text("Log Progress")
                            .font(.system(size: 13, weight: .semibold, design: .rounded))
                            .foregroundColor(.white)
                            .padding(.horizontal, 16)
                            .padding(.vertical, 8)
                            .background(
                                LinearGradient(
                                    colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd],
                                    startPoint: .leading,
                                    endPoint: .trailing
                                )
                            )
                            .clipShape(RoundedRectangle(cornerRadius: 20))
                    }
                    .buttonStyle(PlainButtonStyle())
                }
            }
        }
    }

    private var habitsSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            Text("Today's Habits")
                .font(AuroraTheme.Typography.heading)
                .foregroundColor(AuroraTheme.Colors.textPrimary)

            ForEach(Array(habits.enumerated()), id: \.element.id) { index, habit in
                AuroraHabitCard(
                    habit: habit,
                    onToggle: {
                        withAnimation(AuroraDesignTokens.Animation.spring) {
                            habits[index].isDone.toggle()
                            habits[index].progress = habits[index].isDone ? 1 : 0
                            let doneCount = habits.filter(\.isDone).count
                            withAnimation(.interactiveSpring()) {
                                overallProgress = Double(doneCount) / Double(habits.count)
                            }
                        }
                    }
                )
            }
        }
    }

    private var ctaSection: some View {
        VStack(spacing: AuroraTheme.Spacing.sm) {
            AuroraButton("Complete All Habits", icon: "checkmark.seal.fill") {
                withAnimation(AuroraDesignTokens.Animation.spring) {
                    habits.indices.forEach { i in
                        habits[i].isDone = true
                        habits[i].progress = 1
                    }
                    overallProgress = 1
                }
            }

            AuroraSecondaryButton("Add New Habit") {}
        }
    }

    private static let sampleHabits: [AuroraHabitData] = [
        AuroraHabitData(icon: "lungs.fill", title: "Meditate", subtitle: "10 minutes", streak: 12, progress: 1, isDone: true, gradientColors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd]),
        AuroraHabitData(icon: "book.fill", title: "Read", subtitle: "20 pages", streak: 5, progress: 0.6, gradientColors: [AuroraTheme.Colors.bluePastel, AuroraTheme.Colors.accentStart]),
        AuroraHabitData(icon: "figure.run", title: "Exercise", subtitle: "30 minutes", streak: 3, progress: 0, gradientColors: [AuroraTheme.Colors.accentEnd, AuroraTheme.Colors.amberPastel]),
        AuroraHabitData(icon: "drop.fill", title: "Drink Water", subtitle: "8 glasses", streak: 7, progress: 0.5, gradientColors: [AuroraTheme.Colors.bluePastel, AuroraTheme.Colors.colorSuccess]),
        AuroraHabitData(icon: "moon.fill", title: "Sleep Early", subtitle: "Before 11 PM", streak: 4, progress: 0, gradientColors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.bluePastel]),
    ]
}

#Preview {
    AuroraShowcase()
}
