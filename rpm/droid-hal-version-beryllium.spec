# From droid-hal-version/droid-hal-version-@DEVICE@.spec.template.

%define device beryllium
%define vendor xiaomi

# Manufacturer and device name to be shown in UI
%define vendor_pretty Xiaomi
%define device_pretty Poco F1

# Vibration: the native vibrator plugin drives /sys/class/leds/vibrator (no
# timed_output on this kernel). LED: mce drives the notification LED,
# /sys/class/leds/white; have_led adds mce-plugin-libhybris.
%define have_vibrator_native 1
%define have_led 1

%include droid-hal-version/droid-hal-version.inc
