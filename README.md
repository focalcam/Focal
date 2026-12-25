<p align="center"><img src="media/focal.svg" alt="Focal" width="108"></p>

<h1 align="center">Focal</h1>
<p align="center">For people who hate overprocessed pictures.</p>
<p align="center"><strong>Android 10+ · v0.1.4 · by kiwilabs</strong></p>

<p align="center"><strong>Focal is closed source.</strong> The <a href="third-party/Outfit/OFL.txt">SIL Open Font License 1.1</a> applies only to the bundled Outfit font.</p>

<p align="center"><a href="https://github.com/vaibhxvvy/Focal/releases/download/v0.1.4/Focal-0.1.4.apk"><strong>Download Focal for Android</strong></a> &nbsp; · &nbsp; <a href="https://github.com/vaibhxvvy/Focal/releases/latest">Release notes</a> &nbsp; · &nbsp; <a href="https://github.com/vaibhxvvy/Focal/issues/new?template=device.yml">Report device compatibility</a></p>

![Focal landscape viewfinder with a lens selector, exposure controls and yellow shutter](media/viewfinder.png)

Focal is a rear-camera app for Android. Shoot a RAW negative, make a JPEG you can share, or save both. The controls sit beside the picture so you can frame a shot without covering your subject.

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
| S / ISO / M | Set shutter speed, ISO, or both. In either priority mode Focal meters the remaining value. |
| Steady | For still subjects, trade a slower shutter for lower ISO. Brace your phone. Use Normal for moving subjects. |
| XPAN | Compose in 65:24. The DNG keeps the full sensor image with a suggested crop. Some RAW editors ignore crop metadata. |
| Focus | Tap through supported distances (0.5 m, 1.5 m, 5 m and ∞), lock and Auto. Drag Focus for fine control. Double-tap for autofocus. |
| Tools | Choose a histogram, zebras, clipping warning or manual focus peaking. These use preview data. |

**XPAN** is Focal’s implementation of the panoramic framing format. It runs inside Focal and does not use a proprietary OPPO or Hasselblad image engine.

## Album in 0.1.4

Pull down to the viewfinder symbol and tap **Album**. **Photos** shows regular images and **RAW** shows DNGs. Tap to open and double-tap to zoom.

**In-app deletion is disabled in 0.1.4.** If you have 0.1.3, update before using Album. The previous build included permanent deletion that had only been tested in the interface. We removed the controls and the native Album deletion method pending device testing. Use your phone’s gallery to manage files.

## Quick adjustments

- Double-tap EV to zero it. Double-tap ISO or Speed to let the camera handle that setting. In Manual the other control stays fixed when priority modes are available.
- Double-tap a picture in Album to zoom, drag to inspect it and double-tap again to fit. For RAW, HEIF and very large photos, open the original for full detail.
- Noise reduction offers Off, Light (default) and Strong. It requests camera processing for the viewfinder and processed photos where supported. An additional JPEG pass starts at ISO 640 for Light and ISO 200 for Strong. It leaves DNG sensor data alone. Steady can lower noise on a stationary subject by using a longer exposure. Movement can blur the shot.
- Choose **Settings → Tap to capture → Off** to prevent accidental shots. The shutter button and long-press focus still work. Focal remembers this choice. You can also select one of eight accents, including red, and control sound and haptics separately.

## Make your own look

Choose five of 46 built-in looks or your custom filters for the camera, or select **Off**. Open **Settings → Filters → Focal Playground** to create a look and share it as a `.fcl` file. Import accepts Focal v1 filters up to 16 KB.

![Filters and five camera slots](media/filters.png)

Choose a border in **Settings → Frames**. The saved JPEG can include your device name, focal length, aperture, exposure time and ISO. Choose **None** for an image without a border. When supported, selecting a frame with RAW adds a framed JPEG alongside the original DNG.

![Preview of the Focal signature border and frame selector](media/frames.png)

## Device reports

[Share a compatibility report](https://github.com/vaibhxvvy/Focal/issues/new?template=device.yml) even if everything works. Include your phone, Android and Focal versions, visible lens labels and whether DNG appears and saves. Select **Unknown** if you don't know the Camera2 hardware level.

On our OPPO Find X9s (CPH2873), we opened the 15 mm, 24 mm and 73 mm equivalent rear cameras and saved DNGs with the main camera. We also tested the signed update from 0.1.3 to 0.1.4 and switched between the Photos and RAW tabs. These are our own checks.

## Compatibility and privacy

- Android 10 or later. This is an early release tested primarily on the OPPO Find X9s. Lens access, RAW, manual controls and resolutions depend on what each phone exposes through Camera2.
- HEIF requires a compatible camera and uses the native 4:3 frame with filters off. JPEG and HEIF processing can vary by manufacturer. Focal applies no creative filter to RAW pixels.
- The app runs offline, requires no account and requests camera and vibration permissions. It uses Android’s file picker for filter exchange. There is no internet permission.
- For a bug report, include your phone model, Android version, lens, capture format and steps to reproduce. GitHub issues are public. Remove personal details and location metadata before sharing photos.

## Verify the download

Package `studio.focal.camera` · release signer `CN=Focal, O=kiwilabs`

[APK SHA-256 checksum](https://github.com/vaibhxvvy/Focal/releases/download/v0.1.4/Focal-0.1.4.apk.sha256)

Signing certificate SHA-256

```
c5b2746db3410db80325671464bbd05d65052283fa75ad43d3e7ed4fa8b97fff
```

If you used an earlier debug build, Android will reject an in-place update because its signer is different. Back up photos and export custom filters before uninstalling a debug build. Removing it clears app settings.

This repository hosts official binary releases, documentation and issue reports. [Outfit font notice](third-party/Outfit/OFL.txt).
