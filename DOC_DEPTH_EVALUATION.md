# 🎯 Đánh giá: Tài liệu PRD→Roadmap có đủ chi tiết cho dự án iOS hoàn chỉnh?

> Đánh giá dựa trên việc đọc chi tiết 31 file (skills + templates + catalogs) trong pipeline `project-docs-prd → project-docs-overview → project-docs-uc → project-docs-fr → project-docs-wireframes → project-docs-flows → project-docs-roadmap`.
>
> **Phạm vi**: iOS thuần (Swift, SwiftUI, SwiftData, UIKit, StoreKit, MapKit, v.v.) — **KHÔNG bao gồm backend**.
>
> **Phương pháp**: **Đào sâu, không lan rộng** — mở rộng chiều sâu của 7 doc hiện có thay vì tạo file mới.

---

## TL;DR

**Chưa đủ**. Pipeline hiện tại tạo ra **planning docs xuất sắc** (WHAT + WHY + WHEN), nhưng thiếu lớp **implementation specs iOS-cụ thể** (HOW exactly với SwiftUI/SwiftData/Xcode).

Để "làm được dự án iOS hoàn chỉnh", chỉ cần **mở rộng schema** của các field/section đã có trong 7 file hiện tại — không tạo file mới.

---

## 1. Pipeline hiện tại rất chi tiết ở đâu?

### 1.1 PRD chi tiết về Product & Strategy
- 14 sections đầy đủ (Executive Summary → Appendix)
- Evidence Table ≥28 sources với 6 cột
- Competitor Matrix 5 đối thủ với App Store links
- Feature Priority P0/P1/P2 với User Story + AC
- Timeline Mermaid gantt

→ **Đủ để PM/Investor hiểu sản phẩm**

### 1.2 UC chi tiết về User Behavior
- Main Flow table 7 cột (User Action / System Response / Component / Haptic §3 / Visual §4 / Sound / Recovery §5)
- EARS-format ACs (WHEN/IF/THEN/WHERE)
- State Variations (First Visit / Returning / Power User / Offline / Error)
- 4 Action Layers + 4 Content Zones per screen
- Task Flow + Sub-Flow + Scenarios

→ **Đủ để Designer/UX hiểu flow**

### 1.3 FR chi tiết về System Behavior
- FR field-by-field (Description, Input, Processing, Output, BR, VR, ERR, AC verbatim, NFR cite, Screens)
- Component Behavior Matrix (B bis) cho multi-screen
- Context-Dependent Behaviors (B ter)
- NFR mapping với measurable targets (p95 ≤ 200ms)
- 5 NFR categories × multiple sub-items

→ **Đủ để iOS Engineer hiểu rules**

### 1.4 Wireframes chi tiết về UI Structure
- Per-screen: Archetype + Density + 4 Content Zones + ASCII layout + 7 States + Components
- Token-based components (`${component.navBar.height}`)
- 15 component categories trong `_common-components.md`
- Cross-Screen Consistency Audit
- Layout Variants cho Medium/Dense

→ **Đủ để Designer hiểu layout**

### 1.5 UX Flows chi tiết về Navigation
- Per-screen Mermaid với 6 màu chuẩn
- Cross-cutting journeys (8 mẫu)
- Error/Recovery paths per screen
- App-wide patterns (15 patterns)

→ **Đủ để iOS Engineer hiểu navigation**

### 1.6 Roadmap chi tiết về Phase + Spec
- Spec-XXX với file breakdown (Models/Services/ViewModels/Views)
- Phase structure với entry/exit criteria
- Dependency graph (ASCII)
- Cumulative coverage tracker

→ **Đủ để Tech Lead lên kế hoạch**

---

## 2. Pipeline hiện tại THIẾU gì cho iOS? (10 khoảng trống iOS-cụ thể)

### 🔴 THIẾU NẶNG — Chắc chắn cần bổ sung

#### 2.1 SwiftData / Core Data Schema

Roadmap chỉ nói:

```
Spec-XXX/Models/User.swift
  Classes/structs: User
  Functions: init, computed props
  Covers: FR-007
```

**Không có**:

- ❌ SwiftData `@Model` macro usage với fields cụ thể
- ❌ `@Relationship` (deleteRule, inverse) cho quan hệ 1-N, N-M
- ❌ `@Query` filter/sort specs cho mỗi màn hình
- ❌ `@Attribute(.unique)` constraints (email unique, username unique)
- ❌ `@Transient` properties (computed, không persist)
- ❌ Migration plan (SchemaV1 → SchemaV2 với `VersionedSchema`)
- ❌ Sample data fixtures (`@MainActor func seedSampleData()`)
- ❌ iCloud sync enable (CloudKit container)

**Ví dụ thực tế**: Dev đọc "Models/User.swift" phải tự đoán User có bao nhiêu field, validation rule gì, unique constraint nào.

#### 2.2 SwiftUI Component Code Skeleton

Wireframes có `${component.navBar.height}` (token path), `_common-components.md` định nghĩa semantic. Nhưng:

- ❌ **SwiftUI struct thực tế** (không chỉ ASCII layout)
- ❌ **State management** rõ ràng (`@State`, `@Binding`, `@Bindable`, `@Observable`, `@Environment`)
- ❌ **State machine** (default / loading / loaded / error / empty / disabled)
- ❌ **Animation API chính xác** (`withAnimation(.spring(.smooth))`, `.transition(.opacity)`)
- ❌ **View modifiers chain** (`.padding`, `.background`, `.clipShape`, `.shadow`)
- ❌ **Props/Inputs contract** (input types, default values, validation)
- ❌ **Preview specs** (SwiftUI `#Preview` với mock data)
- ❌ **Reuse vs variant** logic

**Ví dụ thực tế**: Primary Button có 2 dev implement khác nhau — 1 dùng 48pt height, 1 dùng 44pt → cross-screen inconsistency.

#### 2.3 ViewModel / State Specs

Roadmap có `ViewModels/`, nhưng không có spec cho:

- ❌ **`@Observable` class** với properties (state variables)
- ❌ **`@MainActor` annotation**
- ❌ **Intent methods** (`func submit()`, `func loadData()`, `func handleTap()`)
- ❌ **Dependencies injection** (qua `init` hoặc `@Environment`)
- ❌ **Async methods** (`func loadData() async`, `func submit() async throws`)
- ❌ **Combine/AsyncSequence subscriptions** (cancellables, Task management)
- ❌ **Error handling pattern** (typed errors `enum ViewError`, user-facing mapping)
- ❌ **Lifecycle methods** (`onAppear`, `onDisappear`, `task`)

#### 2.4 Navigation Specs (SwiftUI Navigation)

UC có screen-level navigation, nhưng thiếu:

- ❌ **`NavigationStack` path** definitions (typed routes `enum AppRoute: Hashable`)
- ❌ **`NavigationDestination(for:)` registration**
- ❌ **`TabView` selection state** binding
- ❌ **Coordinator pattern** (nếu dùng) — root coordinator, child coordinators
- ❌ **Deep link handling** (`onOpenURL`, Universal Links, custom URL schemes)
- ❌ **Modal presentation** (`.sheet(item:)`, `.fullScreenCover(item:)`, `.alert(_:isPresented:)`)
- ❌ **State restoration** (NavigationPath persistence qua SceneStorage)

#### 2.5 Xcode Project Structure

Roadmap chỉ nói file breakdown Swift, nhưng:

