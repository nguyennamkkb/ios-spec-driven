import SwiftUI
import CoreData

struct ActivityGrid: View {
    let activities: [Activity]
    @Binding var selectedIds: Set<String>
    @State private var showCreateSheet: Bool = false

    private let columns = Array(repeating: GridItem(.flexible(), spacing: AppTokens.Spacing.sm), count: 4)

    var body: some View {
        VStack(spacing: AppTokens.Spacing.md) {
            if activities.isEmpty {
                VStack(spacing: AppTokens.Spacing.sm) {
                    Image(systemName: "square.grid.2x2")
                        .font(.system(size: 32))
                        .foregroundColor(Color.appTextTertiary)
                    Text("Chưa có hoạt động")
                        .font(AppTokens.Font.subhead())
                        .foregroundColor(Color.appTextSecondary)
                }
                .padding(.vertical, AppTokens.Spacing.lg)
            } else {
                LazyVGrid(columns: columns, spacing: AppTokens.Spacing.sm) {
                    ForEach(activities, id: \.id) { activity in
                        let isSelected = selectedIds.contains(activity.id.uuidString)
                        SkeuChip(
                            text: "\(activity.emoji ?? "") \(activity.name)",
                            isSelected: isSelected,
                            onTap: {
                                if isSelected {
                                    selectedIds.remove(activity.id.uuidString)
                                } else {
                                    selectedIds.insert(activity.id.uuidString)
                                }
                            }
                        )
                        .frame(height: 40)
                    }
                }
            }

            Button(action: { showCreateSheet = true }) {
                Image(systemName: "plus.circle")
                    .font(.system(size: 24))
                    .foregroundColor(Color.appAccent)
            }
        }
        .sheet(isPresented: $showCreateSheet) {
            CreateActivitySheet(
                viewContext: CoreDataStack.shared.container.viewContext,
                onCreated: nil
            )
        }
    }
}

#Preview {
    let context = CoreDataStack.preview.container.viewContext
    let activities = (try? ActivityRepository(viewContext: context).fetchAll()) ?? []
    return ActivityGrid(activities: activities, selectedIds: .constant([]))
}
