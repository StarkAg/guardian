# Guardian Sketchware Pro starter

`Guardian_Sketchware_Pro.swb` is a Sketchware Pro import backup with a single
screen for a device owner's local setup. Import it from Sketchware Pro's
project/backup import flow.

This is a deliberately limited port, not a feature-equivalent rewrite of the
Kotlin app. The original app's SMS-triggered location reporting, background
tracking, SIM-change monitoring, device-admin uninstall protection, and
Shizuku/root controls are not included. The starter asks for no permissions;
its two fields are saved only in the app's private preferences on that device.

To regenerate the backup, run:

```sh
python3 sketchware-pro/generate_project.py
```

OpenSSL is required to encode the `.swb` data files in the format Sketchware
Pro expects.
