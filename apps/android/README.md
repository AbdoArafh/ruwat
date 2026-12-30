# Android app

Not started yet. Decisions so far:

- Kotlin and Jetpack Compose, with the same design as [`../web`](../web/README.md).
- All mushafs are inside the app, so it never needs the internet.
- Android 5.0 and up if that brings no real trouble, otherwise 6.0 and up.
- No analytics, ads or Google Play Services, so it can be published on F-Droid.
- Reads `shared/` for names and interface text, and the mushaf file described in [`mushaf/FORMAT.md`](../../mushaf/FORMAT.md).
