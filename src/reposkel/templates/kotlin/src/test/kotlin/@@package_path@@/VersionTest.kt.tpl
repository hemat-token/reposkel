package @@package_id@@

import kotlin.test.Test
import kotlin.test.assertTrue

class VersionTest {
    @Test
    fun versionIsDefined() {
        assertTrue(Version.CURRENT.isNotEmpty())
    }
}
