# From droid-hal-version/droid-hal-version-@DEVICE@.spec.template (DVD_PIN).

%define device beryllium
%define vendor xiaomi

# Manufacturer and device name to be shown in UI
%define vendor_pretty Xiaomi
%define device_pretty Poco F1

# Template defaults; unverified for this device (settle on the device:
# vibrator HAL and /sys/class/leds in the inventory).
%define have_vibrator_native 1
%define have_led 1

%include droid-hal-version/droid-hal-version.inc
