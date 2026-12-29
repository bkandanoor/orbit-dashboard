# Orbit Dashboard: tasks

`[x]` means built, not verified on a watch. Verification is tracked separately.

## Built (version 2.16)
- [x] 1. Generator, schema check, previews and signed APK build (C1-C3, R12)
- [x] 2. Weather and date/clock (R1, R2)
- [x] 3. Sunrise/sunset, 50 cities including Singapore, location name (R3)
- [x] 4. Calories, steps, step goal (R4)
- [x] 5. Heart rate row with color rules; rounded value on main and dim screens (R5, R10)
- [x] 6. Side and bottom buttons with distinct names (R6)
- [x] 7. World clock and unread count (R7)
- [x] 8. Side rings; "Stress words and colors" Off/On (R8)
- [x] 9. Themes, fonts, colors, labels (R9)
- [x] 10. Both dim styles and six switches (R10)
- [x] 11. Store build script, listing text, privacy policy draft (R11)

## Verify on the watch
- [ ] 12. 68 bpm shows green (R5)
- [ ] 13. Every tap opens the expected app (R12)
- [ ] 14. Every setting does what it says, including Singapore (R3, R12)
- [ ] 15. Both dim styles look right and stay under 15% lit (R10)
- [ ] 16. Bottom icons clear the edge; side and bottom names are distinct in Customize (R6)
- [ ] 17. Stress words with ranged data (R8)

## Fix or decide
- [ ] 18. O1: change SPEC.md to "WhatsApp", or change the face to say "Messages"
- [ ] 19. O2: remove the purchases line from the privacy policy

## Publish to Google Play
- [ ] 20. Run `bundletool` and memory footprint checks
- [ ] 21. Test on a non-Samsung watch or emulator
- [ ] 22. Add date and support email to the privacy policy, then host it
- [ ] 23. Replace preview renders with real watch screenshots
- [ ] 24. Build the store bundle and sign it with a separate upload key
- [ ] 25. Create the Play Console app as Free and add the Wear OS form factor
- [ ] 26. Closed test with 12 testers for 14 days (personal accounts created after 13 November 2023)
- [ ] 27. Apply for production access and submit for review