- ❌ **Xcode project file** (.xcodeproj hoặc .xcworkspace)
- ❌ **Targets** (app, unit test, UI test, widget, intents, extensions)
- ❌ **Schemes** (Debug, Release, Staging)
- ❌ **Build configurations** (Debug, Release, Staging với custom flags)
- ❌ **SPM dependencies** (Package.swift hoặc Xcode SPM UI)
- ❌ **Build settings** (SWIFT_VERSION, IPHONEOS_DEPLOYMENT_TARGET, ENABLE_USER_SCRIPT_SANDBOXING)
- ❌ **Capabilities** (Push Notifications, Sign in with Apple, In-App Purchase, Keychain Sharing, App Groups)
- ❌ **Bundle identifier, version (CFBundleShortVersionString), build (CFBundleVersion)**
- ❌ **Info.plist entries** (NSCameraUsageDescription, NSLocationWhenInUseUsageDescription, v.v.)

#### 2.6 XCTest / XCUITest Specs

ACs có EARS (WHEN/IF/THEN) là tốt, nhưng:

- ❌ **XCTest unit test cases** per FR (Given/When/Then)
- ❌ **XCUITest UI flows** (recording hoặc script)
- ❌ **ViewInspector specs** cho SwiftUI views (assertion về hierarchy, state)
- ❌ **Snapshot tests** (swift-snapshot-testing library)
- ❌ **Coverage targets** (unit ≥80%, UI flows cho happy paths)
- ❌ **Mock data builders** (`MockUser.make()`, `MockOrder.makePending()`)
- ❌ **Test plans** (scheme-specific: SmokeTest, FullTest, UITest)
- ❌ **Edge case enumeration** (offline + concurrent edit + 401 mid-flow + race condition)

---

### 🟡 THIẾU TRUNG BÌNH — Nên bổ sung

#### 2.7 Assets.xcassets Specs

`_app-wide-patterns.md §4` đề cập icons/illustrations/photography, nhưng thiếu:

- ❌ **AppIcon.appiconset** (1024×1024 marketing + sized variants cho App Store)
- ❌ **AccentColor.colorset** (light/dark variants)
- ❌ **Color sets** cho design tokens (primary.500, neutral.900, v.v.)
- ❌ **Image sets** (1x/2x/3x hoặc universal PDF vector)
- ❌ **Symbol sets** (SF Symbols nếu dùng)
- ❌ **Data assets** (JSON config, plist, certificates)
- ❌ **Folder structure trong Assets.xcassets**

#### 2.8 Info.plist Permissions

iOS yêu cầu khai báo usage description cho mỗi permission. Thiếu:

- ❌ **Camera**: `NSCameraUsageDescription`
- ❌ **Photo Library**: `NSPhotoLibraryUsageDescription`
- ❌ **Location**: `NSLocationWhenInUseUsageDescription`, `NSLocationAlwaysAndWhenInUseUsageDescription`
- ❌ **Microphone**: `NSMicrophoneUsageDescription`
- ❌ **Contacts**: `NSContactsUsageDescription`
- ❌ **Health**: `NSHealthShareUsageDescription`, `NSHealthUpdateUsageDescription`
- ❌ **Motion**: `NSMotionUsageDescription`
- ❌ **Tracking**: `NSUserTrackingUsageDescription`
- ❌ **FaceID**: `NSFaceIDUsageDescription`

**Ví dụ thực tế**: App launch bị crash silent vì thiếu usage description → user thấy permission alert crash ngay.

#### 2.9 Privacy Manifest (PrivacyInfo.xcprivacy)

**Bắt buộc từ 1/5/2024** cho App Store. Thiếu:

- ❌ **Required Reason API declarations**:
  - `NSPrivacyAccessedAPICategoryFileTimestamp` (reason)
  - `NSPrivacyAccessedAPICategorySystemBootTime` (reason)
  - `NSPrivacyAccessedAPICategoryUserDefaults` (reason)
  - `NSPrivacyAccessedAPICategoryDiskSpace` (reason)
  - ... và 7 loại khác
- ❌ **Tracking domains** (nếu có)
- ❌ **Collected data types** (App Store Connect sẽ check consistency)
- ❌ **Privacy nutrition labels** (App Privacy section)

#### 2.10 StoreKit 2 / In-App Purchase

iOS app có IAP cần spec rõ:

- ❌ **Product IDs** (com.app.subscription.monthly, v.v.)
- ❌ **Product types** (consumable, non-consumable, auto-renewable subscription, non-renewing)
- ❌ **`Product.loadProducts()` strategy**
- ❌ **`Transaction.updates` observer** (background listener)
- ❌ **Purchase flow** (`product.purchase()`, verification)
- ❌ **Restore purchases** flow
- ❌ **Subscription management** (status check, expiration, grace period)
- ❌ **StoreKit Configuration file** (.storekit cho testing)

#### 2.11 SwiftUI Preview Specs

- ❌ **Mock data cho preview** (`MockUser.alice`, `MockOrder.pending`)
- ❌ **Preview device matrix** (iPhone 14, iPhone 14 Pro Max, iPhone SE)
- ❌ **Preview state variants** (loading state, error state, empty state)
- ❌ **Dark mode preview** toggle
- ❌ **Dynamic Type preview** variants

---

### 🟠 THIẾU NHẸ — Tùy dự án iOS cụ thể

#### 2.12 Sign in with Apple
- `ASAuthorizationAppleIDProvider` flow
- Keychain storage cho user identifier
- Existing account detection

#### 2.13 Push Notifications (APNs)
- Registration request (`UIApplication.shared.registerForRemoteNotifications()`)
- Device token handling
- Payload parsing (silent, alert, background)
- Notification categories + actions
- UNUserNotificationCenter delegate

#### 2.14 App Intents / Shortcuts
- `AppIntent` structs (`struct CreateOrderIntent: AppIntent`)
- `AppShortcutsProvider` cho Siri suggestions
- Intent parameters + result dialog
- Donate intents after user actions

#### 2.15 Live Activities / Dynamic Island
- `ActivityAttributes` definition
- `ActivityKit.Activity.request(attributes:contentState:)`
- Widget Live Activity extension
- Dynamic Island compact/expanded views

#### 2.16 WidgetKit
- Widget bundle
- TimelineProvider implementations
- Widget configuration (intent vs static)
- Deep linking từ widget vào app

#### 2.17 Background Modes
- `BGTaskScheduler` registration
- `BGAppRefreshTask`, `BGProcessingTask`
- Info.plist `UIBackgroundModes`

#### 2.18 App Tracking Transparency
- `ATTrackingManager.requestTrackingAuthorization()`
- Tracking authorization status handling
- IDFA usage disclosure

#### 2.19 SwiftLint / SwiftFormat Config
- `.swiftlint.yml` rules
- `.swiftformat` config
- CI integration

#### 2.20 Localization Files
- `.xcstrings` (iOS 15+ Strings Catalog)
- `.lproj` folders cho legacy localization
- Plurals rules (`LPL.strings`)
- RTL assets (`ar.lproj`, `he.lproj`)

---

## 3. So sánh mức độ chi tiết (iOS perspective)

| Document hiện có | Mức chi tiết | Đủ cho iOS dev code? |
|------------------|--------------|---------------------|
| PRD | ⭐⭐⭐⭐⭐ | PM/Strategy ✅ |
| Project_Overview | ⭐⭐⭐⭐ | Tech Lead ✅ |
| Use_Cases | ⭐⭐⭐⭐⭐ | Designer ✅, iOS Dev ⚠️ (thiếu SwiftUI) |
| Functional_Requirements | ⭐⭐⭐⭐ | Backend Eng ✅, iOS Dev ⚠️ |
| Wireframes | ⭐⭐⭐⭐ | Designer ✅, iOS Dev ⚠️ (thiếu Swift code) |
| UX_Flows | ⭐⭐⭐⭐ | iOS Dev ✅ (navigation) |
| Roadmap | ⭐⭐⭐ | Tech Lead ✅, iOS Dev ❌ (thiếu Xcode/SwiftData impl) |

