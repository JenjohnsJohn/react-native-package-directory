# react-native-package-directory

React Native tools for a searchable product catalog.

**Developer preview · MIT**

## Choose a starting point

- [VisionCamera](https://react-native-vision-camera.com/) — Use a custom scanner when the host can supply native permissions.
- [Expo Camera](https://docs.expo.dev/versions/latest/sdk/camera/) — Prefer this for a small Expo proof of concept.
- [FlashList](https://shopify.github.io/flash-list/) — Measure cell recycling with a representative product fixture.
- [React Native Testing Library](https://callstack.github.io/react-native-testing-library/) — Test the manual product lookup with fake scan results.

## Try it

Enter a product code using the device camera and then a keyboard. Feed identical product IDs through both paths and check the same row opens. Compare cold-start and offline behavior.

Search the [catalog](resources.json) with Python 3. Tests check local links and filtering. Verify compatibility, license and availability upstream before adopting.

## Check locally

```sh
python3 -m unittest
python3 search.py 'VisionCamera'
```

See [next steps](ROADMAP.md) and [contribution guidance](CONTRIBUTING.md).
