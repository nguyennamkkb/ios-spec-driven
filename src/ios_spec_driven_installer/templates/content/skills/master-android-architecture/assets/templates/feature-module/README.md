# Feature module template

Replace `Booking`/`booking` with the feature name. Structure:

```
feature/booking/
├── build.gradle.kts
└── src/
    ├── main/kotlin/com/example/feature/booking/
    │   ├── BookingNavigation.kt     NavKey + entry for Navigation 3
    │   ├── BookingUiState.kt        UiState + Action
    │   ├── BookingViewModel.kt
    │   └── BookingScreen.kt         Route (stateful) + Screen (stateless) + Preview
    └── test/kotlin/com/example/feature/booking/
        └── BookingViewModelTest.kt
core/data/.../BookingRepository.kt       interface + offline-first impl
core/testing/.../FakeBookingRepository.kt
```

The names `UiText`, `DataError`, `DataException`, `runCatchingCancellable`, `MainDispatcherRule`, `AppTheme`, `LoadingState`, `ErrorState`, `EmptyState` are helpers located in `core:common`, `core:designsystem`, `core:testing` — see `references/01-architecture.md` and `07-testing.md`.