**Verdict**: Docs hiện tại đủ **planning & design**. Để iOS dev code cần bổ sung **~10 loại implementation spec iOS-cụ thể**.

---

## 4. Checklist: Specs cần có cho dự án iOS hoàn chỉnh

```
PLANNING (đã có - PRD→Roadmap)
  ✅ PRD.md
  ✅ Project_Overview.md
  ✅ Use_Cases.md + per-domain
  ✅ Functional_Requirements.md + per-domain
  ✅ Wireframes.md + per-domain
  ✅ UX_Flows.md + per-domain
  ✅ Project_Implementation_Roadmap.md + per-domain

iOS IMPLEMENTATION (cần bổ sung - nhúng vào file hiện có)
  ☐ SwiftData/Core Data Schema          → FR §B + Roadmap §C
  ☐ SwiftUI Component Code Skeleton     → Wireframes §B per-screen
  ☐ ViewModel/State Specs               → Roadmap §C (ViewModels section)
  ☐ Navigation Specs (NavigationStack)  → UX_Flows §B + Roadmap §C
  ☐ Xcode Project Structure             → Roadmap §C + _phase-summary.md
  ☐ XCTest/XCUITest Specs               → FR §B (Test Scenarios)
  ☐ Assets.xcassets Specs               → _app-wide-patterns.md §4
  ☐ Info.plist Permissions              → Project_Overview §3 + FR §B
  ☐ Privacy Manifest                    → NFR §2 + _phase-summary.md
  ☐ StoreKit 2 / IAP                    → FR §B (purchase FR) + _phase-summary.md
  ☐ SwiftUI Preview Specs               → Wireframes §B per-screen
```

---

## 5. Ví dụ cụ thể: Implement User Registration trên iOS

**PRD→Roadmap cung cấp**:

- FR-007 "User shall register account"
- AC-007.1: WHEN email is valid AND not duplicate THEN registration succeeds
- WF-005 Sign-up screen với token paths
- Spec-003 auth-account phase 2

**iOS implementation cần thêm**:

```swift
// 1. SwiftData Model (nhúng vào FR §B / Roadmap §C)
@Model
final class User {
    @Attribute(.unique) var id: UUID
    @Attribute(.unique) var email: String  // RFC 5322 validated
    @Attribute(.unique) var username: String  // 3-20 chars
    var passwordHash: String  // Argon2id cost 12
    var createdAt: Date
    var emailVerifiedAt: Date?
    var lastLoginAt: Date?
    
    @Relationship(deleteRule: .cascade, inverse: \Session.user)
    var sessions: [Session] = []
    
    @Relationship(deleteRule: .cascade, inverse: \Profile.user)
    var profile: Profile?
    
    @Transient var isVerified: Bool { emailVerifiedAt != nil }
    
    init(email: String, username: String, passwordHash: String) {
        self.id = UUID()
        self.email = email
        self.username = username
        self.passwordHash = passwordHash
        self.createdAt = Date()
    }
}

@Model
final class Session {
    @Attribute(.unique) var id: UUID
    var user: User?
    var refreshTokenHash: String
    var deviceId: String
    var expiresAt: Date
    
    init(user: User, refreshTokenHash: String, deviceId: String) {
        self.id = UUID()
        self.user = user
        self.refreshTokenHash = refreshTokenHash
        self.deviceId = deviceId
        self.expiresAt = Date().addingTimeInterval(60 * 60 * 24 * 30)  // 30 days
    }
}

// 2. ViewModel (nhúng vào Roadmap §C)
@Observable
@MainActor
final class SignUpViewModel {
    enum State {
        case idle
        case loading
        case success(User)
        case error(SignUpError)
    }
    
    var email: String = ""
    var username: String = ""
    var password: String = ""
    var state: State = .idle
    
    private let authService: AuthService
    private let userRepository: UserRepository
    private let validator: InputValidator
    
    init(authService: AuthService, userRepository: UserRepository, validator: InputValidator) {
        self.authService = authService
        self.userRepository = userRepository
        self.validator = validator
    }
    
    func submit() async {
        guard case .idle = state else { return }
        state = .loading
        
        do {
            try validator.validateEmail(email)
            try validator.validateUsername(username)
            try validator.validatePassword(password)
            
            let user = try await authService.register(
                email: email,
                username: username,
                password: password,
                deviceId: UIDevice.current.identifierForVendor?.uuidString ?? ""
            )
            
            try userRepository.save(user)
            state = .success(user)
        } catch let error as SignUpError {
            state = .error(error)
        } catch {
            state = .error(.unknown(error))
        }
    }
}

// 3. SwiftUI View (nhúng vào Wireframes §B)
struct SignUpView: View {
    @State private var viewModel: SignUpViewModel
    
    init(viewModel: SignUpViewModel) {
        self._viewModel = State(initialValue: viewModel)
    }
    
    var body: some View {
        ScrollView {
            VStack(spacing: ${spacing.lg}) {
                // Hero
                Image(systemName: "person.crop.circle.badge.plus")
                    .font(.system(size: 64))
                    .foregroundStyle(Color.primary.500)
                
                // Form
                TextField("Email", text: $viewModel.email)
                    .textContentType(.emailAddress)
                    .keyboardType(.emailAddress)
                    .autocapitalization(.none)
                    .frame(height: ${component.input.height})  // 48pt
                
                TextField("Username", text: $viewModel.username)
                    .textContentType(.username)
                    .autocapitalization(.none)
                    .frame(height: ${component.input.height})
                
                SecureField("Password", text: $viewModel.password)
                    .textContentType(.newPassword)
                    .frame(height: ${component.input.height})
                
                // Primary CTA
                Button(action: { Task { await viewModel.submit() } }) {
                    switch viewModel.state {
                    case .loading:
                        ProgressView().tint(.white)
                    default:
                        Text("Sign Up").font(.system(size: 16, weight: .semibold))
                    }
                }
                .frame(height: ${component.button.primary.height})  // 48pt
                .frame(maxWidth: .infinity)
                .background(Color.primary.500)
                .clipShape(RoundedRectangle(cornerRadius: ${radius.md}))  // 12pt
                .disabled(viewModel.state == .loading)
            }
            .padding(${spacing.md})  // 16pt
        }
        .onChange(of: viewModel.state) { _, new in
            if case .success = new { /* navigate */ }
        }
    }
}

#Preview {
    SignUpView(viewModel: SignUpViewModel(
        authService: MockAuthService(),
        userRepository: MockUserRepository(),
        validator: InputValidator()
    ))
}

// 4. Test (nhúng vào FR §B Test Scenarios)
@Suite("SignUpViewModel")
final class SignUpViewModelTests {
    @Test("submit with valid input → state becomes success")
    func test_validInput_success() async {
        let vm = SignUpViewModel(...)
        await vm.submit()
        #expect({
            if case .success = vm.state { return true }
            return false
        }())
    }
    
    @Test("submit with duplicate email → state becomes error")
    func test_duplicateEmail_error() async { ... }
    
    @Test("submit with invalid email format → state becomes error")
    func test_invalidEmail_error() async { ... }
}
```

→ **Đây là level detail cần thiết** để iOS dev code mà không phải "tự đoán".

---

## 6. So với benchmark ngành iOS

### Thực tế của các dự án iOS:

