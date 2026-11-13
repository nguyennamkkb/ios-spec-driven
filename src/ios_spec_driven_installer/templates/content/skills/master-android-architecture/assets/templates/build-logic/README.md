# build-logic template

```
build-logic/
├── settings.gradle.kts
└── convention/
    ├── build.gradle.kts
    └── src/main/kotlin/
        ├── AndroidFeatureConventionPlugin.kt
        └── KotlinAndroid.kt
gradle/libs.versions.toml
```

In the root `settings.gradle.kts`:
```kotlin
pluginManagement { includeBuild("build-logic") }
enableFeaturePreview("TYPESAFE_PROJECT_ACCESSORS")
```

**Important:** this is a scaffold based on AGP 9 (integrated Kotlin, new DSL). The DSL API may differ between AGP versions — check the current AGP docs and the Now in Android repo before using it. Every version in `libs.versions.toml` is written as `x.y.z`: fill in the latest stable version when creating the project.
