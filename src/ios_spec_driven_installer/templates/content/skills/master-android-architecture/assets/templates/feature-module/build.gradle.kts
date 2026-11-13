plugins {
    alias(libs.plugins.app.android.feature)
}

android {
    namespace = "com.example.feature.booking"
}

dependencies {
    implementation(projects.core.data)
    testImplementation(projects.core.testing)
}