| Team type | Doc depth | Ví dụ |
|-----------|-----------|-------|
| Solo indie dev | Code + comments | README + code |
| Startup nhỏ | 5-10 pages | PRD lite + design |
| **Spec-driven pipeline này** | **20-30 pages** | **PRD→Roadmap (7 files)** |
| Production iOS app tại công ty lớn | 50-100+ pages | PRD + Architecture + SwiftUI specs + Tests |
| Apple's own HIG | 200+ pages | HCI guidelines |

**Pipeline hiện tại ~40-50%** của mức cần thiết cho production iOS app tại công ty lớn.

### Mức tối thiểu để "dự án iOS hoàn chỉnh":

Để một AI/iOS dev có thể implement từ A→Z mà không hỏi lại:

- ✅ Planning (đã có — xuất sắc)
- ⚠️ Design system concrete values (1 phần)
- ❌ SwiftData/Core Data schema
- ❌ SwiftUI component code skeleton
- ❌ ViewModel state specs
- ❌ Navigation specs
- ❌ Xcode project structure
- ❌ XCTest/XCUITest specs
- ❌ Assets.xcassets specs
- ❌ Info.plist permissions
- ❌ Privacy manifest

→ **Cần bổ sung ~10 iOS-specific specs** để đạt "complete iOS project".

---

## 7. Mapping: Khoảng trống → Vị trí nhúng trong 7 file hiện có

### 🔴 Tier 1 — iOS Implementation Core

#### 1. SwiftData / Core Data Schema → nhúng vào **FR §B + Roadmap §C**

**Hiện tại FR-XXX có**:

```
**Input**: [Parameter]: [Type, constraints]
**Processing**: 1. [Step]
**Output**: [Expected state]
```

**Mở rộng thành**:

