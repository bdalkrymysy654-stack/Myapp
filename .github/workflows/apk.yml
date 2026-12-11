name: Build APK
on: [push, workflow_dispatch]

jobs:
  build:
    runs-on: ubuntu-latest
    container:
      image: kivy/buildozer:latest
      options: --user root
    steps:
      - uses: actions/checkout@v4

      - name: Update Buildozer and SDK Tools
        run: |
          pip install --upgrade buildozer python-for-android
          yes | sdkmanager "build-tools;34.0.0" "platforms;android-34" || true

      - name: Build APK
        run: |
          git config --global --add safe.directory $GITHUB_WORKSPACE
          yes | buildozer -v android debug

      - name: Upload APK
        uses: actions/upload-artifact@v4
        with:
          name: my-apk
          path: bin/*.apk
