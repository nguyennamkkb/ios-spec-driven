import SwiftUI
import StoreKit

struct IAPShopView: View {
    @StateObject private var premiumManager = PremiumManager.shared
    @State private var product: Product? = nil
    @State private var isPurchasing: Bool = false
    @State private var isRestoring: Bool = false
    @State private var alertMessage: String? = nil
    @State private var showAlert: Bool = false

    private let storeKitService = StoreKitService()

    var body: some View {
        ScrollView {
            VStack(spacing: AppTokens.Spacing.lg) {
                // Header
                VStack(spacing: AppTokens.Spacing.sm) {
                    Text("MoodTracker Pro")
                        .font(AppTokens.Font.title1(.bold))
                        .foregroundColor(.white)

                    Text("Mở khóa toàn bộ tính năng phân tích")
                        .font(AppTokens.Font.subhead())
                        .foregroundColor(.white.opacity(0.8))
                }
                .padding(AppTokens.Spacing.xl)
                .frame(maxWidth: .infinity)
                .background(
                    LinearGradient(
                        gradient: Gradient(colors: [Color.appAccent, Color.appAccent.opacity(0.8)]),
                        startPoint: .topLeading,
                        endPoint: .bottomTrailing
                    )
                )
                .clipShape(RoundedRectangle(cornerRadius: AppTokens.Radius.xl, style: .continuous))
                .shadow(color: Color.appAccent.opacity(0.3), radius: 12, x: 0, y: 4)

                // Features
                VStack(alignment: .leading, spacing: AppTokens.Spacing.md) {
                    ForEach(PremiumFeature.allCases) { feature in
                        HStack(spacing: AppTokens.Spacing.md) {
                            Image(systemName: "checkmark.circle.fill")
                                .foregroundColor(Color.appAccent)
                            VStack(alignment: .leading, spacing: 2) {
                                Text(feature.rawValue)
                                    .font(AppTokens.Font.subhead(.semibold))
                                    .foregroundColor(Color.appTextPrimary)
                                Text(feature.description)
                                    .font(AppTokens.Font.caption())
                                    .foregroundColor(Color.appTextSecondary)
                            }
                        }
                    }
                }
                .skeuCard()

                if premiumManager.isPremium {
                    HStack(spacing: AppTokens.Spacing.sm) {
                        Image(systemName: "checkmark.circle.fill")
                            .foregroundColor(Color.appSuccess)
                        Text("Đã mua Premium")
                            .font(AppTokens.Font.headline())
                            .foregroundColor(Color.appSuccess)
                    }
                } else {
                    VStack(spacing: AppTokens.Spacing.sm) {
                        SkeuButton(
                            "Mua một lần — \(product?.displayPrice ?? "4.99$")",
                            style: .primary,
                            isEnabled: product != nil,
                            isLoading: isPurchasing,
                            action: purchase
                        )

                        Button(action: restore) {
                            if isRestoring {
                                ProgressView()
                            } else {
                                Text("Khôi phục mua hàng")
                                    .font(AppTokens.Font.caption())
                                    .foregroundColor(Color.appTextSecondary)
                            }
                        }
                    }
                }
            }
            .padding()
        }
        .background(Color.appBackground)
        .navigationTitle("Nâng cấp Premium")
        .task { product = await storeKitService.fetchProducts() }
        .alert("Thông báo", isPresented: $showAlert) {
            Button("OK") { showAlert = false }
        } message: {
            Text(alertMessage ?? "")
        }
    }

    private func purchase() {
        Task {
            guard let product = product else { return }
            isPurchasing = true
            let result = await storeKitService.purchase(product)
            switch result {
            case .success: alertMessage = "Chúc mừng! Bạn đã mở khóa Premium."
            case .cancelled: break
            case .pending: alertMessage = "Giao dịch đang chờ xử lý."
            case .failed(let msg): alertMessage = msg
            }
            isPurchasing = false
            if case .cancelled = result {} else { showAlert = true }
        }
    }

    private func restore() {
        Task {
            isRestoring = true
            let restored = await storeKitService.restore()
            isRestoring = false
            alertMessage = restored
                ? "Đã khôi phục! Chào mừng bạn trở lại Premium."
                : "Không tìm thấy giao dịch mua trước đó."
            showAlert = true
        }
    }
}

#Preview {
    NavigationStack { IAPShopView() }
}
