---
name: webapp-testing
description: Use when validating web interfaces, browser workflows, responsive behavior, forms, navigation, or end-to-end user journeys.
---

# Web Application Testing

Use browser automation such as Playwright when available. The upstream ecosystem includes Anthropic's webapp-testing skill: https://github.com/anthropics/skills

## Test from the user's perspective

1. Identify critical user journeys and expected outcomes.
2. Start the app using the repository's documented command and wait for a confirmed ready state.
3. Test the main path, important alternate paths, validation, and error recovery.
4. Use semantic locators and accessible names rather than brittle CSS selectors where possible.
5. Verify navigation, forms, dialogs, keyboard behavior, and state persistence where required.
6. Capture screenshots at representative mobile and desktop viewports when supported.

## Coverage checklist

- First load and refresh.
- Navigation and deep links.
- Empty, loading, success, and failure states.
- Invalid and boundary form inputs.
- Keyboard-only operation and visible focus.
- Responsive layout and overflow.
- Console errors and failed network requests, where observable.
- Authentication boundaries without exposing real credentials.

## Reliability

- Use deterministic test data and isolated test accounts.
- Avoid depending on arbitrary sleeps; wait for observable conditions.
- Clean up only test data created by the test.
- Keep secrets out of screenshots, traces, and logs.

## Reporting

List the browser, viewport, journeys, assertions, screenshots, and tests actually run. Clearly state anything that could not be tested because the browser or runtime was unavailable.
