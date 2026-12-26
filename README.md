<p align="center"><img src="media/focal.svg" alt="FocalCam" width="108"></p>

<h1 align="center">FocalCam by kiwilabs</h1>
<p align="center">For people who hate overprocessed pictures.</p>
<p align="center"><strong>Android 10+ · v0.1.4 · build 9 · by kiwilabs</strong></p>

<p align="center"><strong>FocalCam is closed source.</strong> The <a href="third-party/Outfit/OFL.txt">SIL Open Font License 1.1</a> applies only to the bundled Outfit font.</p>

<p align="center"><a href="https://github.com/focalcam/Focal/releases/download/v0.1.4/Focal-0.1.4.apk"><strong>Download FocalCam for Android</strong></a> &nbsp; · &nbsp; <a href="https://github.com/focalcam/Focal/releases/latest">Release notes</a> &nbsp; · &nbsp; <a href="https://github.com/focalcam/Focal/issues/new?template=device.yml">Report device compatibility</a></p>

[![Stable APK downloads](https://focalcam.pages.dev/downloads/stable.svg)](https://github.com/focalcam/Focal/blob/main/STATS.md) [![Test APK downloads](https://focalcam.pages.dev/downloads/testers.svg)](https://github.com/focalcam/Focal-Testers/releases)
[![Open issues](https://img.shields.io/github/issues-raw/focalcam/Focal?label=open%20issues&style=flat-square)](https://github.com/focalcam/Focal/issues)
[![Bugs](https://img.shields.io/github/issues-raw/focalcam/Focal/bug?label=bugs&style=flat-square)](https://github.com/focalcam/Focal/labels/bug)
[![Feature requests](https://img.shields.io/github/issues-raw/focalcam/Focal/enhancement?label=feature%20requests&style=flat-square)](https://github.com/focalcam/Focal/labels/enhancement)
[![Device reports](https://img.shields.io/github/issues-raw/focalcam/Focal/device-report?label=device%20reports&style=flat-square)](https://github.com/focalcam/Focal/labels/device-report)

[Report a bug](https://github.com/focalcam/Focal/issues/new?template=bug.yml) · [Suggest a feature](https://github.com/focalcam/Focal/issues/new?template=feature.yml) · [Release statistics](STATS.md)

> **Name change** — The stable download is build 9 and still installs as Focal. These previews show the upcoming FocalCam interface with an AI-generated sample scene.

![FocalCam landscape viewfinder with a lens selector, exposure controls and dark orange shutter](media/viewfinder.png)

FocalCam is a rear-camera app for Android. Shoot a RAW negative, make a JPEG you can share, or save both. The controls sit beside the picture so you can frame a shot without covering your subject.

*The interface previews use the built-in sample photograph and illustrative camera readings.*

## First shot

1. Download the APK above, open it on your phone and follow Android’s installation prompts. Grant camera access.
2. Drag the opening chevron toward the viewfinder. Hold your subject to focus on supported cameras. Tap the viewfinder once or press the shutter to shoot.
3. Drag the white divider to change the aspect ratio. Pull it all the way up in portrait or left in landscape to open Settings.
4. Choose **DNG + JPG** if you want both files. Photos are saved in `Pictures/Focal`. Pull down from the top of the viewfinder and tap **Album** to review them.

## Choose how you shoot

| Control | What it does |
| --- | --- |
| Auto | Adjust exposure compensation while the camera meters ISO and shutter speed. |
| S / ISO / M | Set shutter speed, ISO, or both. In either priority mode FocalCam meters the remaining value. |
| Steady | For still subjects, trade a slower shutter for lower ISO. Brace your phone. Use Normal for moving subjects. |
| Pano 65:24 | Compose in 65:24. The DNG keeps the full sensor image with a suggested crop. Some RAW editors ignore crop metadata. |
| Focus | Tap through supported distances (0.5 m, 1.5 m, 5 m and ∞), lock and Auto. Drag Focus for fine control. Double-tap for autofocus. |
| Tools | Choose a histogram, zebras, clipping warning or manual focus peaking. These use preview data. |

Pano uses a 65:24 landscape or 24:65 portrait crop.

## Album in 0.1.4

Pull down to the viewfinder symbol and tap **Album**. **Photos** shows regular images and **RAW** shows DNGs. Tap to open and double-tap to zoom.

**Remove from FocalCam** only hides selected files in this app. Tap **Select**, choose the files, then confirm **Remove from FocalCam**. Tap **Trash → Select → Restore** to show them again. Trash appears when you have hidden files. The original photos stay in your phone’s gallery, and hiding a JPEG leaves its DNG visible. This does not free storage or protect private images. Clearing app data resets the hidden list.

If you downloaded the earlier 0.1.4 build 6, install build 9 from the link above for these controls. If you have 0.1.3, update before managing photos. That older build included permanent deletion.

## Quick adjustments

- Double-tap EV to zero it. Double-tap ISO or Speed to let the camera handle that setting. In Manual the other control stays fixed when priority modes are available.
- Double-tap a picture in Album to zoom, drag to inspect it and double-tap again to fit. For RAW, HEIF and very large photos, open the original for full detail.
- Noise reduction offers Off, Light (default) and Strong. It requests camera processing for the viewfinder and processed photos where supported. An additional JPEG pass starts at ISO 640 for Light and ISO 200 for Strong. It leaves DNG sensor data alone. Steady can lower noise on a stationary subject by using a longer exposure. Movement can blur the shot.
- Choose **Settings → Tap to capture → Off** to prevent accidental shots. The shutter button and long-press focus still work. FocalCam remembers this choice. You can also select one of eight accents, including red, and control sound and haptics separately.

## Make your own look

Choose five of 46 built-in looks or your custom filters for the camera, or select **Off**. Open **Settings → Filters → FocalCam Playground** to create a look and share it as a `.fcl` file. Import accepts FocalCam v1 filters up to 16 KB.

![Filters and five camera slots](media/filters.png)

Choose a border in **Settings → Frames**. The saved JPEG can include your device name, focal length, aperture, exposure time and ISO. Choose **None** for an image without a border. When supported, selecting a frame with RAW adds a framed JPEG alongside the original DNG.

![Preview of the FocalCam signature border and frame selector](media/frames.png)

## Testing experimental builds

[**FocalCam Testers**](https://github.com/focalcam/Focal-Testers) hosts experimental APKs and camera switching reports. Stable build 9 remains the recommended download. Tester build 12 supports copying camera reports and has no internet permission. Read the installation and rollback notes before switching.

## Device reports

[Share a compatibility report](https://github.com/focalcam/Focal/issues/new?template=device.yml) even if everything works. Include your phone, Android and FocalCam versions, visible lens labels and whether DNG appears and saves. Select **Unknown** if you don't know the Camera2 hardware level.

On our OPPO Find X9s (CPH2873), we opened the 15 mm, 24 mm and 73 mm equivalent rear cameras and saved DNGs with the main camera. We tested hiding a JPEG in FocalCam, restarting the app and restoring it. Both the original JPEG and DNG remained in Android’s media library with unchanged checksums. These are our own checks.

## Compatibility and privacy

- Android 10 or later. This is an early release tested primarily on the OPPO Find X9s. Lens access, RAW, manual controls and resolutions depend on what each phone exposes through Camera2.
- HEIF requires a compatible camera and uses the native 4:3 frame with filters off. JPEG and HEIF processing can vary by manufacturer. FocalCam applies no creative filter to RAW pixels.
- The app runs offline, requires no account and requests camera and vibration permissions. It uses Android’s file picker for filter exchange. There is no internet permission.
- For a bug report, include your phone model, Android version, lens, capture format and steps to reproduce. GitHub issues are public. Remove personal details and location metadata before sharing photos.

## Verify the download

Package `studio.focal.camera` · release signer `CN=Focal, O=kiwilabs`

[APK SHA-256 checksum](https://github.com/focalcam/Focal/releases/download/v0.1.4/Focal-0.1.4.apk.sha256)

Signing certificate SHA-256

```
c5b2746db3410db80325671464bbd05d65052283fa75ad43d3e7ed4fa8b97fff
```

If you used an earlier debug build, Android will reject an in-place update because its signer is different. Back up photos and export custom filters before uninstalling a debug build. Removing it clears app settings.

This repository hosts official binary releases, documentation and issue reports. [Outfit font notice](third-party/Outfit/OFL.txt).
