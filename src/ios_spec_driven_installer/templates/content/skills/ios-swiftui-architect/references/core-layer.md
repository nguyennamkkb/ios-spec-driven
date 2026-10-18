# Core: DI, Navigation, Networking, Errors

## 1. App entry + DI container

```swift
// App/MyApp.swift
import SwiftUI

@main
struct MyApp: App {
    @State private var container = AppContainer.live()

    var body: some Scene {
        WindowGroup {
            RootView()
                .environment(container)
                .environment(container.router)
                .environment(container.session)
        }
    }
}
```

```swift
// App/AppContainer.swift
import Observation

@MainActor
@Observable
final class AppContainer {
    let router = AppRouter()
    let session: SessionStore

    @ObservationIgnored let api: APIClient
    @ObservationIgnored let productService: ProductServiceProtocol
    @ObservationIgnored let authService: AuthServiceProtocol

    init(api: APIClient,
         productService: ProductServiceProtocol,
         authService: AuthServiceProtocol) {
        self.api = api
        self.productService = productService
        self.authService = authService
        self.session = SessionStore(auth: authService)
    }

    static func live() -> AppContainer {
        let api = APIClient(baseURL: AppConfig.baseURL)
        return AppContainer(api: api,
                            productService: ProductService(api: api),
                            authService: AuthService(api: api, keychain: KeychainStore()))
    }

    static func preview() -> AppContainer {
        AppContainer(api: APIClient(baseURL: URL(string: "https://example.com")!),
                     productService: MockProductService(),
                     authService: MockAuthService())
    }

    // MARK: Factories
    func makeProductListViewModel() -> ProductListViewModel { .init(service: productService) }
    func makeProductDetailViewModel(id: Product.ID) -> ProductDetailViewModel {
        .init(id: id, service: productService)
    }
}
```

Why manual DI: no library, compile-time safe, and one file shows the whole dependency graph. (If analytics is enabled, add `let analytics: AnalyticsTracking` here — see `analytics-firebase.md`.)

## 2. Navigation: NavigationStack + route enum

```swift
// App/AppRouter.swift
import SwiftUI

enum AppRoute: Hashable {
    case productDetail(Product.ID)
    case settings
}

enum AppSheet: Identifiable {
    case login, filter
    var id: Self { self }
}

@MainActor
@Observable
final class AppRouter {
    var path = NavigationPath()
    var sheet: AppSheet?

    func push(_ route: AppRoute) { path.append(route) }
    func pop() { if !path.isEmpty { path.removeLast() } }
    func popToRoot() { path = NavigationPath() }
    func present(_ sheet: AppSheet) { self.sheet = sheet }
}
```

```swift
// App/RootView.swift
struct RootView: View {
    @Environment(AppContainer.self) private var container
    @Environment(AppRouter.self) private var router

    var body: some View {
        @Bindable var router = router
        NavigationStack(path: $router.path) {
            ProductListView(viewModel: container.makeProductListViewModel())
                .navigationDestination(for: AppRoute.self) { route in
                    destination(for: route)
                }
        }
        .sheet(item: $router.sheet) { sheet in
            switch sheet {
            case .login: LoginView(viewModel: .init(auth: container.authService))
            case .filter: FilterView()
            }
        }
    }

    @ViewBuilder
    private func destination(for route: AppRoute) -> some View {
        switch route {
        case .productDetail(let id): ProductDetailView(viewModel: container.makeProductDetailViewModel(id: id))
        case .settings: SettingsView()
        }
    }
}
```

With a TabView: give each tab its own `AppRouter` (or `[Tab: NavigationPath]`) so stacks stay independent. Deep links: parse the URL → `[AppRoute]` → assign to `path`.

## 3. Networking

```swift
// Core/Networking/Endpoint.swift
import Foundation

enum HTTPMethod: String { case get = "GET", post = "POST", put = "PUT", patch = "PATCH", delete = "DELETE" }

struct Endpoint: Sendable {
    var path: String
    var method: HTTPMethod = .get
    var query: [URLQueryItem] = []
    var body: (any Encodable & Sendable)?
    var headers: [String: String] = [:]
}
```

```swift
// Core/Networking/APIError.swift
import Foundation

enum APIError: LocalizedError, Equatable {
    case invalidURL
    case noConnection
    case unauthorized
    case server(status: Int, message: String?)
    case decoding
    case unknown

    var errorDescription: String? {
        switch self {
        case .invalidURL: String(localized: "Invalid URL.")
        case .noConnection: String(localized: "No internet connection.")
        case .unauthorized: String(localized: "Your session has expired.")
        case .server(_, let msg): msg ?? String(localized: "The server is having trouble.")
        case .decoding: String(localized: "Received invalid data.")
        case .unknown: String(localized: "Something went wrong.")
        }
    }
}

extension Error {
    /// User-facing message.
    var userMessage: String {
        if let api = self as? APIError { return api.errorDescription ?? "" }
        if (self as NSError).code == NSURLErrorNotConnectedToInternet { return APIError.noConnection.errorDescription! }
        return APIError.unknown.errorDescription!
    }
}
```

