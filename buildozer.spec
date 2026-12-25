[app]
title = Tombolarium
package.name = tombolarium
package.domain = it.gleva
source.dir = .
source.include_exts = py,png,jpg
version = 1.0
requirements = hostpython3==3.11.9,python3==3.11.9,kivy==2.3.1
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/assets/icona.png
presplash.filename = %(source.dir)s/assets/presplash.png
android.api = 33
android.minapi = 24
android.archs = arm64-v8a
android.ndk = 25b
android.accept_sdk_license = True
p4a.branch = master
[buildozer]
log_level = 2
