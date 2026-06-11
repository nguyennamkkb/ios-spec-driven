import SwiftUI
import CoreData

struct ContentView: View {
    @State private var selectedTab: Int = Tab.checkin.rawValue
    @State private var editingEntryId: UUID? = nil

    private var tabs: [SkeuTabItem] {
        Tab.allCases.map { tab in
            SkeuTabItem(title: tab.title, icon: tab.systemImage)
        }
    }

    var body: some View {
        ZStack(alignment: .bottom) {
            Color.appBackground
                .ignoresSafeArea()

            Group {
                switch Tab(rawValue: selectedTab) {
                case .checkin:
                    CheckInView(editingEntryId: editingEntryId)
                case .feed:
                    NavigationStack {
                        FeedView(
                            onEditEntry: { id in
                                editingEntryId = id
                                selectedTab = Tab.checkin.rawValue
                            },
                            onNavigateToCheckin: {
                                selectedTab = Tab.checkin.rawValue
                            }
                        )
                    }
                case .charts:
                    NavigationStack {
                        ChartsView(onNavigateToCheckin: { selectedTab = Tab.checkin.rawValue })
                    }
                case .goals:
                    GoalsView()
                case .settings:
                    SettingsView()
                case .none:
                    CheckInView(editingEntryId: editingEntryId)
                }
            }
            .frame(maxWidth: .infinity, maxHeight: .infinity)

            SkeuTabBar(selectedTab: $selectedTab, tabs: tabs)
        }
    }
}

enum Tab: Int, CaseIterable {
    case checkin = 0
    case feed = 1
    case charts = 2
    case goals = 3
    case settings = 4

    var title: String {
        switch self {
        case .checkin: return "Check-in"
        case .feed: return "Feed"
        case .charts: return "Biểu đồ"
        case .goals: return "Mục tiêu"
        case .settings: return "Cài đặt"
        }
    }

    var systemImage: String {
        switch self {
        case .checkin: return "face.smiling"
        case .feed: return "list.bullet"
        case .charts: return "chart.xyaxis.line"
        case .goals: return "target"
        case .settings: return "gearshape"
        }
    }
}

#Preview {
    ContentView()
        .environment(\.managedObjectContext, CoreDataStack.preview.container.viewContext)
        .environmentObject(ThemeManager())
}
