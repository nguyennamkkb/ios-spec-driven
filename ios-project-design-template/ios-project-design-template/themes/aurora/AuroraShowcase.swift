import SwiftUI

struct AuroraShowcase: View {
    @State private var habits = sampleHabits
    @State private var overallProgress: Double = 0.6

    @State private var searchText = ""
    @State private var textFieldText = ""
    @State private var toggleOn = true
    @State private var stepperValue = 3
    @State private var segmentSelection = "Morning"
    @State private var selectedColor = "#7C3AED"
    @State private var selectedDate = Date()
    @State private var selectedTime = Date()
    @State private var pickerSelection = "Stats"
    @State private var pickerOpen = false

    @State private var showToast = false
    @State private var toastMessage = "Progress saved!"
    @State private var showModal = false
    @State private var showAlert = false
    @State private var showActionSheet = false
    @State private var showDrawer = false
    @State private var drawerSelection: String? = nil

    @State private var isAccordionExpanded = true
    @State private var currentPage = 0
    @State private var selectedCategory: String? = nil
    @State private var selectedBreadcrumb = "home"
    @State private var selectedCalendarDate = Date()
    @State private var selectedCalendarMiniDate = Date()
    @State private var swipeOpen = false

    @State private var checklistItems: [AuroraChecklistItem] = [
        AuroraChecklistItem(text: "Morning meditation", isChecked: true),
        AuroraChecklistItem(text: "Read 20 pages", isChecked: true),
        AuroraChecklistItem(text: "Exercise 30 min"),
        AuroraChecklistItem(text: "Drink 8 glasses of water", isChecked: true),
        AuroraChecklistItem(text: "Sleep before 11 PM"),
    ]

