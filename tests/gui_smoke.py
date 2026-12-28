"""Windows-only offscreen app construction; never changes audio settings."""
import pathlib
import sys
app_dir = pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0, str(app_dir))
source = (app_dir / 'studio.py').read_text(encoding='utf-8')
# Execute declarations and startup configuration only, then construct the UI.
prefix, marker, _ = source.rpartition('app=QApplication(sys.argv);')
assert marker
ns = {'__file__': str(app_dir / 'studio.py'), '__name__': '__main__'}
exec(compile(prefix, str(app_dir / 'studio.py'), 'exec'), ns)
qt = ns['QApplication']([])
qt.setStyle('Fusion')
ns['mido'].set_backend('mido.backends.rtmidi')
# UI construction can enumerate native audio endpoints; actual hardware control requires manual test.
window = ns['Studio']()
assert window is not None
window.close()
print('Studio UI constructed.')
