# Swift 6.2 Concurrency Best Practices

## Modern Concurrency Patterns

### MainActor Usage
```swift
@MainActor
class ViewModel: ObservableObject {
    @Published var data: [String] = []

    // UI updates must be on main actor
    func updateUI() {
        data.append("New item")
    }

    // Can use Task for background work
    func fetchData() async {
        let result = await performBackgroundWork()
        // Result automatically comes back to main actor
        data.append(result)
    }
}
```

### Async/Await Patterns
```swift
// Preferred: Structured concurrency
func loadData() async throws {
    async let user = fetchUser()
    async let posts = fetchPosts()

    let (userData, postData) = try await (user, posts)
    process(userData, posts: postData)
}

// Avoid: Unstructured concurrency without reason
func loadData() {
    Task {
        let user = await fetchUser()
        await MainActor.run {
            self.user = user
        }
    } // ❌ Use structured patterns instead
}
```

### Actor Isolation
```swift
actor DataManager {
    private var cache: [String: Data] = [:]

    func get(_ key: String) -> Data? {
        return cache[key]
    }

    func set(_ data: Data, forKey key: String) {
        cache[key] = data
    }
}
```

### Task Cancellation
```swift
func longRunningTask() async {
    for await item in stream {
        // Check for cancellation
        Task.checkCancellation()

        // Process item
        process(item)
    }
}
```

## Concurrency Pitfalls

### Avoid:
```swift
// ❌ Don't use GCD directly
DispatchQueue.main.async {
    self.value = newValue
}

// ❌ Don't mix async/await with completion handlers
func fetch() async -> Result<Data, Error> {
    return await withCheckedContinuation { continuation in
        legacyFetch { result in
            continuation.resume(returning: result)
        }
    }
}

// ✅ Use proper async patterns instead
func fetch() async throws -> Data {
    return try await modernFetch()
}
```

### Data Races
```swift
// ❌ This can cause data races
class Counter {
    var value: Int = 0

    func increment() {
        value += 1 // Not thread-safe
    }
}

// ✅ Use actor or @MainActor
@MainActor
class SafeCounter {
    var value: Int = 0

    func increment() {
        value += 1 // Thread-safe
    }
}
```

## Testing Async Code

```swift
func testAsyncOperation() async throws {
    let viewModel = ViewModel()

    await viewModel.loadData()

    XCTAssertEqual(viewModel.items.count, expectedCount)
}

func testAsyncError() async {
    do {
        try await viewModel.failingOperation()
        XCTFail("Should have thrown an error")
    } catch {
        XCTAssertNotNil(error)
    }
}
```

## Performance Considerations

- Use `Task.sleep(for:)` instead of `Task.sleep(nanoseconds:)`
- Prefer structured concurrency over unstructured when possible
- Be mindful of actor isolation crossing
- Use `isolated` parameters when working with actors in performance-critical code