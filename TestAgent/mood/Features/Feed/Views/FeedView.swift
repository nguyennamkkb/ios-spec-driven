import SwiftUI
import CoreData

struct FeedView: View {
    @StateObject private var viewModel: FeedViewModel
    @StateObject private var streakViewModel: StreakViewModel
    @StateObject private var reportViewModel: ReportViewModel
    @Environment(\.managedObjectContext) private var viewContext
    @State private var showEntryDetail: Bool = false
    @State private var showStreakCard: Bool = false
    @State private var showReport: Bool = false
    let onEditEntry: (UUID) -> Void
    let onNavigateToCheckin: () -> Void

    init(onEditEntry: @escaping (UUID) -> Void, onNavigateToCheckin: @escaping () -> Void) {
        self.onEditEntry = onEditEntry
        self.onNavigateToCheckin = onNavigateToCheckin
        let context = CoreDataStack.shared.container.viewContext
        _viewModel = StateObject(wrappedValue: FeedViewModel(viewContext: context))
        _streakViewModel = StateObject(wrappedValue: StreakViewModel(viewContext: context))
        _reportViewModel = StateObject(wrappedValue: ReportViewModel(viewContext: context))
    }

    var body: some View {
        ZStack {
            if viewModel.entries.isEmpty && !viewModel.isLoading {
                emptyStateView
            } else {
                feedList
            }

            if let errorMessage = viewModel.errorMessage {
                VStack {
                    HStack(spacing: AppTokens.Spacing.sm) {
                        Image(systemName: "exclamationmark.triangle.fill")
                            .foregroundColor(Color.appError)
                        Text(errorMessage)
                            .font(AppTokens.Font.callout())
                            .foregroundColor(Color.appError)
                    }
                    .padding(.horizontal, AppTokens.Spacing.md)
                    .padding(.vertical, AppTokens.Spacing.sm)
                    .background(Color.appErrorSoft)
                    .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous))
                    .padding(.top, AppTokens.Spacing.sm)
                    Spacer()
                }
            }
        }
        .background(Color.appBackground)
        .onAppear {
            viewModel.fetchEntries()
            streakViewModel.refresh()
            reportViewModel.generate(for: Date())
        }
        .sheet(isPresented: $showEntryDetail) {
            if let entry = viewModel.selectedEntry {
                EntryDetailSheet(
                    entry: entry,
                    onEdit: { id in onEditEntry(id) },
                    onDelete: { entryToDelete in viewModel.deleteEntry(entryToDelete) }
                )
            }
        }
        .sheet(isPresented: $viewModel.showCalendar) {
            CalendarView(entries: viewModel.entries)
        }
        .sheet(isPresented: $showStreakCard) {
            StreakCardModal(
                currentStreak: streakViewModel.currentStreak,
                bestStreak: streakViewModel.bestStreak,
                weekDays: streakViewModel.weekDays
            )
            .presentationDetents([.medium, .large])
        }
        .navigationDestination(isPresented: $showReport) {
            WeeklyReportView()
        }
    }

    private var emptyStateView: some View {
        VStack(spacing: AppTokens.Spacing.lg) {
            Spacer()

            ZStack {
                Circle()
                    .fill(Color.appAccentSoft)
                    .frame(width: 100, height: 100)

                Image(systemName: "chart.line.uptrend.xyaxis")
                    .font(.system(size: 44))
                    .foregroundColor(Color.appAccent)
            }

            VStack(spacing: AppTokens.Spacing.sm) {
                Text("Bắt đầu theo dõi")
                    .font(AppTokens.Font.title2(.bold))
                    .foregroundColor(Color.appTextPrimary)

                Text("Check-in mỗi ngày để xem lại\nhành trình cảm xúc của bạn")
                    .font(AppTokens.Font.body())
                    .foregroundColor(Color.appTextSecondary)
                    .multilineTextAlignment(.center)
            }

            SkeuButton("Check-in ngay", style: .primary, icon: "plus") {
                onNavigateToCheckin()
            }
            .frame(maxWidth: 220)

            Spacer()
        }
        .padding(AppTokens.Spacing.xl)
    }

    private var feedList: some View {
        ScrollView {
            LazyVStack(spacing: AppTokens.Spacing.md) {
                // Streak + Report Section
                VStack(spacing: AppTokens.Spacing.sm) {
                    if streakViewModel.currentStreak > 0 {
                        StreakBadge(
                            streak: streakViewModel.currentStreak,
                            warning: streakViewModel.streakWarning,
                            onTap: { showStreakCard = true }
                        )
                    }

                    if let cardData = reportViewModel.cardData {
                        ReportCard(data: cardData, onTap: { showReport = true })
                    }
                }
                .padding(.horizontal, AppTokens.Spacing.md)

                // Entries Header
                if !viewModel.entries.isEmpty {
                    HStack {
                        Text("Lịch sử")
                            .font(AppTokens.Font.headline())
                            .foregroundColor(Color.appTextPrimary)
                        Spacer()
                        Text("\(viewModel.entries.count) entries")
                            .font(AppTokens.Font.caption())
                            .foregroundColor(Color.appTextTertiary)
                    }
                    .padding(.horizontal, AppTokens.Spacing.md)
                    .padding(.top, AppTokens.Spacing.sm)
                }

                // Entry Rows
                ForEach(Array(viewModel.entries.enumerated()), id: \.element.id) { index, entry in
                    FeedRow(
                        entry: entry,
                        onDelete: { viewModel.deleteEntry($0) },
                        onTap: { entry in
                            viewModel.selectedEntry = entry
                            showEntryDetail = true
                        }
                    )
                    .padding(.horizontal, AppTokens.Spacing.md)
                    .onAppear {
                        if index >= viewModel.entries.count - 3 {
                            viewModel.loadMore()
                        }
                    }
                }
            }
            .padding(.vertical, AppTokens.Spacing.sm)
        }
        .refreshable { viewModel.refresh() }
        .toolbar {
            ToolbarItem(placement: .navigationBarTrailing) {
                Button(action: { viewModel.showCalendar.toggle() }) {
                    Image(systemName: "calendar")
                        .foregroundColor(Color.appAccent)
                }
            }
        }
    }
}

#Preview {
    FeedView(onEditEntry: { _ in }, onNavigateToCheckin: {})
        .environment(\.managedObjectContext, CoreDataStack.preview.container.viewContext)
}
