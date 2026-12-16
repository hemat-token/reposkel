// swift-tools-version:5.9
import PackageDescription

let package = Package(
    name: "@@camel@@",
    products: [
        .library(name: "@@camel@@", targets: ["@@camel@@"]),
    ],
    targets: [
        .target(name: "@@camel@@"),
        .testTarget(name: "@@camel@@Tests", dependencies: ["@@camel@@"]),
    ]
)