```
**Data Model (SwiftData)**:
  ```swift
  @Model
  final class User {
      @Attribute(.unique) var id: UUID
      @Attribute(.unique) var email: String
      @Attribute(.unique) var username: String
      var passwordHash: String
      var createdAt: Date
      var emailVerifiedAt: Date?
      
      @Relationship(deleteRule: .cascade, inverse: \Session.user)
      var sessions: [Session] = []
      
      @Relationship(deleteRule: .cascade, inverse: \Profile.user)
      var profile: Profile?
      
      @Transient var isVerified: Bool { emailVerifiedAt != nil }
  }
  
  @Model
  final class Session {
      @Attribute(.unique) var id: UUID
      var user: User?
      var refreshTokenHash: String
      var deviceId: String
      var expiresAt: Date
  }
  ```

**Persistence**:
  - Framework: SwiftData
  - Storage: Application Support / default ModelContainer
  - iCloud sync: CloudKit container "iCloud.com.app.project" (if enabled)
  - Schema version: v1 (use VersionedSchema for migrations)

**Queries** (per screen):
  - SignInView: `@Query(filter: #Predicate { $0.email == email })`
  - ProfileView: `@Query var user: User`
  - SessionsView: `@Query(sort: \Session.expiresAt, order: .reverse)`

**Migration plan**:
  - v1 → v2: add `lastLoginAt` field (optional, lightweight migration)
  - v2 → v3: split `username` into `username` + `displayName`
```

→ **FR + Roadmap đã chứa schema SwiftData**, không cần file riêng.

---

#### 2. SwiftUI Component Code Skeleton → nhúng vào **Wireframes §B per-screen**

**Hiện tại per-screen có**:

```
- Archetype, Density, Visual Hierarchy, Content Zones
- ASCII Layout, Components, States, Accessibility, User Flow
```

**Mở rộng**:

```
**Component: PrimaryButton**
  Token refs:
    - ${component.button.primary.height} = 48pt
    - ${color.primary.500} = #FF6B35
    - ${color.primary.600} = #E55A2B (pressed)
    - ${color.text.inverse} = #FFFFFF
    - ${radius.md} = 12pt
    - ${font.button} = system 16pt semibold
  
  SwiftUI skeleton:
    ```swift
    struct PrimaryButton: View {
      let title: String
      let isLoading: Bool
      let action: () -> Void
      
      var body: some View {
        Button(action: action) {
          ZStack {
            if isLoading {
              ProgressView().tint(Color.textInverse)
            } else {
              Text(title).font(.system(size: 16, weight: .semibold))
            }
          }
          .frame(maxWidth: .infinity)
          .frame(height: 48)
          .background(isLoading ? Color.primary600 : Color.primary500)
          .clipShape(RoundedRectangle(cornerRadius: 12))
          .foregroundStyle(Color.textInverse)
        }
        .disabled(isLoading)
        .sensoryFeedback(.impact(weight: .light), trigger: isLoading)
      }
    }
    
    #Preview("Default") {
      PrimaryButton(title: "Sign Up", isLoading: false) {}
    }
    #Preview("Loading") {
      PrimaryButton(title: "Sign Up", isLoading: true) {}
    }
    ```
  
  State machine:
    default → loading (on tap, optimistic) → success | error → default
    disabled (when validation fails)
  
  Animation: withAnimation(.spring(response: 0.3, dampingFraction: 0.7)) when isLoading toggles
  
  Haptic: .sensoryFeedback(.impact(weight: .light)) on tap
  
  Accessibility:
    - .accessibilityLabel(title)
    - .accessibilityHint("Double tap to submit")
    - .accessibilityAddTraits(.isButton)
```

→ **Wireframes đã chứa SwiftUI code skeleton**, không cần file riêng.

---

#### 3. ViewModel / State Specs → nhúng vào **Roadmap §C (ViewModels section)**

**Hiện tại Roadmap §C**:

```
Spec-XXX/
└── ViewModels/
    └── [ViewModelName].swift
        Classes: [ViewModelName] (@MainActor, ObservableObject)
        Functions: [load], [submit]
        Covers: FR-XXX
```

**Mở rộng**:

```
Spec-003-auth-account/
└── ViewModels/
    └── SignUpViewModel.swift
        ```swift
        @Observable
        @MainActor
        final class SignUpViewModel {
            // MARK: - State
            enum State: Equatable {
                case idle
                case loading
                case success(User)
                case error(SignUpError)
            }
            
            // MARK: - Inputs
            var email: String = ""
            var username: String = ""
            var password: String = ""
            
            // MARK: - State
            var state: State = .idle
            
            // MARK: - Dependencies
            private let authService: AuthService
            private let userRepository: UserRepository
            private let validator: InputValidator
            private let analytics: AnalyticsService
            
            // MARK: - Init
            init(
                authService: AuthService = .live,
                userRepository: UserRepository = .live,
                validator: InputValidator = .live,
                analytics: AnalyticsService = .live
            ) {
                self.authService = authService
                self.userRepository = userRepository
                self.validator = validator
                self.analytics = analytics
            }
            
            // MARK: - Intents
            func submit() async {
                guard case .idle = state else { return }
                state = .loading
                
                do {
                    try validator.validateEmail(email)
                    try validator.validateUsername(username)
                    try validator.validatePassword(password)
                    
                    let user = try await authService.register(
                        email: email,
                        username: username,
                        password: password,
                        deviceId: UIDevice.current.identifierForVendor?.uuidString ?? ""
                    )
                    
                    try userRepository.save(user)
                    analytics.track("auth_registered", properties: ["method": "email"])
                    state = .success(user)
                } catch let error as SignUpError {
                    analytics.track("error_occurred", properties: ["code": error.code])
                    state = .error(error)
                } catch {
                    state = .error(.unknown(error))
                }
            }
            
            func reset() {
                email = ""
                username = ""
                password = ""
                state = .idle
            }
            
            // MARK: - Computed
            var canSubmit: Bool {
                !email.isEmpty && !username.isEmpty && !password.isEmpty && state != .loading
            }
        }
        
        enum SignUpError: LocalizedError, Equatable {
            case invalidEmail
            case invalidUsername
            case weakPassword
            case duplicateEmail
            case networkError(URLError)
            case unknown(Error)
            
            var errorDescription: String? { ... }  // User-facing messages
            var code: String { ... }  // For analytics
        }
        ```
        
        Covers: FR-007 (register), FR-008 (validation), FR-009 (error handling)
```

→ **Roadmap §C đã chứa ViewModel spec đầy đủ**, không cần file riêng.

---

#### 4. Navigation Specs → nhúng vào **UX_Flows §B + Roadmap §C**

**Hiện tại UX_Flows có**:

```
- Per-screen Mermaid
- Cross-domain references
```

**Mở rộng**:

```
**Navigation Spec (SwiftUI NavigationStack)**

  Routes (typed):
    ```swift
    enum AppRoute: Hashable {
        case home
        case profile(User.ID)
        case settings
        case orderDetail(Order.ID)
        case cart
        case auth(AuthRoute)
    }
    
    enum AuthRoute: Hashable {
        case login
        case signup
        case forgotPassword
        case verifyEmail(email: String)
    }
    ```

  NavigationStack setup (Root):
    ```swift
    @Observable
    @MainActor
    final class AppCoordinator {
        var authPath = NavigationPath()
        var mainPath = NavigationPath()
        var presentedSheet: AppSheet?
        var presentedFullScreen: AppFullScreen?
        
        func navigate(to route: AppRoute) {
            switch route {
            case .auth(let authRoute):
                authPath.append(authRoute)
            case .home:
                authPath = NavigationPath()
                mainPath = NavigationPath()
            default:
                mainPath.append(route)
            }
        }
        
        func present(_ sheet: AppSheet) { presentedSheet = sheet }
        func presentFullScreen(_ screen: AppFullScreen) { presentedFullScreen = screen }
    }
    ```

  Deep link handling:
    ```swift
    .onOpenURL { url in
        guard let route = AppRoute.from(url: url) else { return }
        coordinator.navigate(to: route)
    }
    ```

  Universal Links:
    - applinks:app.example.com
    - Associated Domains entitlement

  State restoration:
    - @SceneStorage("mainPath") var encodedMainPath: Data?
    - Restore NavigationPath on app launch
```

→ **UX_Flows + Roadmap §C đã chứa Navigation spec**, không cần file riêng.

---

#### 5. Xcode Project Structure → nhúng vào **Roadmap §C + `_phase-summary.md`**

**Hiện tại Roadmap §C chỉ nói Swift files**. Mở rộng thành:

```
**Project Structure (Xcode)**

  ProjectName.xcodeproj
  ├─ ProjectName (target: iOS app)
  │   ├─ Build settings:
  │   │   - SWIFT_VERSION = 5.9
  │   │   - IPHONEOS_DEPLOYMENT_TARGET = 17.0
  │   │   - PRODUCT_BUNDLE_IDENTIFIER = com.example.app
  │   │   - MARKETING_VERSION = 1.0.0
  │   │   - CURRENT_PROJECT_VERSION = 1
  │   ├─ Capabilities:
  │   │   - Push Notifications
  │   │   - Sign in with Apple
  │   │   - In-App Purchase
  │   │   - Keychain Sharing (group.com.example.app)
  │   │   - App Groups (group.com.example.app)
  │   ├─ Info.plist:
  │   │   - NSCameraUsageDescription = "Used to scan QR codes"
  │   │   - NSPhotoLibraryUsageDescription = "Used to upload photos"
  │   │   - NSLocationWhenInUseUsageDescription = "Used to find nearby places"
  │   │   - NSFaceIDUsageDescription = "Used to secure your account"
  │   │   - ITSAppUsesNonExemptEncryption = false
  │   ├─ Frameworks (auto-linked):
  │   │   - SwiftUI, SwiftData, CloudKit, StoreKit, AuthenticationServices, LocalAuthentication
  │   └─ SPM dependencies:
  │       - swift-snapshot-testing (test only)
  │       - ViewInspector (test only)
  │
  ├─ ProjectNameTests (target: unit tests)
  │   - Test target type: Unit Test Bundle
  │   - Host application: ProjectName
  │   - Coverage: enabled
  │   - Target coverage threshold: 80%
  │
  ├─ ProjectNameUITests (target: UI tests)
  │   - Test target type: UI Testing Bundle
  │   - Host application: ProjectName
  │   - Test plans: SmokeTest.xctestplan, FullTest.xctestplan
  │
  ├─ ProjectNameWidgets (target: widget extension)
  │   - Bundle identifier: com.example.app.widgets
  │   - WidgetKit framework
  │   - Shared with main app via App Group
  │
  └─ Shared/
      - SharedModels (SwiftData models shared with widget)

  Schemes:
  - ProjectName-Debug (development, Fastlane snapshot enabled)
  - ProjectName-Release (production build)
  - ProjectName-Staging (TestFlight external)

  Build configurations:
  - Debug: SWIFT_ACTIVE_COMPILATION_CONDITIONS = DEBUG, DEVELOPMENT
  - Release: SWIFT_OPTIMIZATION_LEVEL = -O, SWIFT_COMPILATION_MODE = whole-module
  - Staging: APP_STORE_CONNECT_API_KEY_PATH = staging
```

→ **Roadmap §C + _phase-summary.md đã chứa Xcode structure**, không cần file riêng.

---

#### 6. XCTest / XCUITest Specs → nhúng vào **FR §B (Test Scenarios)**

**Hiện tại FR có**:

```
**Acceptance Criteria** (verbatim từ UC)
```

**Mở rộng**:

```
**Acceptance Criteria** (verbatim từ UC):
  - AC-007.1: WHEN email is valid AND not duplicate THEN registration succeeds
  - AC-007.2: IF email format invalid THEN show [Inline Error §2.3]

**Test Scenarios (XCTest + XCUITest)**:

  Unit Tests (ProjectNameTests/SignUpViewModelTests.swift):
    ```swift
    @Suite("SignUpViewModel")
    final class SignUpViewModelTests {
        let mockAuth = MockAuthService()
        let mockRepo = MockUserRepository()
        let mockValidator = MockValidator()
        let mockAnalytics = MockAnalyticsService()
        var vm: SignUpViewModel!
        
        init() {
            vm = SignUpViewModel(
                authService: mockAuth,
                userRepository: mockRepo,
                validator: mockValidator,
                analytics: mockAnalytics
            )
        }
        
        @Test("submit with valid input → success state")
        func test_validInput_success() async {
            await vm.submit()
            #expect({
                if case .success = vm.state { return true }
                return false
            }())
            #expect(mockAnalytics.trackedEvents.contains("auth_registered"))
        }
        
        @Test("submit with duplicate email → error state")
        func test_duplicateEmail_error() async {
            mockAuth.shouldThrow = SignUpError.duplicateEmail
            await vm.submit()
            #expect(vm.state == .error(.duplicateEmail))
        }
        
        @Test("submit with invalid email → error state")
        func test_invalidEmail_error() async {
            mockValidator.emailValid = false
            await vm.submit()
            #expect(vm.state == .error(.invalidEmail))
        }
        
        @Test("canSubmit is false when fields empty")
        func test_canSubmit_emptyFields() {
            #expect(vm.canSubmit == false)
        }
        
        @Test("canSubmit is true when fields filled")
        func test_canSubmit_filledFields() {
            vm.email = "alice@test.com"
            vm.username = "alice"
            vm.password = "Pass123!"
            #expect(vm.canSubmit == true)
        }
    }
    ```

  UI Tests (ProjectNameUITests/SignUpFlowTests.swift):
    ```swift
    final class SignUpFlowTests: XCTestCase {
        var app: XCUIApplication!
        
        override func setUp() {
            app = XCUIApplication()
            app.launch()
        }
        
        func test_signUpHappyPath_navigatesToHome() {
            app.buttons["Sign Up"].tap()
            app.textFields["Email"].tap()
            app.textFields["Email"].typeText("alice@test.com")
            app.textFields["Username"].tap()
            app.textFields["Username"].typeText("alice")
            app.secureTextFields["Password"].tap()
            app.secureTextFields["Password"].typeText("Pass123!")
            
            let submit = app.buttons["Submit"]
            XCTAssertTrue(submit.waitForExistence(timeout: 2))
            submit.tap()
            
            let homeTitle = app.staticTexts["Home"]
            XCTAssertTrue(homeTitle.waitForExistence(timeout: 3))
        }
        
        func test_signUpWithDuplicateEmail_showsInlineError() {
            // ... similar flow but with known duplicate email
            // Assert inline error appears
        }
    }
    ```

  Snapshot Tests (ProjectNameTests/SignUpViewSnapshotTests.swift):
    ```swift
    final class SignUpViewSnapshotTests: XCTestCase {
        func test_signUpView_defaultState() {
            let vm = SignUpViewModel(...)
            let view = SignUpView(viewModel: vm)
            assertSnapshot(of: view, as: .image(layout: .device(config: .iPhone14)))
        }
        
        func test_signUpView_loadingState() {
            let vm = SignUpViewModel(...)
            // set vm.state = .loading
            let view = SignUpView(viewModel: vm)
            assertSnapshot(of: view, as: .image(layout: .device(config: .iPhone14)))
        }
        
        func test_signUpView_errorState() {
            // similar
        }
    }
    ```

  Coverage target: 85% for SignUpViewModel
  Edge cases:
    - Submit button disabled while loading (race condition)
    - Email exists but unverified → resend verification instead of error
    - Network mid-request → retry per [NFR §3.5]
    - User back-navigates during loading → cancel task
    - ViewModel deinit during in-flight request → no crash
```

→ **FR đã chứa test specs (unit + UI + snapshot)**, không cần `Test_Strategy.md`.

---

### 🟡 Tier 2 — iOS-Specific Details

#### 7. Assets.xcassets Specs → nhúng vào **`_app-wide-patterns.md §4 Design Assets`**

**Mở rộng**:

```
## §4 Design Assets (Assets.xcassets)

### §4.1 Folder Structure
  Assets.xcassets/
  ├── AppIcon.appiconset/
  │   ├── Contents.json
  │   ├── icon-1024.png      (marketing, 1024×1024)
  │   ├── icon-60@2x.png     (iPhone @2x, 120×120)
  │   ├── icon-60@3x.png     (iPhone @3x, 180×180)
  │   ├── icon-76.png        (iPad, 76×76)
  │   ├── icon-76@2x.png     (iPad @2x, 152×152)
  │   ├── icon-83.5@2x.png   (iPad Pro, 167×167)
  │   └── icon-1024-marketing.png
  │
  ├── AccentColor.colorset/
  │   ├── Contents.json (light + dark variants)
  │   └── primary.500 = #FF6B35 / primary.400 (dark)
  │
  ├── ColorPalette/                  (token-driven colors)
  │   ├── Primary500.colorset
  │   ├── Primary600.colorset
  │   ├── Neutral50.colorset
  │   ├── Neutral900.colorset
  │   └── TextInverse.colorset
  │
  ├── ImageHero/                     (photography)
  │   ├── onboarding-1.imageset
  │   ├── onboarding-2.imageset
  │   └── onboarding-3.imageset
  │
  ├── IllustrationEmpty/             (empty states)
  │   ├── empty-cart.imageset
  │   ├── empty-notifications.imageset
  │   └── empty-orders.imageset
  │
  ├── Symbols/                       (SF Symbols references, optional)
  │   └── home.symbolset
  │
  └── Data/                          (JSON/plist assets)
      ├── config.json
      └── feature-flags.json

### §4.2 Image Specifications
  - App Icon: PNG, sRGB, no alpha (App Store rejects alpha)
  - Photography: JPEG @ 80% quality, max 1920×1080
  - Illustrations: SVG → PDF vector (scales perfectly)
  - @1x/@2x/@3x for raster images

### §4.3 Color Set Format (Contents.json)
  ```json
  {
    "colors": [
      {
        "color": {
          "color-space": "srgb",
          "components": { "alpha": "1.000", "blue": "0x35", "green": "0x6B", "red": "0xFF" }
        },
        "idiom": "universal"
      },
      {
        "appearances": [{ "appearance": "luminosity", "value": "dark" }],
        "color": {
          "color-space": "srgb",
          "components": { "alpha": "1.000", "blue": "0x40", "green": "0x80", "red": "0xFF" }
        },
        "idiom": "universal"
      }
    ],
    "info": { "author": "xcode", "version": 1 }
  }
  ```
```

→ **`_app-wide-patterns.md §4` đã có**, chỉ cần chi tiết hóa cho Assets.xcassets.

---

#### 8. Info.plist Permissions → nhúng vào **Project_Overview §3 + FR §B**

**Mở rộng Project_Overview §3.3 (Architectural Decisions)** thêm subsection, hoặc thêm vào FR §B cho mỗi FR dùng permission:

```
**Permissions required** (Info.plist):
  - NSCameraUsageDescription = "Used to scan QR codes for quick login"
  - NSPhotoLibraryUsageDescription = "Used to upload your profile photo"
  - NSLocationWhenInUseUsageDescription = "Used to show nearby places"
  - NSFaceIDUsageDescription = "Used to securely sign in"
  - NSUserTrackingUsageDescription = "Used to personalize your experience" (if applicable)
  - ITSAppUsesNonExemptEncryption = false (default for most apps)

**Permission request flow**:
  - iOS shows alert only when API is first called (not at launch)
  - For camera/photos: ask before upload action, not on screen open
  - For location: ask when "nearby" feature first used
  - For tracking: ask via ATTrackingManager.requestTrackingAuthorization()
```

→ **Project_Overview §3 hoặc FR §B đã có chỗ**, thêm permission specs.

---

#### 9. Privacy Manifest (PrivacyInfo.xcprivacy) → nhúng vào **NFR §2 + _phase-summary.md**

**Mở rộng NFR §2 (Security & Privacy)**:

```
### 2.X Privacy Manifest (PrivacyInfo.xcprivacy) — required từ 1/5/2024

  Required Reason API declarations:
    - NSPrivacyAccessedAPICategoryFileTimestamp: Reason "C617.1" (display to user)
    - NSPrivacyAccessedAPICategorySystemBootTime: Reason "35F9.1" (analytics)
    - NSPrivacyAccessedAPICategoryUserDefaults: Reason "CA92.1" (app functionality)
    - NSPrivacyAccessedAPICategoryDiskSpace: Reason "85F4.1" (app functionality)
  
  Tracking domains: []
  
  Collected data types (matches App Privacy in App Store Connect):
    - Email: Used for authentication, Linked to user
    - User ID: Used for analytics, Linked to user
    - Crash logs: Used for diagnostics, Not linked to user
    - Usage analytics: Used for product improvement, Not linked to user
```

**Hoặc thêm vào `_phase-summary.md` cho mỗi phase**:

```
**Privacy manifest**:
  - PrivacyInfo.xcprivacy created
  - Required Reason APIs declared
  - Privacy nutrition labels documented in App Store Connect
  - PrivacyInfo.xcprivacy validated by `xcrun privacy-manifest validate`
```

→ **NFR §2 + _phase-summary.md đã có chỗ**, thêm privacy manifest spec.

---

#### 10. StoreKit 2 / IAP → nhúng vào **FR §B (purchase FR) + _phase-summary.md**

**Mở rộng FR cho mỗi IAP feature**:

```
**Product Configuration** (StoreKit Configuration .storekit):
  Subscription Plans:
    - com.app.subscription.monthly: $4.99, 1 month duration, intro offer 7-day free trial
    - com.app.subscription.yearly: $39.99, 1 year duration, intro offer 14-day free trial
    - com.app.lifetime: $99.99, non-consumable
  
  Implementation (StoreKit 2):
    ```swift
    @Observable
    @MainActor
    final class StoreManager {
        private(set) var products: [Product] = []
        private(set) var purchasedSubscriptions: [Product] = []
        
        func loadProducts() async {
            do {
                products = try await Product.products(for: [
                    "com.app.subscription.monthly",
                    "com.app.subscription.yearly",
                    "com.app.lifetime"
                ])
            } catch {
                // Handle error
            }
        }
        
        func purchase(_ product: Product) async throws -> Transaction? {
            let result = try await product.purchase()
            switch result {
            case .success(let verification):
                let transaction = try checkVerified(verification)
                await transaction.finish()
                return transaction
            case .userCancelled:
                return nil
            case .pending:
                return nil
            @unknown default:
                return nil
            }
        }
        
        func restorePurchases() async {
            for await result in Transaction.currentEntitlements {
                if case .verified(let transaction) = result {
                    // Update subscription state
                }
            }
        }
        
        private func checkVerified<T>(_ result: VerificationResult<T>) throws -> T {
            switch result {
            case .verified(let safe): return safe
            case .unverified: throw StoreError.failedVerification
            }
        }
    }
    ```

  Transaction observer (AppDelegate):
    ```swift
    .task {
        for await result in Transaction.updates {
            if case .verified(let transaction) = result {
                // Handle subscription change
                await transaction.finish()
            }
        }
    }
    ```

  StoreKit Configuration file: ProjectName.storekit (for testing)
```

→ **FR §B cho purchase FR đã chứa StoreKit spec**, không cần file riêng.

---

#### 11. SwiftUI Preview Specs → nhúng vào **Wireframes §B per-screen**

**Mở rộng Wireframes §B thêm Preview section**:

```
**SwiftUI Previews** (per-screen):
    ```swift
    #Preview("Default State") {
        SignUpView(viewModel: SignUpViewModel(
            authService: MockAuthService(),
            userRepository: MockUserRepository(),
            validator: MockValidator(),
            analytics: MockAnalyticsService()
        ))
    }
    
    #Preview("Loading State") {
        let vm = SignUpViewModel(...)
        Task { await vm.submit() }
        return SignUpView(viewModel: vm)
    }
    
    #Preview("Error State — Duplicate Email") {
        let vm = SignUpViewModel(...)
        vm.state = .error(.duplicateEmail)
        return SignUpView(viewModel: vm)
    }
    
    #Preview("iPhone SE - Small Screen") {
        SignUpView(viewModel: SignUpViewModel(...))
            .previewDevice("iPhone SE (3rd generation)")
    }
    
    #Preview("iPhone 14 Pro Max - Large Screen") {
        SignUpView(viewModel: SignUpViewModel(...))
            .previewDevice("iPhone 14 Pro Max")
    }
    
    #Preview("Dark Mode") {
        SignUpView(viewModel: SignUpViewModel(...))
            .preferredColorScheme(.dark)
    }
    
    #Preview("Dynamic Type XXXL") {
        SignUpView(viewModel: SignUpViewModel(...))
            .dynamicTypeSize(.xxxLarge)
    }
    ```

  Mock data builders (in ProjectNameTests/Mocks/):
    - MockAuthService (configurable: shouldThrow, delay)
    - MockUserRepository (in-memory storage)
    - MockValidator (toggle individual validations)
    - MockAnalyticsService (tracks events for assertions)
```

→ **Wireframes §B đã chứa Preview specs**, không cần file riêng.

---

### 🟢 Tier 3 — Project-Specific iOS Features

#### 12. Sign in with Apple → nhúng vào **FR §B (auth FR)**

```
**Authentication Services**:
  ```swift
  @MainActor
  final class SignInWithAppleCoordinator: NSObject, ASAuthorizationAppleIDProviderDelegate {
      func startSignIn() {
          let provider = ASAuthorizationAppleIDProvider()
          let request = provider.createRequest()
          request.requestedScopes = [.fullName, .email]
          
          let controller = ASAuthorizationController(authorizationRequests: [request])
          controller.delegate = self
          controller.presentationContextProvider = self
          controller.performRequests()
      }
  }
  
  // Handle credential
  func authorizationController(controller: ASAuthorizationController, 
                                didCompleteWithAuthorization authorization: ASAuthorization) {
      guard let credential = authorization.credential as? ASAuthorizationAppleIDCredential else { return }
      let userIdentifier = credential.user  // Store in Keychain
      let identityToken = credential.identityToken  // Send to backend
      // ... create account or sign in existing user
  }
  ```

  Keychain storage: kSecClassGenericPassword, kSecAttrAccessibleWhenUnlockedThisDeviceOnly
```

#### 13. Push Notifications → nhúng vào **FR §B (push FR) + _phase-summary.md**

```
**Push Notifications Setup**:
  - Capabilities: Push Notifications (APNs)
  - Info.plist: UIBackgroundModes = ["remote-notification"]
  - AppDelegate:
    ```swift
    func application(_ application: UIApplication, 
                     didFinishLaunchingWithOptions launchOptions: ...) -> Bool {
        UNUserNotificationCenter.current().delegate = self
        application.registerForRemoteNotifications()
        return true
    }
    
    func application(_ application: UIApplication,
                     didRegisterForRemoteNotificationsWithDeviceToken deviceToken: Data) {
        let token = deviceToken.map { String(format: "%02x", $0) }.joined()
        // Send token to backend
    }
    ```
  - Permission request: shown on first relevant action (not at launch)
  - Payload schema: {"aps": {"alert": {...}, "badge": N, "sound": "default"}, "custom": {...}}
```

#### 14. App Intents → nhúng vào **FR §B (intents FR)**

```
**App Intents** (Siri / Shortcuts):
    ```swift
    struct CreateOrderIntent: AppIntent {
        static let title: LocalizedStringResource = "Create Order"
        static let description = IntentDescription("Create a new order from cart items")
        
        @Parameter(title: "Quantity") var quantity: Int?
        
        func perform() async throws -> some IntentResult & ProvidesDialog {
            // Implementation
            let order = try await orderService.create(items: cart.items, quantity: quantity ?? 1)
            return .result(dialog: "Order \(order.id) created!")
        }
    }
    
    struct AppShortcuts: AppShortcutsProvider {
        static var appShortcuts: [AppShortcut] {
            AppShortcut(
                intent: CreateOrderIntent(),
                phrases: ["Create order in \(.applicationName)"],
                shortTitle: "Create Order",
                systemImageName: "cart.badge.plus"
            )
        }
    }
    ```
```

#### 15. Live Activities → nhúng vào **FR §B + extension target specs**

```
**ActivityAttributes**:
    ```swift
    struct OrderTrackingAttributes: ActivityAttributes {
        public typealias OrderState = ContentState
        
        public struct ContentState: Codable, Hashable {
            var stage: String  // "preparing", "shipping", "delivered"
            var etaMinutes: Int
        }
        
        var orderId: String
    }
    ```

  Start activity:
    ```swift
    let attributes = OrderTrackingAttributes(orderId: "ORD-123")
    let contentState = OrderTrackingAttributes.ContentState(stage: "preparing", etaMinutes: 30)
    let activity = try Activity.request(
        attributes: attributes,
        content: ActivityContent(state: contentState, staleDate: nil),
        pushType: .token  // for remote updates
    )
    ```
```

#### 16. WidgetKit → nhúng vào **Roadmap §C (extension target)**

```
**ProjectNameWidgets target**:
  - Bundle ID: com.example.app.widgets
  - App Group: group.com.example.app (shared with main app)
  - TimelineProvider implementation
  - Widget views (small, medium, large, extraLarge)
  - Configuration intent (for configurable widgets)
```

---

## 8. Tổng kết: Bảng mapping cuối cùng

| Khoảng trống iOS | File hiện có | Section cần mở rộng |
|------------------|--------------|---------------------|
| SwiftData/Core Data Schema | FR.md + Roadmap §C | §B thêm `Data Model (SwiftData)`, §C thêm `@Model` code |
| SwiftUI Component Code | Wireframes §B per-screen | Thêm `SwiftUI skeleton` với `@Observable`, modifiers |
| ViewModel / State | Roadmap §C | §C ViewModels có full `@Observable` class spec |
| Navigation (NavigationStack) | UX_Flows §B + Roadmap §C | Thêm `NavigationStack` routes, deep link |
| Xcode Project Structure | Roadmap §C + _phase-summary.md | §C thêm targets, schemes, build settings |
| XCTest/XCUITest Specs | FR §B | Thêm `Test Scenarios` (unit + UI + snapshot) |
| Assets.xcassets | _app-wide-patterns.md §4 | Mở rộng thành Assets.xcassets structure |
| Info.plist Permissions | Project_Overview §3 + FR §B | Thêm `NSCameraUsageDescription` etc. |
| Privacy Manifest | NFR §2 + _phase-summary.md | Thêm `PrivacyInfo.xcprivacy` spec |
| StoreKit 2 / IAP | FR §B (purchase FR) | Thêm StoreKit 2 code skeleton |
| SwiftUI Previews | Wireframes §B per-screen | Thêm `#Preview` blocks |
| Sign in with Apple | FR §B (auth FR) | Thêm `ASAuthorizationAppleIDProvider` code |
| Push Notifications | FR §B + _phase-summary.md | Thêm APNs setup |
| App Intents | FR §B | Thêm `AppIntent` structs |
| Live Activities | FR §B + Roadmap §C | Thêm `ActivityAttributes` + widget extension |
| WidgetKit | Roadmap §C | Extension target spec |

---

## 9. Action items cho AI agent (iOS-focused)

Khi invoke mỗi skill, agent cần:

### `project-docs-prd`
- §10 mở rộng thành event schema (table)
- §7.6 có Localization subsection
- §7.2 có concrete iOS stack với version numbers (Swift 5.9, iOS 17, SwiftUI 5, SwiftData, etc.)

### `project-docs-overview`
- §3.3 format thành ADR (Context/Decision/Consequences) cho iOS decisions
- §3 thêm iOS-specific: SwiftUI vs UIKit, SwiftData vs Core Data, NavigationStack, async/await
- §3.4 thêm Info.plist permissions overview (which permissions, why)

### `project-docs-fr`
- FR schema bổ sung fields iOS-specific: `Data Model (SwiftData)`, `SwiftUI Components`, `ViewModel Spec`, `Test Scenarios`
- B ter mở rộng từ "context variations" → thêm SwiftUI state variations
- §F NFR mapping có cả measurement tool (XCTest, MetricKit, os_signpost)

### `project-docs-wireframes`
- Per-screen spec bổ sung `SwiftUI skeleton` (full struct với @State, @Binding, body)
- Per-screen spec bổ sung `#Preview` blocks với mock data
- `_common-components.md` bổ sung `§X Token Reference` (concrete values) + SwiftUI component code
- ASCII layout có animation API spec (`withAnimation(.spring)`)

### `project-docs-flows`
- Per-flow có SwiftUI NavigationStack routes spec
- Per-flow có performance budget (e.g., "this flow must complete in ≤2s")
- Error paths có retry policy + Swift Concurrency `Task` management

### `project-docs-roadmap`
- §C file breakdown expand với SwiftUI/SwiftData code skeletons
- §C ViewModels có full `@Observable` class spec
- §C Services có full URLSession/repository spec (không phải backend schema)
- `_phase-summary.md` có Xcode targets + schemes + SPM deps + Privacy manifest
- §E Exit criteria có build/test/archive/TestFlight gates

### `project-docs-quality-gates`
- Thêm check: "FR có SwiftData `@Model` field" (nếu FR touch data entity)
- Thêm check: "FR có Test Scenarios (unit + UI + snapshot)"
- Thêm check: "Wireframe có SwiftUI skeleton + #Preview"
- Thêm check: "Roadmap có Xcode target structure + Info.plist permissions"
- Thêm check: "Phase summary có Privacy manifest + TestFlight setup"

---

## 10. Kết luận

**Pipeline hiện tại**:

- ✅ Xuất sắc cho **planning & design** (40-50% complete iOS project scope)
- ⚠️ Đủ cho **PM/Designer/Tech Lead** planning
- ❌ **CHƯA đủ** cho iOS dev implement complete project

**Để đạt "complete iOS project"**, chỉ cần **mở rộng schema** của các field/section đã có trong 7 file hiện tại:

### 🔴 Tier 1 — Phải có (Core iOS Implementation)
1. **SwiftData Schema** → FR §B + Roadmap §C
2. **SwiftUI Component Code Skeleton** → Wireframes §B per-screen
3. **ViewModel / State Specs** → Roadmap §C ViewModels section
4. **Navigation Specs** → UX_Flows §B + Roadmap §C
5. **Xcode Project Structure** → Roadmap §C + _phase-summary.md
6. **XCTest/XCUITest Specs** → FR §B Test Scenarios

### 🟡 Tier 2 — Nên có (iOS Resources)
7. **Assets.xcassets Specs** → _app-wide-patterns.md §4
8. **Info.plist Permissions** → Project_Overview §3 + FR §B
9. **Privacy Manifest** → NFR §2 + _phase-summary.md
10. **StoreKit 2 / IAP** → FR §B purchase FR
11. **SwiftUI Preview Specs** → Wireframes §B per-screen

### 🟢 Tier 3 — Tùy dự án
12. **Sign in with Apple** → FR §B auth FR
13. **Push Notifications** → FR §B + _phase-summary.md
14. **App Intents** → FR §B intents FR
15. **Live Activities / Widgets** → FR §B + extension target specs

**Trade-off chính**:

- Mở rộng schema = tăng thời gian viết docs ~30-50%
- Nhưng giảm "tự đoán" của dev → giảm bugs/inconsistency

**Khuyến nghị**: Update template files + skill instructions để bắt buộc các field iOS-specific này. Quality gates enforce chúng. Không cần thêm file mới, không cần thêm pipeline step.

---

*Báo cáo đánh giá này dựa trên việc đọc chi tiết 31 file trong pipeline iOS Spec-Driven. Phạm vi: **iOS thuần** (Swift, SwiftUI, SwiftData, StoreKit, MapKit, v.v.) — KHÔNG bao gồm backend.*
