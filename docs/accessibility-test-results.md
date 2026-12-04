# TravelMate AI — Accessibility Test Results

**Test date:** 4 December 2026  
**Application under test:** TravelMate React chat interface, PR #29 preview  
**Tester:** Syakir (@syakirazmi)

## Recorded result

| Check | Result | Observation |
|---|---|---|
| Keyboard navigation with Tab | **Passed** | The tester confirmed that Tab could be used to navigate the chat and feedback controls. |
| Keyboard activation with Enter | **Passed** | The tester confirmed that Enter could be used to operate the chat and feedback controls. |
| Screen-reader announcements | Not verified | No screen-reader test result has been recorded. |
| Reduced-motion preference | Not verified | No test with the operating system's reduced-motion setting has been recorded. |
| Reverse navigation with Shift+Tab | Not verified | Not separately confirmed in the recorded manual check. |
| Mobile accessibility | Not verified | No mobile-device accessibility result has been recorded. |

## Automated checks

The accessibility change was included in [PR #29 — Improve accessibility of the TravelMate chat interface](https://github.com/DahnialTahir97/travelmate_ai_chatbot/pull/29). The associated GitHub Actions run completed successfully, including the Python test job and frontend production build.

Automated build and regression checks do not prove full accessibility conformance.

## Conclusion

The recorded manual check confirms basic keyboard navigation and Enter-key activation for the chat and feedback controls. This is a partial accessibility check, not a complete WCAG audit. Screen-reader behaviour, reduced-motion behaviour, reverse keyboard navigation and mobile accessibility remain to be tested before claiming broader accessibility conformance.

## Reproduction checklist

For any further accessibility review, use the deployed PR preview or current production build and record the browser, operating system, exact controls tested, observed result and date. Do not change a result to Passed until the corresponding manual test has been performed.
