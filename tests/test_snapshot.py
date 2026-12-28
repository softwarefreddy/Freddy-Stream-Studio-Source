import io, json, pathlib, sys, unittest, zipfile
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'app'))
from updater import validate

class SnapshotInspection(unittest.TestCase):
    def make(self, entries):
        data = io.BytesIO()
        with zipfile.ZipFile(data,'w') as z:
            for name, value in entries:
                z.writestr(name,value)
        data.seek(0)
        return data
    def setUp(self):
        self.entries=[('studio.py',b'print(1)'),('version.json',json.dumps({'product':'Freddy Stream Studio','version':'V1'})),('README.txt',b'Example')]
    def test_valid(self):
        files, metadata = validate(self.make(self.entries))
        self.assertEqual(set(files), {'studio.py','README.txt','version.json'})
        self.assertEqual(metadata['product'],'Freddy Stream Studio')
    def test_extra_path(self):
        with self.assertRaises(ValueError): validate(self.make(self.entries+[('../payload.py',b'pass')]))
    def test_duplicate(self):
        with self.assertRaises(ValueError): validate(self.make(self.entries+[('studio.py',b'pass')]))
    def test_invalid_product(self):
        with self.assertRaises(ValueError): validate(self.make([self.entries[0],('version.json','{"product":"wrong"}'),self.entries[2]]))
    def test_bad_code(self):
        with self.assertRaises(SyntaxError): validate(self.make([('studio.py','!!'),*self.entries[1:]]))

if __name__ == '__main__': unittest.main()
