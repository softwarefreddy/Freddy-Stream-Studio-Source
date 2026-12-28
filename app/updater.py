"""Pure ZIP format inspection for local source snapshots. No execution or writes."""
import json
import zipfile

NAMES = ('studio.py', 'version.json', 'README.txt')
LIMIT = 5_000_000

def validate(payload):
    with zipfile.ZipFile(payload) as archive:
        members = archive.infolist()
        if len(members) != len(NAMES) or set(member.filename for member in members) != set(NAMES):
            raise ValueError('Unexpected backup entries.')
        files = {}
        for member in members:
            if member.is_dir() or not 0 < member.file_size <= LIMIT or member.flag_bits & 1:
                raise ValueError('Invalid snapshot entry.')
            with archive.open(member) as file:
                data = file.read(LIMIT + 1)
            if len(data) != member.file_size:
                raise ValueError('Invalid snapshot size.')
            files[member.filename] = data
    meta = json.loads(files['version.json'])
    if not isinstance(meta, dict) or meta.get('product') != 'Freddy Stream Studio' or not meta.get('version'):
        raise ValueError('Incorrect backup product.')
    compile(files['studio.py'], '<snapshot>', 'exec')
    return files, meta
