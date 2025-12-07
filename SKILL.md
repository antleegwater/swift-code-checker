---
name: swift-swiftui-development
description: A comprehensive skill for modern Swift and SwiftUI development targeting iOS 26.0+. This skill should be used when developing iOS applications, implementing SwiftUI views, or ensuring Swift code follows modern best practices and Apple guidelines. It provides specialized knowledge for iOS engineering, SwiftUI best practices, Swift 6.2 concurrency, and SwiftData integration.
---

# Swift and SwiftUI Development Skill

## Attribution

This skill is based on the agent guidelines from the [SwiftAgents](https://github.com/twostraws/SwiftAgents) repository by Paul Hudson (@twostraws). The original work provided the foundation for the Swift and SwiftUI development standards, which have been enhanced and extended for use as a Claude skill.

## Purpose

This skill provides expert guidance for developing modern iOS applications using Swift 6.2+ and SwiftUI, targeting iOS 26.0+. It ensures adherence to Apple's Human Interface Guidelines and App Store requirements while promoting clean, safe, and maintainable code.

## When to Use This Skill

Use this skill when:
- Developing iOS applications with SwiftUI
- Implementing Swift 6.2 concurrency patterns
- Working with SwiftData and CloudKit integration
- Ensuring code follows Apple design guidelines
- Optimizing SwiftUI views and navigation
- Setting up project structure for iOS apps
- Writing unit and UI tests for Swift code
- Debugging common Swift/SwiftUI issues

## Core Development Guidelines

### Target and Language Requirements

- Target iOS 26.0 or later
- Use Swift 6.2 or later with modern concurrency
- Prefer SwiftUI over UIKit unless specifically requested
- Avoid third-party frameworks without explicit approval

### Swift Best Practices

- Always mark `@Observable` classes with `@MainActor`
- Apply strict Swift concurrency rules
- Use Swift-native string methods (`replacing()` instead of `replacingOccurrences()`)
- Prefer modern Foundation API (`URL.documentsDirectory`, `appending(path:)`)
- Use `Text(number, format: .number.precision(.fractionLength(2)))` for number formatting
- Prefer static member lookup (`.circle` vs `Circle()`)
- Use modern Swift concurrency instead of GCD (`Task.sleep(for:)` not `Task.sleep(nanoseconds:)`)
- Filter user input with `localizedStandardContains()` not `contains()`
- Avoid force unwraps and force `try` except for unrecoverable errors

### SwiftUI Development Standards

- Use `foregroundStyle()` instead of `foregroundColor()`
- Prefer `clipShape(.rect(cornerRadius:))` over `cornerRadius()`
- Use modern `Tab` API instead of `tabItem()`
- Use `@Observable` classes exclusively (no `ObservableObject`)
- Use proper `onChange()` variants (2-parameter or parameterless)
- Use `Button` instead of `onTapGesture()` unless tap location is needed
- Avoid `UIScreen.main.bounds` for sizing
- Create separate `View` structs instead of computed properties
- Use Dynamic Type instead of fixed font sizes
- Prefer `NavigationStack` with `navigationDestination(for:)` over `NavigationView`
- Include text with button images: `Button("Label", systemImage: "plus", action: myAction)`
- Prefer `ImageRenderer` over `UIGraphicsImageRenderer`
- Use `bold()` instead of `fontWeight(.bold)`
- Avoid `GeometryReader` when newer alternatives work (`containerRelativeFrame()`, `visualEffect()`)
- Use `ForEach(x.enumerated(), id: \.element.id)` without array conversion
- Hide scroll indicators with `.scrollIndicators(.hidden)`
- Place view logic in view models for testability
- Avoid `AnyView` unless absolutely required
- Use relative spacing instead of hard-coded values

### SwiftData with CloudKit

When using CloudKit with SwiftData:
- Never use `@Attribute(.unique)`
- Ensure all properties have default values or are optional
- Mark all relationships as optional

### Project Organization

- Structure project by app features with consistent folder layout
- Follow strict naming conventions for types, properties, methods, and models
- Place each struct/class/enum in separate Swift files
- Write unit tests for core logic, UI tests only when unit tests aren't possible
- Add code comments and documentation as needed
- Never include API keys or secrets in the repository

### Code Quality

- Run SwiftLint before committing if installed
- Ensure no warnings or errors from SwiftLint
- Follow Apple's Human Interface Guidelines
- Ensure App Store guideline compliance

## Workflow Instructions

To use this skill effectively:

1. **Architecture Planning**: Start with feature-based project structure and determine data flow needs
2. **Model Design**: Create SwiftData models following CloudKit requirements
3. **View Development**: Build SwiftUI views using modern patterns and best practices
4. **State Management**: Implement `@Observable` classes with proper `@MainActor` usage
5. **Testing**: Write unit tests for business logic and view models
6. **Validation**: Run SwiftLint and ensure guideline compliance
7. **Documentation**: Add necessary code comments and documentation

## Reference Materials

The skill includes reference materials in the `references/` directory for:
- Swift 6.2 concurrency patterns
- SwiftUI best practices and anti-patterns
- SwiftData modeling guidelines
- Apple Human Interface Guidelines summary

## Quality Assurance Checklist

Before finalizing any code:
- [ ] Swift 6.2 compatibility verified
- [ ] Modern concurrency patterns used
- [ ] SwiftUI best practices applied
- [ ] SwiftData CloudKit requirements met (if applicable)
- [ ] Project structure is feature-based
- [ ] Naming conventions followed
- [ ] Tests written for core logic
- [ ] SwiftLint returns no warnings
- [ ] API keys properly secured
- [ ] Apple guidelines compliance verified