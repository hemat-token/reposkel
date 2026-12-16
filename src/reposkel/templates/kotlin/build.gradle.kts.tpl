plugins {
    alias(libs.plugins.kotlin.jvm)
    `java-library`
}

group = "@@package_id@@"
version = "0.1.0"

kotlin {
    jvmToolchain(17)
}

dependencies {
    testImplementation(kotlin("test"))
}

tasks.test {
    useJUnitPlatform()
}
