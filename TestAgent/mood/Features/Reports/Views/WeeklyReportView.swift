import SwiftUI
import CoreData

struct WeeklyReportView: View {
    @Environment(\.managedObjectContext) private var viewContext
    @StateObject private var viewModel: ReportViewModel

    let weekDate: Date

    init(weekDate: Date = Date()) {
        self.weekDate = weekDate
        let context = CoreDataStack.shared.container.viewContext
        _viewModel = StateObject(wrappedValue: ReportViewModel(viewContext: context))
    }

    var body: some View {
        ScrollView {
            if let report = viewModel.report {
                VStack(spacing: AppTokens.Spacing.lg) {
                    VStack(spacing: AppTokens.Spacing.sm) {
                        Text(report.averageMoodEmoji)
                            .font(.system(size: 56))
                        Text(String(format: "Mood trung bình: %.1f", report.averageMood))
                            .font(AppTokens.Font.title3())
                            .foregroundColor(Color.appTextPrimary)
                    }

                    LazyVGrid(columns: [GridItem(.flexible()), GridItem(.flexible())], spacing: AppTokens.Spacing.sm) {
                        StatCard(icon: "calendar", label: "\(report.daysCheckedIn)/7 ngày")
                        StatCard(icon: "face.smiling", label: moodLabel(report.mostFrequentMood))
                        StatCard(icon: "chart.bar", label: "T2-CN đều")
                        StatCard(icon: "star", label: "Top: \(report.topActivities.first?.name ?? "")")
                    }

                    if !report.topActivities.isEmpty {
                        Text("Top hoạt động trong tuần")
                            .font(AppTokens.Font.headline())
                            .frame(maxWidth: .infinity, alignment: .leading)
                            .foregroundColor(Color.appTextPrimary)

                        ForEach(report.topActivities) { activity in
                            HStack(spacing: AppTokens.Spacing.sm) {
                                Text(activity.emoji)
                                    .font(.system(size: 20))
                                    .frame(width: 32)
                                VStack(alignment: .leading, spacing: 2) {
                                    Text(activity.name)
                                        .font(AppTokens.Font.subhead(.medium))
                                        .foregroundColor(Color.appTextPrimary)
                                    Text("\(activity.count) lần")
                                        .font(AppTokens.Font.caption())
                                        .foregroundColor(Color.appTextSecondary)
                                }
                                Spacer()
                                Text(String(format: "%.1f", activity.averageMood))
                                    .font(AppTokens.Font.caption(.medium))
                                    .foregroundColor(Color.appMood(Int(activity.averageMood)))
                            }
                            .padding(.vertical, 4)
                        }
                    }

                    if !report.bestDayName.isEmpty {
                        Text("Tuần này bạn vui nhất vào \(report.bestDayName)!")
                            .font(AppTokens.Font.subhead())
                            .foregroundColor(Color.appTextSecondary)
                            .frame(maxWidth: .infinity, alignment: .center)
                    }
                }
                .padding()
            } else {
                VStack(spacing: AppTokens.Spacing.md) {
                    Spacer().frame(height: 60)
                    Image(systemName: "doc.text")
                        .font(.system(size: 48))
                        .foregroundColor(Color.appTextTertiary)
                    Text("Chưa đủ dữ liệu")
                        .font(AppTokens.Font.headline())
                        .foregroundColor(Color.appTextPrimary)
                    Text("Cần ít nhất 3 ngày dữ liệu trong tuần")
                        .font(AppTokens.Font.subhead())
                        .foregroundColor(Color.appTextSecondary)
                }
            }
        }
        .background(Color.appBackground)
        .navigationTitle("Báo cáo tuần")
        .toolbar {
            ToolbarItem(placement: .topBarTrailing) {
                Button(action: viewModel.shareAsImage) {
                    Image(systemName: "square.and.arrow.up")
                        .foregroundColor(Color.appAccent)
                }
                .disabled(viewModel.report == nil)
            }
        }
        .onAppear { viewModel.generate(for: weekDate) }
    }

    private func moodLabel(_ level: Int) -> String {
        switch level {
        case 1: return "Rất tệ"
        case 2: return "Buồn"
        case 3: return "Bình thường"
        case 4: return "Vui"
        case 5: return "Rất vui"
        default: return "?"
        }
    }
}

struct StatCard: View {
    let icon: String
    let label: String

    var body: some View {
        VStack(spacing: AppTokens.Spacing.sm) {
            Image(systemName: icon)
                .font(.system(size: 24))
                .foregroundColor(Color.appAccent)
            Text(label)
                .font(AppTokens.Font.caption())
                .multilineTextAlignment(.center)
                .foregroundColor(Color.appTextPrimary)
        }
        .frame(maxWidth: .infinity, minHeight: 60)
        .skeuCard(padding: AppTokens.Spacing.md)
    }
}

#Preview {
    NavigationStack {
        WeeklyReportView()
            .environment(\.managedObjectContext, CoreDataStack.preview.container.viewContext)
    }
}
