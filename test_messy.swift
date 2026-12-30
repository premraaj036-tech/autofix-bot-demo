import Foundation

struct Greeter {
  let name: String
  func greet() -> String {
    return "Hello, \(name)!"
  }
}
let g = Greeter(name: "World")
print(g.greet())
