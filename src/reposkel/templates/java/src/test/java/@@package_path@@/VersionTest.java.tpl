package @@package_id@@;

import static org.junit.jupiter.api.Assertions.assertFalse;

import org.junit.jupiter.api.Test;

class VersionTest {
    @Test
    void versionIsDefined() {
        assertFalse(Version.CURRENT.isEmpty());
    }
}
