import SwiftUI

struct CorrelationBarChart: View {
    let data: [ActivityCorrelation]

    @State private var animateBars: Bool = false

    var body: some View {
        VStack(alignment: .leading, spacing: AppTokens.Spacing.sm) {
            ForEach(Array(data.enumerated()), id: \.element.id) { index, item in
                HStack(spacing: AppTokens.Spacing.sm) {
                    Text(item.emoji)
                        .font(.system(size: 16))
                        .frame(width: 28)

                    Text(item.activityName)
                        .font(AppTokens.Font.caption(.medium))
                        .foregroundColor(Color.appTextPrimary)
                        .lineLimit(1)
                        .frame(width: 72, alignment: .leading)

                    GeometryReader { geo in
                        ZStack(alignment: .leading) {
                            RoundedRectangle(cornerRadius: 4, style: .continuous)
                                .fill(Color.appSurface)
                                .frame(height: 20)

                            RoundedRectangle(cornerRadius: 4, style: .continuous)
                                .fill(item.color.opacity(0.7))
                                .frame(
                                    width: animateBars ? geo.size.width * CGFloat(item.averageMood / 5.0) : 0,
                                    height: 20
                                )
                                .animation(
                                    AppTokens.Animation.spring.delay(Double(index) * 0.06),
                                    value: animateBars
                                )
                        }
                    }
                    .frame(height: 20)

                    Text(String(format: "%.1f", item.averageMood))
                        .font(AppTokens.Font.caption2(.medium))
                        .foregroundColor(item.color)
                        .frame(width: 28)
                }
            }
        }
        .padding(.vertical, AppTokens.Spacing.sm)
        .onAppear { animateBars = true }
    }
}
