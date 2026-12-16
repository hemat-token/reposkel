import XCTest
@testable import @@camel@@

final class @@camel@@Tests: XCTestCase {
    func testVersionIsSet() {
        XCTAssertFalse(@@camel@@.version.isEmpty)
    }
}
