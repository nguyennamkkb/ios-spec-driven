import SwiftUI
import CoreData

struct ChartsView: View {
    @Environment(\.managedObjectContext) private var viewContext
    @StateObject private var viewModel: ChartsViewModel

    let onNavigateToCheckin: () -> Void

    init(onNavigateToCheckin: @escaping () -> Void) {
        _viewModel = StateObject(wrappedValue: ChartsViewModel(viewContext: CoreDataStack.shared.container.viewContext))
        self.onNavigateToCheckin = onNavigateToCheckin
    }

    var body: some View {
        ScrollView {
            VStack(spacing: AppTokens.Spacing.lg) {
                // Hero Header
                VStack(spacing: AppTokens.Spacing.sm) {
                    Text("Biểu đồ")
                        .font(AppTokens.Font.title1(.bold))
                        .foregroundColor(.white)

                    Text("Phân tích tâm trạng của bạn")
                        .font(AppTokens.Font.subhead())
                        .foregroundColor(.white.opacity(0.8))
                }
                .frame(maxWidth: .infinity)
                .padding(.vertical, AppTokens.Spacing.lg)
                .background(AppTokens.Color.heroGradient)

                // Content
                VStack(spacing: AppTokens.Spacing.lg) {
                    if case .none = viewModel.emptyState {
                        weekNavigator
                    }

                    // Tab Picker
                    Picker("Chế độ", selection: $viewModel.selectedTab) {
                        ForEach(ChartTab.allCases, id: \.self) { tab in
                            Text(tab.rawValue).tag(tab)
                        }
                    }
                    .pickerStyle(.segmented)

                    // Chart Content
                    if viewModel.selectedTab == .weekly {
                        MoodLineChart(dataPoints: viewModel.lineChartData)
                            .frame(height: 220)
                            .padding(AppTokens.Spacing.md)
                            .background(Color.appSurfaceElevated)
                            .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.lg, style: .continuous))
                            .shadow(color: Color.black.opacity(0.04), radius: 8, x: 0, y: 2)
                    }

                    if viewModel.selectedTab == .correlation {
                        if viewModel.correlationData.isEmpty {
                            emptyCorrelationState
                        } else {
                            CorrelationBarChart(data: viewModel.correlationData)
                                .frame(height: min(CGFloat(viewModel.correlationData.count) * 40 + 32, 280))
                                .padding(AppTokens.Spacing.md)
                                .background(Color.appSurfaceElevated)
                                .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.lg, style: .continuous))
                                .shadow(color: Color.black.opacity(0.04), radius: 8, x: 0, y: 2)
                        }
                    }

                    // Top Activities
                    if let top = viewModel.topActivities {
                        TopActivitiesList(data: top)
                            .padding(AppTokens.Spacing.md)
                            .background(Color.appSurfaceElevated)
                            .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.lg, style: .continuous))
                            .shadow(color: Color.black.opacity(0.04), radius: 8, x: 0, y: 2)
                    }

                    // Empty States
                    if case .noData = viewModel.emptyState {
                        emptyNoDataState
                    } else if case .notEnoughDays(let missing) = viewModel.emptyState {
                        emptyNotEnoughDays(missing: missing)
                    }

                    Spacer()
                }
                .padding(.horizontal, AppTokens.Spacing.md)
                .offset(y: -AppTokens.Spacing.lg)
            }
        }
        .background(Color.appBackground)
        .ignoresSafeArea(edges: .top)
        .toolbar {
            ToolbarItem(placement: .topBarTrailing) {
                Button(action: shareChart) {
                    Image(systemName: "square.and.arrow.up")
                        .foregroundColor(Color.appAccent)
                }
            }
        }
        .onAppear { viewModel.loadData() }
    }

    private var weekNavigator: some View {
        HStack {
            Button(action: viewModel.goToPreviousWeek) {
                Image(systemName: "chevron.left")
                    .font(.system(size: 16, weight: .semibold))
                    .foregroundColor(Color.appAccent)
            }

            Spacer()

            VStack(spacing: 2) {
                Text(viewModel.weekLabel)
                    .font(AppTokens.Font.subhead(.semibold))
                    .foregroundColor(Color.appTextPrimary)
            }

            Spacer()

            Button(action: viewModel.goToNextWeek) {
                Image(systemName: "chevron.right")
                    .font(.system(size: 16, weight: .semibold))
                    .foregroundColor(viewModel.canGoNext ? Color.appAccent : Color.appTextTertiary)
            }
            .disabled(!viewModel.canGoNext)
        }
        .padding(.horizontal, AppTokens.Spacing.xs)
    }

    private var emptyNoDataState: some View {
        VStack(spacing: AppTokens.Spacing.md) {
            ZStack {
                Circle()
                    .fill(Color.appAccentSoft)
                    .frame(width: 80, height: 80)
                Image(systemName: "chart.xyaxis.line")
                    .font(.system(size: 32))
                    .foregroundColor(Color.appAccent)
            }

            Text("Bắt đầu check-in để xem biểu đồ")
                .font(AppTokens.Font.headline())
                .foregroundColor(Color.appTextSecondary)
                .multilineTextAlignment(.center)

            SkeuButton("Check-in ngay", style: .primary) {
                onNavigateToCheckin()
            }
            .frame(maxWidth: 200)
        }
        .padding(.vertical, AppTokens.Spacing.xl)
    }

    private func emptyNotEnoughDays(missing: Int) -> some View {
        VStack(spacing: AppTokens.Spacing.md) {
            ZStack {
                Circle()
                    .fill(Color.appAccentSoft)
                    .frame(width: 80, height: 80)
                Image(systemName: "calendar.badge.clock")
                    .font(.system(size: 28))
                    .foregroundColor(Color.appAccent)
            }

            Text("Cần thêm \(missing) ngày nữa")
                .font(AppTokens.Font.headline())
                .foregroundColor(Color.appTextSecondary)

            ProgressView(value: Float(3 - missing), total: 3)
                .tint(Color.appAccent)
                .frame(width: 140)

            SkeuButton("Check-in ngay", style: .primary) {
                onNavigateToCheckin()
            }
            .frame(maxWidth: 200)
        }
        .padding(.vertical, AppTokens.Spacing.xl)
    }

    private var emptyCorrelationState: some View {
        VStack(spacing: AppTokens.Spacing.md) {
            Image(systemName: "rectangle.3.group")
                .font(.system(size: 32))
                .foregroundColor(Color.appTextTertiary)
            Text("Thêm hoạt động khi check-in\nđể xem tương quan")
                .font(AppTokens.Font.subhead())
                .foregroundColor(Color.appTextSecondary)
                .multilineTextAlignment(.center)
        }
        .padding(.vertical, AppTokens.Spacing.xl)
    }

    private func shareChart() {
        guard let image = viewModel.renderChartToImage() else { return }
        let activityVC = UIActivityViewController(activityItems: [image], applicationActivities: nil)
        guard let windowScene = UIApplication.shared.connectedScenes.first as? UIWindowScene,
              let root = windowScene.windows.first?.rootViewController else { return }
        root.present(activityVC, animated: true)
    }
}

#Preview {
    NavigationStack {
        ChartsView(onNavigateToCheckin: {})
            .environment(\.managedObjectContext, CoreDataStack.preview.container.viewContext)
    }
}
