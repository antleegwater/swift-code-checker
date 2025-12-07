# SwiftData with CloudKit Guidelines

## Model Definition

### Core Requirements
```swift
import SwiftData
import CloudKit

// ✅ Correct: All properties have defaults or are optional
@Model
final class Note {
    var title: String = "" // Default value
    var content: String?   // Optional
    var created: Date = Date.now // Default value
    var modified: Date?

    // Relationships must be optional
    var category: Category?

    // ❌ Never use @Attribute(.unique) with CloudKit
    // var id: UUID // Will cause CloudKit sync issues
}

@Model
final class Category {
    var name: String = ""
    var notes: [Note]? // Optional relationship
}
```

### CloudKit Configuration
```swift
import SwiftData
import CloudKit

@main
struct YourApp: App {
    var body: some Scene {
        WindowGroup {
            ContentView()
        }
        .modelContainer(for: [Note.self, Category.self]) { container in
            // Enable CloudKit
            if !CloudKitContainer.shared.isConfigured {
                container.registerCloudKitSchemas()
            }
        }
    }
}
```

## Best Practices

### Data Modeling
```swift
// ✅ Good: Simple model with clear relationships
@Model
class Project {
    var name: String = ""
    var created: Date = Date.now
    var isCompleted: Bool = false

    var tasks: [Task]? // Optional one-to-many
    var owner: User?   // Optional many-to-one

    // Computed properties work well
    var activeTasks: [Task] {
        return tasks?.filter { !$0.isCompleted } ?? []
    }
}

@Model
class Task {
    var title: String = ""
    var dueDate: Date?
    var isCompleted: Bool = false

    // Back reference for relationship
    var project: Project?
}
```

### Queries and Filtering
```swift
// ✅ Use descriptor-based queries
let descriptor = FetchDescriptor<Project>(
    predicate: #Predicate { $0.isCompleted == false },
    sortBy: [SortDescriptor(\.created, order: .reverse)]
)

// For CloudKit-aware apps, be careful with complex predicates
let safeDescriptor = FetchDescriptor<Project>(
    predicate: #Predicate { project in
        project.created > Date.now.addingTimeInterval(-86400) // Last 24 hours
    }
)
```

### Error Handling
```swift
actor CloudKitManager {
    func syncData() async throws {
        do {
            // CloudKit operation
            try await container.sync()
        } catch {
            // Handle CloudKit-specific errors
            if let cloudError = error as? CKError {
                switch cloudError.code {
                case .networkFailure, .networkUnavailable:
                    // Handle network issues
                    throw SyncError.networkUnavailable
                case .quotaExceeded:
                    // Handle storage quota
                    throw SyncError.quotaExceeded
                default:
                    throw SyncError.unknown(cloudError)
                }
            }
            throw error
        }
    }
}
```

## Common CloudKit Issues

### Data Conflicts
```swift
// Handle conflicts gracefully
func handleConflict<T: PersistentModel>(_ model: T) async throws {
    do {
        try await modelContext.save()
    } catch {
        // Handle merge conflicts
        if let conflictError = error as? NSError,
           conflictError.code == NSManagedObjectMergeError {
            // Resolve conflict based on business logic
            try await resolveConflict(for: model)
        } else {
            throw error
        }
    }
}
```

### Sync Monitoring
```swift
@MainActor
class SyncStatus: ObservableObject {
    @Published var isSyncing: Bool = false
    @Published var lastSync: Date?
    @Published var syncError: Error?

    func startSync() {
        isSyncing = true
        syncError = nil
    }

    func completeSync(with error: Error? = nil) {
        isSyncing = false
        lastSync = Date.now
        syncError = error
    }
}
```

## Performance Tips

- Use batch operations for multiple updates
- Limit query results with pagination
- Implement proper caching strategies
- Monitor CloudKit quota usage
- Test sync behavior under various network conditions