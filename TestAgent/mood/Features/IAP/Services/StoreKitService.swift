import StoreKit

final class StoreKitService {
    static let premiumProductID = "com.moodtracker.premium.lifetime"

    func fetchProducts() async -> Product? {
        do {
            let products = try await Product.products(for: [Self.premiumProductID])
            return products.first
        } catch {
            return nil
        }
    }

    func purchase(_ product: Product) async -> PurchaseResult {
        do {
            let result = try await product.purchase()
            switch result {
            case .success(let verification):
                switch verification {
                case .verified(let transaction):
                    await transaction.finish()
                    PremiumManager.shared.unlockPremium()
                    return .success
                case .unverified(_, let error):
                    return .failed(error.localizedDescription)
                }
            case .userCancelled:
                return .cancelled
            case .pending:
                return .pending
            @unknown default:
                return .failed("Unknown result")
            }
        } catch {
            return .failed(error.localizedDescription)
        }
    }

    func restore() async -> Bool {
        do {
            try await AppStore.sync()
            for await result in Transaction.currentEntitlements {
                if case .verified(let transaction) = result,
                   transaction.productID == Self.premiumProductID {
                    PremiumManager.shared.unlockPremium()
                    return true
                }
            }
            return false
        } catch {
            return false
        }
    }

    enum PurchaseResult {
        case success
        case cancelled
        case pending
        case failed(String)
    }
}