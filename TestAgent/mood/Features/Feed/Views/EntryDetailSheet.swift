import SwiftUI
import CoreData

struct EntryDetailSheet: View {
    let entry: MoodEntry
    let onEdit: (UUID) -> Void
    let onDelete: (MoodEntry) -> Void

    @Environment(\.dismiss) private var dismiss
    @State private var showDeleteConfirm: Bool = false

    private static let dateFormatter: DateFormatter = {
        let f = DateFormatter()
        f.locale = Locale(identifier: "vi_VN")
        f.dateFormat = "EEEE, dd/MM/yyyy · HH:mm"
        return f
    }()

    var body: some View {
        VStack(spacing: AppTokens.Spacing.lg) {
            Capsule()
                .fill(Color.appTextTertiary)
                .frame(width: 36, height: 4)
                .padding(.top, AppTokens.Spacing.sm)

            Text(entry.moodEmoji)
                .font(.system(size: 56))

            VStack(spacing: AppTokens.Spacing.xs) {
                Text(moodLabel(for: entry.moodLevel))
                    .font(AppTokens.Font.title3())
                    .foregroundColor(Color.appTextPrimary)

                Text(Self.dateFormatter.string(from: entry.createdAt))
                    .font(AppTokens.Font.subhead())
                    .foregroundColor(Color.appTextSecondary)
            }

            if !entry.sortedActivities.isEmpty {
                ScrollView(.horizontal, showsIndicators: false) {
                    HStack(spacing: AppTokens.Spacing.sm) {
                        ForEach(entry.sortedActivities, id: \.id) { activity in
                            HStack(spacing: 4) {
                                Text(activity.emoji)
                                    .font(.system(size: 14))
                                Text(activity.name)
                                    .font(AppTokens.Font.caption(.medium))
                            }
                            .padding(.horizontal, AppTokens.Spacing.sm)
                            .padding(.vertical, 6)
                            .background(Color.appSurface)
                            .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.sm, style: .continuous))
                        }
                    }
                    .padding(.horizontal, AppTokens.Spacing.md)
                }
            }

            if let note = entry.note, !note.isEmpty {
                Text(note)
                    .font(AppTokens.Font.body())
                    .foregroundColor(Color.appTextPrimary)
                    .frame(maxWidth: .infinity, alignment: .leading)
                    .padding(.horizontal, AppTokens.Spacing.md)
            }

            Spacer()

            HStack(spacing: AppTokens.Spacing.md) {
                SkeuButton("Sửa", style: .secondary, icon: "pencil") {
                    onEdit(entry.id)
                    dismiss()
                }

                SkeuButton("Xóa", style: .destructive, icon: "trash") {
                    showDeleteConfirm = true
                }
            }
            .padding(.horizontal, AppTokens.Spacing.md)
            .padding(.bottom, AppTokens.Spacing.md)
        }
        .background(Color.appSurfaceElevated)
        .presentationDragIndicator(.visible)
        .confirmationDialog("Xóa entry này?", isPresented: $showDeleteConfirm, titleVisibility: .visible) {
            Button("Xóa", role: .destructive) {
                onDelete(entry)
                dismiss()
            }
            Button("Hủy", role: .cancel) {}
        }
    }

    private func moodLabel(for level: Int16) -> String {
        switch level {
        case 1: return "Rất buồn"
        case 2: return "Buồn"
        case 3: return "Bình thường"
        case 4: return "Vui"
        case 5: return "Rất vui"
        default: return ""
        }
    }
}

#Preview {
    let context = CoreDataStack.preview.container.viewContext
    let entry = MoodEntry(context: context)
    entry.id = UUID()
    entry.moodLevel = 4
    entry.note = "Hôm nay khá ổn!"
    entry.createdAt = Date()
    return EntryDetailSheet(entry: entry, onEdit: { _ in }, onDelete: { _ in })
}
