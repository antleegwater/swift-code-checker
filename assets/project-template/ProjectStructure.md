# iOS Project Structure Template

## Recommended Folder Structure for SwiftUI Apps

```
YourApp/
├── YourApp.xcodeproj
├── YourApp/
│   ├── App/
│   │   ├── YourAppApp.swift          # App entry point
│   │   └── ContentView.swift         # Root view
│   ├── Features/
│   │   ├── Home/
│   │   │   ├── Views/
│   │   │   │   ├── HomeView.swift
│   │   │   │   └── HomeItemView.swift
│   │   │   ├── ViewModels/
│   │   │   │   └── HomeViewModel.swift
│   │   │   └── Models/
│   │   │       └── HomeItem.swift
│   │   ├── Profile/
│   │   │   ├── Views/
│   │   │   ├── ViewModels/
│   │   │   └── Models/
│   │   └── Settings/
│   │       ├── Views/
│   │       ├── ViewModels/
│   │       └── Models/
│   ├── Shared/
│   │   ├── Components/
│   │   │   ├── CustomButton.swift
│   │   │   ├── LoadingView.swift
│   │   │   └── ErrorView.swift
│   │   ├── Extensions/
│   │   │   ├── View+Extensions.swift
│   │   │   ├── Color+Extensions.swift
│   │   │   └── String+Extensions.swift
│   │   ├── Utilities/
│   │   │   ├── Constants.swift
│   │   │   └── Helpers.swift
│   │   └── Models/
│   │       └── SharedModels.swift
│   ├── Services/
│   │   ├── NetworkService.swift
│   │   ├── CloudKitService.swift
│   │   └── NotificationService.swift
│   └── Resources/
│       ├── Assets.xcassets
│       ├── Localizable.strings
│       └── Info.plist
├── YourAppTests/
│   ├── UnitTests/
│   │   ├── HomeViewModelTests.swift
│   │   └── ServiceTests.swift
│   └── UITests/
│       └── YourAppUITests.swift
└── YourAppWidgetExtension/  (if applicable)
    ├── WidgetExtension.swift
    └── WidgetView.swift
```

## File Naming Conventions

### Views
- Use `View` suffix for SwiftUI views: `HomeView.swift`, `ProfileView.swift`
- Use descriptive names: `UserProfileHeaderView.swift` not `Header.swift`

### ViewModels
- Use `ViewModel` suffix: `HomeViewModel.swift`, `ProfileViewModel.swift`
- Match the corresponding view name: `SettingsView` → `SettingsViewModel`

### Models
- Use singular names: `User.swift`, `Task.swift`, `Category.swift`
- For SwiftData models: `Note.swift`, `Project.swift`

### Services
- Use `Service` suffix: `NetworkService.swift`, `StorageService.swift`
- Be specific about functionality: `AuthenticationService.swift`

### Extensions
- Use `+Extensions` pattern: `View+Extensions.swift`, `String+Extensions.swift`
- Group related extensions together

## Best Practices

### 1. Feature-Based Organization
- Group related functionality together (Views, ViewModels, Models)
- Keep features self-contained
- Minimize cross-feature dependencies

### 2. Shared Components
- Place reusable UI components in `Shared/Components/`
- Keep utilities and helpers in `Shared/Utilities/`
- Define shared models in `Shared/Models/`

### 3. Services Layer
- Isolate external dependencies (network, storage, notifications)
- Use protocol-oriented programming for testability
- Keep services focused on single responsibilities

### 4. Testing Structure
- Mirror the main app structure in tests
- Separate unit tests from UI tests
- Test business logic in ViewModels and Services