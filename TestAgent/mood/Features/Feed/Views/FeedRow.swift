import SwiftUI
import CoreData

struct FeedRow: View {
    let entry: MoodEntry
    let onDelete: (MoodEntry) -> Void
    let onTap: (MoodEntry) -> Void

    @State private var showDeleteConfirm: Bool = false

    private static let dateFormatter: DateFormatter = {
        let f = DateFormatter()
        f.locale = Locale(identifier: "vi_VN")
        f.dateFormat = "EEEE, dd/MM"
        return f
    }()

    private static let timeFormatter: DateFormatter = {
        let f = DateFormatter()
        f.dateFormat = "HH:mm"
        return f
    }()

    var body: some View {
        Button(action: { onTap(entry) }) {
            HStack(spacing: 0) {
                // Mood Color Strip
                RoundedRectangle(cornerRadius: 2, style: .continuous)
                    .fill(Color.appMood(Int(entry.moodLevel)))
                    .frame(width: 4)

                HStack(spacing: AppTokens.Spacing.md) {
                    // Mood Emoji with background
                    ZStack {
                        RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous)
                            .fill(Color.appMoodSoft(Int(entry.moodLevel)))
                            .frame(width: 44, height: 44)

                        Text(entry.moodEmoji)
                            .font(.system(size: 24))
                    }

                    // Content
                    VStack(alignment: .leading, spacing: 3) {
                        Text(Self.dateFormatter.string(from: entry.createdAt))
                            .font(AppTokens.Font.subhead(.medium))
                            .foregroundColor(Color.appTextPrimary)
                            .lineLimit(1)

                        HStack(spacing: 4) {
                            let activities = entry.sortedActivities
                            ForEach(activities.prefix(3), id: \.id) { activity in
                                HStack(spacing: 2) {
                                    Text(activity.emoji)
                                        .font(.system(size: 10))
                                    Text(activity.name)
                                        .font(AppTokens.Font.caption2())
                                        .foregroundColor(Color.appTextSecondary)
                                }
                                .padding(.horizontal, 6)
                                .padding(.vertical, 2)
                                .background(Color.appSurface)
                                .clipShape(RoundedRectangle(cornerRadius: 4, style: .continuous))
                            }
                            if activities.count > 3 {
                                Text("+\(activities.count - 3)")
                                    .font(AppTokens.Font.caption2())
                                    .foregroundColor(Color.appTextTertiary)
                            }
                        }
                    }

                    Spacer()

                    // Time
                    Text(Self.timeFormatter.string(from: entry.createdAt))
                        .font(AppTokens.Font.caption(.medium))
                        .foregroundColor(Color.appTextTertiary)
                }
                .padding(.leading, AppTokens.Spacing.sm)
            }
            .padding(.vertical, AppTokens.Spacing.sm)
            .background(Color.appSurfaceElevated)
            .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.md, style: .continuous))
            .shadow(color: Color.black.opacity(0.04), radius: 8, x: 0, y: 2)
        }
        .buttonStyle(.plain)
        .swipeActions(edge: .trailing) {
            Button("Xóa", role: .destructive) {
                showDeleteConfirm = true
            }
        }
        .confirmationDialog("Xóa entry này?", isPresented: $showDeleteConfirm, titleVisibility: .visible) {
            Button("Xóa", role: .destructive) { onDelete(entry) }
            Button("Hủy", role: .cancel) {}
        }
    }
}

#Preview {
    let context = CoreDataStack.preview.container.viewContext
    let entry = MoodEntry(context: context)
    entry.id = UUID()
    entry.moodLevel = 4
    entry.note = "Hôm nay vui!"
    entry.createdAt = Date()
    return FeedRow(entry: entry, onDelete: { _ in }, onTap: { _ in })
        .padding()
}
