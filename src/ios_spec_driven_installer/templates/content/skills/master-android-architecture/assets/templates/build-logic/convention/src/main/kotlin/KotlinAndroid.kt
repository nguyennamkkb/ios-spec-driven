import com.android.build.api.dsl.CommonExtension
import org.gradle.api.Project
import org.gradle.api.artifacts.VersionCatalog
import org.gradle.api.artifacts.VersionCatalogsExtension
import org.gradle.kotlin.dsl.getByType

val Project.libs: VersionCatalog
    get() = extensions.getByType<VersionCatalogsExtension>().named("libs")

internal fun Project.configureAndroidCommon(extension: CommonExtension) {
    extension.apply {
        compileSdk = 36
        defaultConfig.minSdk = 26
        compileOptions.sourceCompatibility = org.gradle.api.JavaVersion.VERSION_17
        compileOptions.targetCompatibility = org.gradle.api.JavaVersion.VERSION_17
    }
}
