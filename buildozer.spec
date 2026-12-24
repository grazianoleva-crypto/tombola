[app]
title = Tombolarium
package.name = tombolarium
package.domain = it.gleva
source.dir = .
source.include_exts = py,png,jpg
version = 1.0
requirements = python3,kivy
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/assets/icona.png
presplash.filename = %(source.dir)s/assets/sfondo.jpg
android.api = 33
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
[buildozer]
log_level = 2
