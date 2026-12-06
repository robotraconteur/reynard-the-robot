# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['run.py'],
    pathex=[],
    binaries=[],
    datas=[('src/reynard_the_robot/web_static', 'reynard_the_robot/web_static')],
    hiddenimports=['engineio.async_drivers.threading', 'engineio.async_drivers.aiohttp', 'reynard_the_robot.main', 'reynard_the_robot.gui'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    # The GUI uses the system web view (pywebview); keep Qt out even if it is installed in the build environment
    excludes=['PySide6', 'shiboken6', 'PyQt5', 'PyQt6', 'qtpy'],
    noarchive=False,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='reynard-the-robot',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='src/reynard_the_robot/web_static/rricon.ico',
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='reynard-the-robot',
)