    var body: some View {
        AuroraGradientBackground {
            ZStack {
                ScrollView(showsIndicators: false) {
                    VStack(spacing: AuroraTheme.Spacing.lg) {
                        headerSection
                        progressSection
                        habitsSection
                        statsSection
                        chartsSection
                        dataCardsSection
                        inputsSection
                        pickingSection
                        navigationSection
                        listGridSection
                        feedbackSection
                        statusSection
                        mediaSection
                        stateSection
                        moreSection
                        swipeSection
                        actionsSection
                        ctaSection
                    }
                    .padding(AuroraTheme.Spacing.lg)
                }

                AuroraFAB(icon: "sparkles") { showToast = true }
                    .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .bottomTrailing)
                    .padding(.trailing, 20)
                    .padding(.bottom, 20)

                AuroraModal(isPresented: $showModal) {
                    VStack(spacing: AuroraTheme.Spacing.md) {
                        Text("New Habit")
                            .font(AuroraTheme.Typography.heading)
                            .foregroundColor(AuroraTheme.Colors.textPrimary)
                        AuroraTextField("Title", text: $textFieldText, placeholder: "Habit name")
                        AuroraTextField("Note", text: $textFieldText, placeholder: "Add a note...", axis: .vertical)
                            .frame(minHeight: 80)
                        AuroraButton("Save", icon: "checkmark") { showModal = false }
                    }
                }

                AuroraAlert(
                    isPresented: $showAlert,
                    title: "Complete All?",
                    message: "Mark all habits as done for today.",
                    actions: [.cancel("Cancel"), .confirm("Confirm", destructive: false)]
                ) { _ in }

                AuroraActionSheet(
                    isPresented: $showActionSheet,
                    title: "Choose Action",
                    items: [
                        AuroraActionItem(icon: "pencil", title: "Edit"),
                        AuroraActionItem(icon: "square.and.arrow.up", title: "Share"),
                        AuroraActionItem(icon: "trash", title: "Delete", destructive: true),
                    ]
                ) { _ in }

                AuroraDrawer(
                    items: [
                        AuroraDrawerItem(id: "dashboard", icon: "square.grid.2x2", title: "Dashboard"),
                        AuroraDrawerItem(id: "habits", icon: "checklist", title: "Habits", count: 5),
                        AuroraDrawerItem(id: "stats", icon: "chart.bar", title: "Statistics"),
                        AuroraDrawerItem(id: "settings", icon: "gearshape", title: "Settings"),
                    ],
                    selection: $drawerSelection,
                    isOpen: $showDrawer,
                    headerTitle: "Aurora",
                    headerSubtitle: "wellness tracker"
                )
            }
            .auroraToast(isPresented: $showToast, message: toastMessage, type: .success)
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
                Button { showDrawer = true } label: {
                    Image(systemName: "line.3.horizontal")
                        .font(.system(size: 20, weight: .bold))
                        .foregroundColor(AuroraTheme.Colors.textPrimary)
                        .padding(12)
                        .background(.ultraThinMaterial)
                        .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
                }
                .buttonStyle(PlainButtonStyle())
            }
            AuroraGlassCard {
                HStack(spacing: AuroraTheme.Spacing.sm) {
                    Image(systemName: "sparkles").font(.system(size: 16, weight: .semibold)).foregroundColor(AuroraTheme.Colors.amberPastel)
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
                            LinearGradient(colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentMid, AuroraTheme.Colors.accentEnd], startPoint: .topLeading, endPoint: .bottomTrailing),
                            style: StrokeStyle(lineWidth: 8, lineCap: .round)
                        )
                        .rotationEffect(.degrees(-90))
                        .frame(width: 100, height: 100)
                    VStack(spacing: 0) {
                        Text("\(Int(overallProgress * 100))").font(AuroraDesignTokens.Typography.largeNumber).foregroundColor(AuroraTheme.Colors.textPrimary)
                        Text("%").font(.system(size: 14, weight: .semibold, design: .rounded)).foregroundColor(AuroraTheme.Colors.textTertiary)
                    }
                }
                VStack(alignment: .leading, spacing: 4) {
                    Text("Daily Progress").font(AuroraTheme.Typography.subheadline).foregroundColor(AuroraTheme.Colors.textPrimary)
                    Text("3 of 5 habits completed").font(AuroraTheme.Typography.caption).foregroundColor(AuroraTheme.Colors.textTertiary)
                    Button { withAnimation(.interactiveSpring()) { overallProgress = min(1, overallProgress + 0.2) } } label: {
                        Text("Log Progress")
                            .font(.system(size: 13, weight: .semibold, design: .rounded))
                            .foregroundColor(.white)
                            .padding(.horizontal, 16).padding(.vertical, 8)
                            .background(LinearGradient(colors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd], startPoint: .leading, endPoint: .trailing))
                            .clipShape(RoundedRectangle(cornerRadius: 20))
                    }
                    .buttonStyle(PlainButtonStyle())
                }
            }
        }
    }

    private var habitsSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            Text("Today's Habits").font(AuroraTheme.Typography.heading).foregroundColor(AuroraTheme.Colors.textPrimary)
            ForEach(Array(habits.enumerated()), id: \.element.id) { index, habit in
                AuroraHabitCard(habit: habit, onToggle: {
                    withAnimation(AuroraDesignTokens.Animation.spring) {
                        habits[index].isDone.toggle()
                        habits[index].progress = habits[index].isDone ? 1 : 0
                        let doneCount = habits.filter(\.isDone).count
                        withAnimation(.interactiveSpring()) { overallProgress = Double(doneCount) / Double(habits.count) }
                    }
                })
            }
        }
    }

    private var statsSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Stats & Metrics")
            LazyVGrid(columns: [GridItem(.flexible()), GridItem(.flexible())], spacing: AuroraTheme.Spacing.sm) {
                AuroraStatCard(data: AuroraStatData(icon: "flame", label: "Streak", value: "7", trend: "+2", isUp: true, color: AuroraTheme.Colors.amberPastel))
                AuroraStatCard(data: AuroraStatData(icon: "figure.run", label: "Workouts", value: "12", trend: "+3", isUp: true, color: AuroraTheme.Colors.accent))
                AuroraStatCard(data: AuroraStatData(icon: "book.fill", label: "Pages Read", value: "84", trend: "+12", isUp: true, color: AuroraTheme.Colors.bluePastel))
                AuroraStatCard(data: AuroraStatData(icon: "drop.fill", label: "Hydration", value: "6", trend: "-1", isUp: false, color: AuroraTheme.Colors.colorWarning))
            }
            AuroraMetricRow(items: [
                AuroraMetricItem(label: "Mindfulness", value: "24 min", color: AuroraTheme.Colors.accentStart),
                AuroraMetricItem(label: "Steps", value: "6,842", color: AuroraTheme.Colors.bluePastel),
                AuroraMetricItem(label: "Sleep", value: "7.2 h", color: AuroraTheme.Colors.amberPastel),
            ])
        }
    }

    private var chartsSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Charts")
            AuroraBarChart(title: "Weekly Activity", items: [
                AuroraBarItem(label: "M", value: 0.6, color: AuroraTheme.Colors.accentStart),
                AuroraBarItem(label: "T", value: 0.8, color: AuroraTheme.Colors.accent),
                AuroraBarItem(label: "W", value: 0.4, color: AuroraTheme.Colors.accentMid),
                AuroraBarItem(label: "T", value: 0.9, color: AuroraTheme.Colors.accent),
                AuroraBarItem(label: "F", value: 0.7, color: AuroraTheme.Colors.accentStart),
                AuroraBarItem(label: "S", value: 1.0, color: AuroraTheme.Colors.accentMid),
                AuroraBarItem(label: "S", value: 0.5, color: AuroraTheme.Colors.bluePastel),
            ])
            AuroraLineChart(title: "Mood Trend", points: [
                AuroraLinePoint(label: "Mon", value: 0.5),
                AuroraLinePoint(label: "Tue", value: 0.7),
                AuroraLinePoint(label: "Wed", value: 0.6),
                AuroraLinePoint(label: "Thu", value: 0.9),
                AuroraLinePoint(label: "Fri", value: 0.8),
                AuroraLinePoint(label: "Sat", value: 1.0),
                AuroraLinePoint(label: "Sun", value: 0.7),
            ])
            AuroraPieChart(title: "Time Distribution", slices: [
                AuroraPieSlice(label: "Sleep", value: 7, color: AuroraTheme.Colors.bluePastel),
                AuroraPieSlice(label: "Work", value: 8, color: AuroraTheme.Colors.accent),
                AuroraPieSlice(label: "Exercise", value: 1, color: AuroraTheme.Colors.amberPastel),
                AuroraPieSlice(label: "Leisure", value: 4, color: AuroraTheme.Colors.accentMid),
                AuroraPieSlice(label: "Other", value: 4, color: AuroraTheme.Colors.colorSuccess),
            ])
            AuroraMiniChartCard(title: "Heart Rate", value: "72 bpm", points: [
                AuroraMiniChartPoint(label: "6a", value: 0.6),
                AuroraMiniChartPoint(label: "9a", value: 0.8),
                AuroraMiniChartPoint(label: "12p", value: 0.7),
                AuroraMiniChartPoint(label: "3p", value: 0.9),
                AuroraMiniChartPoint(label: "6p", value: 0.75),
                AuroraMiniChartPoint(label: "9p", value: 0.65),
            ], color: AuroraTheme.Colors.destructive)
        }
    }

    private var dataCardsSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Data Cards")
            AuroraSummaryCard(title: "Daily Summary", items: [
                AuroraSummaryItem(label: "Calories", value: "1,840", color: AuroraTheme.Colors.amberPastel),
                AuroraSummaryItem(label: "Protein", value: "92g", color: AuroraTheme.Colors.accentStart),
                AuroraSummaryItem(label: "Carbs", value: "210g", color: AuroraTheme.Colors.bluePastel),
                AuroraSummaryItem(label: "Fat", value: "48g", color: AuroraTheme.Colors.accentMid),
            ])
            AuroraActivityCard(title: "Recent Activity", items: [
                AuroraActivityItem(icon: "lungs.fill", title: "Meditation", subtitle: "10 min session", time: "8:00 AM", color: AuroraTheme.Colors.accentStart),
                AuroraActivityItem(icon: "book.fill", title: "Reading", subtitle: "20 pages", time: "12:30 PM", color: AuroraTheme.Colors.bluePastel),
                AuroraActivityItem(icon: "figure.run", title: "Running", subtitle: "3.2 km", time: "6:00 PM", color: AuroraTheme.Colors.amberPastel),
            ])
            AuroraProgressCard(title: "Weekly Goal", progress: 0.7, value: "7/10", color: AuroraTheme.Colors.accent)
            AuroraTableCard(title: "Nutrition Log", rows: [
                AuroraTableRow(icon: "cup.and.saucer", title: "Breakfast", subtitle: "Oatmeal + berries", value: "320 cal"),
                AuroraTableRow(icon: "fork.knife", title: "Lunch", subtitle: "Chicken salad", value: "520 cal"),
                AuroraTableRow(icon: "moon.stars", title: "Dinner", subtitle: "Grilled fish + veggies", value: "480 cal"),
            ])
        }
    }

    private var inputsSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Inputs")
            AuroraTextField("Note", text: $textFieldText, placeholder: "Type something...")
            HStack(spacing: 16) {
                AuroraToggle(isOn: $toggleOn, title: "Dark Mode")
                Spacer()
                AuroraStepper("Quantity", value: $stepperValue, range: 1...20, step: 1)
            }
            AuroraSegment(options: ["Morning", "Afternoon", "Evening"], selection: $segmentSelection)
            AuroraSearchBar(text: $searchText, placeholder: "Search habits...")
        }
    }

    private var pickingSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Pickers")
            AuroraColorPicker("Theme Color", selectedColor: $selectedColor)
            AuroraDatePicker("Date", date: $selectedDate, mode: .date)
            AuroraTimePicker("Time", date: $selectedTime)
            AuroraPicker("View", selection: $pickerSelection, options: [
                (title: "Stats", value: "Stats"),
                (title: "Habits", value: "Habits"),
                (title: "Goals", value: "Goals"),
            ], isOpen: $pickerOpen)
        }
    }

    private var navigationSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Navigation")
            AuroraAccordion("Quick Tips", count: 3, isExpanded: $isAccordionExpanded) {
                VStack(alignment: .leading, spacing: 8) {
                    Text("💡 Stay consistent with small daily goals.")
                        .font(AuroraTheme.Typography.body).foregroundColor(AuroraTheme.Colors.textSecondary)
                    Text("🧘 Take 5-minute mindfulness breaks.")
                        .font(AuroraTheme.Typography.body).foregroundColor(AuroraTheme.Colors.textSecondary)
                    Text("💧 Drink water first thing in the morning.")
                        .font(AuroraTheme.Typography.body).foregroundColor(AuroraTheme.Colors.textSecondary)
                }
                .padding(.vertical, 8)
            }
            AuroraBreadcrumb(items: [
                AuroraBreadcrumbItem(id: "home", title: "Home"),
                AuroraBreadcrumbItem(id: "habits", title: "Habits"),
                AuroraBreadcrumbItem(id: "details", title: "Details"),
            ], onSelect: { selectedBreadcrumb = $0 })
            AuroraCategoryBar(items: [
                AuroraCategoryItem(id: "all", icon: "square.grid.2x2", title: "All", count: 12),
                AuroraCategoryItem(id: "mind", icon: "brain", title: "Mind", count: 4, color: AuroraTheme.Colors.accentStart),
                AuroraCategoryItem(id: "body", icon: "figure.run", title: "Body", count: 5, color: AuroraTheme.Colors.bluePastel),
                AuroraCategoryItem(id: "soul", icon: "sparkles", title: "Soul", count: 3, color: AuroraTheme.Colors.amberPastel),
            ], selection: $selectedCategory)

            AuroraHeader(title: "Dashboard", subtitle: "Your progress at a glance", leading: [
                AuroraHeaderAction(icon: "bell.fill", action: {})
            ], trailing: [
                AuroraHeaderAction(icon: "gearshape.fill", action: {}),
                AuroraHeaderAction(icon: "plus.circle.fill", action: {}),
            ])
        }
    }

    private var listGridSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Lists & Grids")
            AuroraListView(Self.sampleListItems, showsDividers: true) { item in
                HStack(spacing: 12) {
                    Image(systemName: item.icon).font(.system(size: 18, weight: .bold)).foregroundColor(item.color)
                    VStack(alignment: .leading, spacing: 2) {
                        Text(item.title).font(AuroraTheme.Typography.subheadline).foregroundColor(AuroraTheme.Colors.textPrimary)
                        Text(item.subtitle).font(AuroraTheme.Typography.caption).foregroundColor(AuroraTheme.Colors.textTertiary)
                    }
                }
                .padding(.vertical, 4)
            }
            AuroraGridView(Self.sampleGridItems, columns: 2) { item in
                VStack(spacing: 8) {
                    Image(systemName: item.icon).font(.system(size: 28, weight: .bold)).foregroundColor(.white)
                    Text(item.title).font(.system(size: 11, weight: .semibold, design: .rounded)).foregroundColor(.white)
                }
                .frame(maxWidth: .infinity)
                .padding(16)
                .background(item.color.opacity(0.7))
                .clipShape(RoundedRectangle(cornerRadius: AuroraTheme.Border.radiusSmall))
            }
            AuroraCalendarMini(selectedDate: $selectedCalendarMiniDate)
            AuroraPageControl(count: 4, currentIndex: $currentPage, activeColor: AuroraTheme.Colors.accent, inactiveColor: AuroraTheme.Colors.border.opacity(0.3))
        }
    }

    private var feedbackSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Feedback")
            HStack(spacing: 12) {
                AuroraBadge(5)
                AuroraBadge(42)
                AuroraBadge(128)
            }
            HStack(spacing: 8) {
                AuroraTag("Mindfulness")
                AuroraTag("Health", isSelected: true)
                AuroraTag("Growth")
            }
            AuroraProgress(0.65, showLabel: true)
            AuroraProgressRing(title: "Daily Goal", progress: 0.75, color: AuroraTheme.Colors.accentMid, size: 100, lineWidth: 10)
        }
    }

    private var statusSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Status & Achievements")
            AuroraStreak(count: 7, best: 12, unit: "day")

            AuroraChecklist(items: $checklistItems)

            AuroraMilestoneCard(milestone: AuroraMilestoneData(icon: "figure.run", title: "Running", value: 42, target: 50, unit: "km"))
            AuroraMilestoneList(milestones: [
                AuroraMilestoneData(icon: "book.fill", title: "Reading", value: 10, target: 10, unit: "books"),
                AuroraMilestoneData(icon: "lungs.fill", title: "Meditation", value: 25, target: 30, unit: "days"),
                AuroraMilestoneData(icon: "drop.fill", title: "Hydration", value: 180, target: 200, unit: "glasses"),
            ])
            AuroraAchievementCard(achievement: AuroraAchievementData(icon: "flame", title: "Week Warrior", description: "7-day streak", isUnlocked: true))
            AuroraAchievementGrid(achievements: [
                AuroraAchievementData(icon: "flame", title: "Week Warrior", description: "7-day streak", isUnlocked: true),
                AuroraAchievementData(icon: "star.fill", title: "Early Riser", description: "Wake up at 6 AM", isUnlocked: false, progress: 0.6),
                AuroraAchievementData(icon: "book.fill", title: "Bookworm", description: "Read 10 books", progress: 0.3),
                AuroraAchievementData(icon: "figure.run", title: "Marathoner", description: "Run 42 km", progress: 0.15),
            ])
        }
    }

    private var mediaSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Media & Profile")
            HStack(spacing: 16) {
                AuroraAvatar(initials: "AN", size: 56)
                AuroraAvatar(initials: "JD", size: 40)
                AuroraAvatar(initials: "MK", size: 32)
            }
            AuroraAvatarCard(initials: "AN", name: "Alex Nova", role: "Wellness Enthusiast", stats: [
                ("Habits", "12"),
                ("Streak", "7"),
                ("Level", "Gold"),
            ])
            AuroraNoteCard(title: "Morning Reflection", content: "Today was a productive day. I completed all my habits and felt great throughout the morning meditation session.", date: Date(), tags: ["mindfulness", "morning"], isPinned: true, action: {})
        }
    }

    private var stateSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("States")
            AuroraEmptyState(icon: "sparkles.magnifyingglass", title: "No Results", message: "Try a different search term.", actionTitle: "Clear Filters", action: {})
            AuroraShimmerCard()
            AuroraSkeletonList(count: 2)
        }
    }

    private var moreSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("More Components")
            AuroraKeyValue(key: "Version", value: "1.0.0")
            AuroraKeyValue(key: "Device", value: "iPhone 17 Pro", valueColor: AuroraTheme.Colors.accent)
            AuroraArchiveCard(item: AuroraArchiveItem(title: "Old Notes", subtitle: "March 2026", folder: "Archive"), onRestore: {}, onDelete: {})
            AuroraMenu(title: "Quick Actions", items: [
                AuroraMenuItem(icon: "pencil", title: "Edit"),
                AuroraMenuItem(icon: "square.and.arrow.up", title: "Share"),
                AuroraMenuItem(icon: "trash", title: "Delete", destructive: true),
            ], isOpen: .constant(false)) { _ in }
            AuroraDivider()
            AuroraCarousel(pages: carouselPages, showsIndicator: true, cardPadding: 8)
        }
    }

    private var swipeSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Swipe Actions")
            AuroraSwipeCard(actions: [
                AuroraSwipeAction(icon: "checkmark.circle.fill", color: AuroraTheme.Colors.colorSuccess, action: { showToast = true; toastMessage = "Marked complete!" }),
                AuroraSwipeAction(icon: "star.fill", color: AuroraTheme.Colors.amberPastel, action: { showToast = true; toastMessage = "Marked favorite!" }),
                AuroraSwipeAction(icon: "trash.fill", color: AuroraTheme.Colors.destructive, action: { showToast = true; toastMessage = "Deleted!" }),
            ], isOpen: $swipeOpen) {
                AuroraGlassCard {
                    HStack {
                        Image(systemName: "note.text").font(.title2).foregroundColor(AuroraTheme.Colors.accent)
                        VStack(alignment: .leading, spacing: 2) {
                            Text("Swipe me left").font(AuroraTheme.Typography.subheadline).foregroundColor(AuroraTheme.Colors.textPrimary)
                            Text("Reveal actions").font(AuroraTheme.Typography.caption).foregroundColor(AuroraTheme.Colors.textTertiary)
                        }
                        Spacer()
                    }
                }
            }
        }
    }

    private var actionsSection: some View {
        VStack(alignment: .leading, spacing: AuroraTheme.Spacing.sm) {
            sectionHeader("Actions & Dialogs")
            AuroraCard {
                VStack(spacing: 12) {
                    AuroraButton("Show Modal", icon: "sparkles.rainbow") { showModal = true }
                    AuroraButton("Show Alert", icon: "exclamationmark.triangle") { showAlert = true }
                    AuroraButton("Show Options", icon: "list.bullet") { showActionSheet = true }
                    AuroraSecondaryButton("Trigger Toast") { showToast = true; toastMessage = "Hello from Aurora!" }
                }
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
                showToast = true
                toastMessage = "All habits completed! 🎉"
            }
            AuroraSecondaryButton("Add New Habit") { showToast = true; toastMessage = "New habit added!" }
        }
    }

    private func sectionHeader(_ title: String) -> some View {
        Text(title.uppercased())
            .font(AuroraTheme.Typography.caption)
            .foregroundColor(AuroraTheme.Colors.textTertiary)
            .padding(.top, 4)
    }

    private static let sampleListItems: [ListSampleItem] = [
        ListSampleItem(icon: "lungs.fill", title: "Meditation", subtitle: "10 minutes today", color: AuroraTheme.Colors.accentStart),
        ListSampleItem(icon: "book.fill", title: "Reading", subtitle: "20 pages", color: AuroraTheme.Colors.bluePastel),
        ListSampleItem(icon: "figure.run", title: "Running", subtitle: "3.2 km", color: AuroraTheme.Colors.amberPastel),
    ]

    private static let sampleGridItems: [GridSampleItem] = [
        GridSampleItem(icon: "lungs.fill", title: "Breathe", color: AuroraTheme.Colors.accentStart),
        GridSampleItem(icon: "book.fill", title: "Read", color: AuroraTheme.Colors.bluePastel),
        GridSampleItem(icon: "figure.run", title: "Move", color: AuroraTheme.Colors.amberPastel),
        GridSampleItem(icon: "drop.fill", title: "Hydrate", color: AuroraTheme.Colors.colorSuccess),
    ]

    private var carouselPages: [Text] {
        [
            Text("🧘 Mindfulness").font(.title2.weight(.bold)),
            Text("💪 daily workout").font(.title2.weight(.bold)),
            Text("📚 read more").font(.title2.weight(.bold)),
        ]
    }

    private static let sampleHabits: [AuroraHabitData] = [
        AuroraHabitData(icon: "lungs.fill", title: "Meditate", subtitle: "10 minutes", streak: 12, progress: 1, isDone: true, gradientColors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.accentEnd]),
        AuroraHabitData(icon: "book.fill", title: "Read", subtitle: "20 pages", streak: 5, progress: 0.6, gradientColors: [AuroraTheme.Colors.bluePastel, AuroraTheme.Colors.accentStart]),
        AuroraHabitData(icon: "figure.run", title: "Exercise", subtitle: "30 minutes", streak: 3, progress: 0, gradientColors: [AuroraTheme.Colors.accentEnd, AuroraTheme.Colors.amberPastel]),
        AuroraHabitData(icon: "drop.fill", title: "Drink Water", subtitle: "8 glasses", streak: 7, progress: 0.5, gradientColors: [AuroraTheme.Colors.bluePastel, AuroraTheme.Colors.colorSuccess]),
        AuroraHabitData(icon: "moon.fill", title: "Sleep Early", subtitle: "Before 11 PM", streak: 4, progress: 0, gradientColors: [AuroraTheme.Colors.accentStart, AuroraTheme.Colors.bluePastel]),
    ]
}

struct ListSampleItem: Identifiable {
    let id = UUID()
    let icon: String
    let title: String
    let subtitle: String
    let color: Color
}

struct GridSampleItem: Identifiable {
    let id = UUID()
    let icon: String
    let title: String
    let color: Color
}

#Preview {
    AuroraShowcase()
}