```swift
// Core/Networking/APIClient.swift
import Foundation

final class APIClient: Sendable {
    private let baseURL: URL
    private let session: URLSession
    private let tokenProvider: (@Sendable () async -> String?)?

    private let decoder: JSONDecoder = {
        let d = JSONDecoder()
        d.keyDecodingStrategy = .convertFromSnakeCase
        d.dateDecodingStrategy = .iso8601
        return d
    }()
    private let encoder: JSONEncoder = {
        let e = JSONEncoder()
        e.keyEncodingStrategy = .convertToSnakeCase
        e.dateEncodingStrategy = .iso8601
        return e
    }()

    init(baseURL: URL, session: URLSession = .shared,
         tokenProvider: (@Sendable () async -> String?)? = nil) {
        self.baseURL = baseURL
        self.session = session
        self.tokenProvider = tokenProvider
    }

    func send<T: Decodable>(_ endpoint: Endpoint, as type: T.Type = T.self) async throws -> T {
        let data = try await raw(endpoint)
        do { return try decoder.decode(T.self, from: data) }
        catch { AppLogger.network.error("Decode \(T.self) failed: \(error)"); throw APIError.decoding }
    }

    func send(_ endpoint: Endpoint) async throws { _ = try await raw(endpoint) }

    private func raw(_ endpoint: Endpoint) async throws -> Data {
        var components = URLComponents(url: baseURL.appending(path: endpoint.path), resolvingAgainstBaseURL: false)
        if !endpoint.query.isEmpty { components?.queryItems = endpoint.query }
        guard let url = components?.url else { throw APIError.invalidURL }

        var request = URLRequest(url: url)
        request.httpMethod = endpoint.method.rawValue
        request.setValue("application/json", forHTTPHeaderField: "Content-Type")
        endpoint.headers.forEach { request.setValue($1, forHTTPHeaderField: $0) }
        if let token = await tokenProvider?() {
            request.setValue("Bearer \(token)", forHTTPHeaderField: "Authorization")
        }
        if let body = endpoint.body { request.httpBody = try encoder.encode(body) }

        let (data, response) = try await session.data(for: request)
        guard let http = response as? HTTPURLResponse else { throw APIError.unknown }
        switch http.statusCode {
        case 200..<300: return data
        case 401: throw APIError.unauthorized
        default: throw APIError.server(status: http.statusCode, message: String(data: data, encoding: .utf8))
        }
    }
}
```

## 4. Service = protocol + live + mock

```swift
// Core/Services/ProductService.swift
protocol ProductServiceProtocol: Sendable {
    func fetchProducts() async throws -> [Product]
    func fetchProduct(id: Product.ID) async throws -> Product
}

struct ProductService: ProductServiceProtocol {
    let api: APIClient
    func fetchProducts() async throws -> [Product] { try await api.send(Endpoint(path: "products")) }
    func fetchProduct(id: Product.ID) async throws -> Product { try await api.send(Endpoint(path: "products/\(id)")) }
}

struct MockProductService: ProductServiceProtocol {
    var products: [Product] = Product.samples
    var error: Error?
    func fetchProducts() async throws -> [Product] {
        if let error { throw error }
        try? await Task.sleep(for: .milliseconds(300))
        return products
    }
    func fetchProduct(id: Product.ID) async throws -> Product {
        guard let p = products.first(where: { $0.id == id }) else { throw APIError.server(status: 404, message: nil) }
        return p
    }
}
```

Keep the mock next to the live implementation (same file, or under `#if DEBUG`) → previews and tests share it.

## 5. Environment configuration

```swift
// App/AppConfig.swift
enum AppConfig {
    static let baseURL: URL = {
        let raw = Bundle.main.object(forInfoDictionaryKey: "API_BASE_URL") as? String ?? ""
        return URL(string: raw) ?? URL(string: "https://api.example.com")!
    }()

    /// Set APP_ENV = prod / staging / dev in each .xcconfig.
    static let environment = Bundle.main.object(forInfoDictionaryKey: "APP_ENV") as? String ?? "dev"
    static var isProduction: Bool { environment == "prod" }
}
```

Put values in per-scheme `.xcconfig` files (Debug/Staging/Release) → Info.plist `API_BASE_URL = $(API_BASE_URL)`. Never hard-code secrets in code.

## 6. Local storage

- Lightweight settings → `@AppStorage` with keys collected in `enum StorageKey`.
- Tokens/passwords → Keychain (`helpers.md`).
- Structured/offline data → SwiftData (`@Model`), accessed through a `Repository` so ViewModels don't depend directly on `ModelContext` when they need testing.
