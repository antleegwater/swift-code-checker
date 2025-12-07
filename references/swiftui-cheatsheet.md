# SwiftUI Best Practices Cheatsheet

## Modern SwiftUI Patterns

### View Modifiers
```swift
// Preferred: foregroundStyle
Text("Hello").foregroundStyle(.blue)

// Preferred: clipShape with corner radius
Rectangle().clipShape(.rect(cornerRadius: 12))

// Preferred: scroll indicators
ScrollView { ... }.scrollIndicators(.hidden)
```

### Button Usage
```swift
// Preferred: Button with system image
Button("Add Item", systemImage: "plus") {
    addItem()
}

// Only use onTapGesture when location matters
Text("Tap").onTapGesture { location in
    // Handle tap location
}
```

### Number Formatting
```swift
// Preferred: Format protocol
Text(price, format: .currency(code: "USD"))
Text(percentage, format: .percent.precision(.fractionLength(1)))

// Avoid: String formatting
Text(String(format: "%.2f", number)) // ❌
```

### Navigation
```swift
NavigationStack {
    List(items) { item in
        NavigationLink(item.name, value: item)
    }
    .navigationDestination(for: Item.self) { item in
        ItemDetailView(item: item)
    }
}
```

### ForEach with Enumerated
```swift
// Preferred: Direct enumerated usage
ForEach(array.enumerated(), id: \.element.id) { index, element in
    // Use index and element
}

// Avoid: Array conversion
ForEach(Array(array.enumerated()), id: \.element.id) // ❌
```

## State Management

### Observable Classes
```swift
@MainActor
class ViewModel: ObservableObject {
    @Published var items: [Item] = []

    func addItem() {
        // State modification logic
    }
}
```

### Environment Values
```swift
struct ContentView: View {
    @Environment(\.colorScheme) private var colorScheme
    @Environment(\.dismiss) private var dismiss

    var body: some View {
        // Use environment values
    }
}
```

## Common Anti-Patterns to Avoid

### Don't Use:
- `@StateObject` (use `@State` with `@Observable`)
- `ObservableObject` (use `@Observable`)
- `onChange(of:) { }` single-parameter variant
- `GeometryReader` when alternatives exist
- Hard-coded padding values
- `AnyView` unless necessary
- Force unwraps without justification