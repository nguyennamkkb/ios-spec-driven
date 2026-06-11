import SwiftUI

struct BentoShowcase: View {
    @State private var searchText = ""
    @State private var showToast = false

    var body: some View {
        ScrollView {
            VStack(spacing: BentoTheme.Spacing.lg) {
                headerSection
                statsGrid
                chartsAndActivityGrid
                bottomGrid
            }
            .padding(BentoTheme.Spacing.lg)
        }
        .background(BentoTheme.Colors.background)
        .bentoToast(isPresented: $showToast, message: "Dashboard loaded!", type: BentoToastType.success)
    }

    private var headerSection: some View {
        VStack(alignment: .leading, spacing: 4) {
            Text("Bento Dashboard")
                .font(BentoTheme.Typography.title)
                .foregroundColor(BentoTheme.Colors.textPrimary)

            Text("Modern Minimalist Bento Grid UI")
                .font(BentoTheme.Typography.caption)
                .foregroundColor(BentoTheme.Colors.textTertiary)
        }
        .frame(maxWidth: .infinity, alignment: .leading)
    }

    private var statsGrid: some View {
        BentoGridLayout {
            BentoStatCard(data: BentoStatData(
                icon: "dollarsign.circle.fill", label: "Revenue", value: "$12,450",
                trend: "8.2% vs last week", isUp: true, color: BentoTheme.Colors.accent
            ))
            .gridCellColumns(2)

            BentoStatCard(data: BentoStatData(
                icon: "person.2.fill", label: "Active Users", value: "2,847",
                trend: "12.5% vs last week", isUp: true, color: BentoTheme.Colors.colorSuccess
            ))

            BentoStatCard(data: BentoStatData(
                icon: "cart.fill", label: "Orders", value: "438",
                trend: "3.1% vs last week", isUp: false, color: BentoTheme.Colors.colorInfo
            ))
        }
    }

    private var chartsAndActivityGrid: some View {
        BentoGridLayout {
            BentoMiniChartCard(
                title: "Sales This Week",
                value: "$8,430",
                points: salesPoints,
                color: BentoTheme.Colors.accent
            )
            .gridCellColumns(2)

            BentoProgressCard(
                title: "Monthly Goal",
                progress: 0.72,
                value: "$7,200 of $10,000",
                color: BentoTheme.Colors.accent
            )

            BentoActivityCard(
                title: "Recent Activity",
                items: activityItems
            )
        }
    }

    private var bottomGrid: some View {
        BentoGridLayout {
            BentoSummaryCard(
                title: "Overview",
                items: [
                    BentoSummaryItem(label: "Total Users", value: "2,847", color: BentoTheme.Colors.accent),
                    BentoSummaryItem(label: "Active Now", value: "142", color: BentoTheme.Colors.colorSuccess),
                    BentoSummaryItem(label: "New Today", value: "48", color: BentoTheme.Colors.colorInfo),
                    BentoSummaryItem(label: "Conversion", value: "3.2%", color: BentoTheme.Colors.colorWarning),
                ]
            )
            .gridCellColumns(2)

            BentoStatCard(data: BentoStatData(
                icon: "arrow.up.right.square.fill", label: "Page Views", value: "45.2K",
                trend: "5.7% vs last week", isUp: true, color: BentoTheme.Colors.colorWarning
            ))

            BentoStatCard(data: BentoStatData(
                icon: "clock.fill", label: "Avg Session", value: "4m 32s",
                trend: "1.2% vs last week", isUp: true, color: BentoTheme.Colors.colorSuccess
            ))

            Button(action: { showToast = true }) {
                Text("Refresh Dashboard")
                    .font(BentoTheme.Typography.button)
                    .foregroundColor(BentoTheme.Colors.surface)
                    .frame(maxWidth: .infinity)
                    .frame(height: 52)
                    .background(BentoTheme.Colors.accent)
                    .clipShape(RoundedRectangle(cornerRadius: BentoTheme.Border.radius))
            }
            .gridCellColumns(2)
        }
    }

    private var salesPoints: [BentoMiniChartPoint] {
        [
            BentoMiniChartPoint(label: "Mon", value: 3),
            BentoMiniChartPoint(label: "Tue", value: 7),
            BentoMiniChartPoint(label: "Wed", value: 5),
            BentoMiniChartPoint(label: "Thu", value: 9),
            BentoMiniChartPoint(label: "Fri", value: 6),
            BentoMiniChartPoint(label: "Sat", value: 4),
            BentoMiniChartPoint(label: "Sun", value: 2),
        ]
    }

    private var activityItems: [BentoActivityItem] {
        [
            BentoActivityItem(icon: "person.fill", title: "New user signed up", subtitle: "Sarah Chen created an account", time: "2m ago", color: BentoTheme.Colors.colorSuccess),
            BentoActivityItem(icon: "creditcard.fill", title: "Payment received", subtitle: "$249.00 from Acme Corp", time: "15m ago", color: BentoTheme.Colors.accent),
            BentoActivityItem(icon: "box.fill", title: "Order shipped", subtitle: "Order #2048 → John Doe", time: "1h ago", color: BentoTheme.Colors.colorInfo),
            BentoActivityItem(icon: "exclamationmark.circle", title: "Low stock alert", subtitle: "Widget Pro only 3 left", time: "2h ago", color: BentoTheme.Colors.colorWarning),
        ]
    }
}

#Preview {
    BentoShowcase()
}
