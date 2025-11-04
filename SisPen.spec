# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['sistema.py'],
    pathex=[],
    binaries=[],
    datas=[('banco.db', '.'), ('gerar_pagamento.py', '.'), ('relatório_fita_crédito.py', '.'), ('gerar_fita_credito.py', '.'), ('exportar_excel.py', '.'), ('gerar_documentos.py', '.')],
    hiddenimports=['tkcalendar', 'babel.numbers'],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='SisPen',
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
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='SisPen',
)
