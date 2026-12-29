"""Portable, offline documentation change contract tests."""
from pathlib import Path
import copy
import sys
import unittest

root = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(root/'scripts/lib'))
import documentation_impact as impact


class Impact(unittest.TestCase):
    def setUp(self):
        self.data = impact.load((root/'scripts/tests/documentation-impact/fixtures/current.json').read_bytes())
        self.entry = self.data['entries'][0]
        self.paths = {'src.txt': (b'old', b'new')}
        self.files = {'README.md': b'# Start', 'src.txt': b'new'}
        self.bind()

    def bind(self):
        self.data.update(changedPaths=sorted(self.paths), changeSetSha256=impact.digest(self.paths))

    def check(self):
        def read(name):
            if name not in self.files:
                raise ValueError(name)
            return self.files[name]
        return impact.validate(self.data, self.paths, read)

    def rejected(self):
        with self.assertRaises(ValueError):
            self.check()

    def test_examples(self):
        item = dict(document='README.md', contains=['Start'], workingDirectory='.', file='src.txt')
        self.entry['exampleChecks'] = [item]
        self.assertTrue(self.check())
        for field, invalid in [('contains', ['--missing']), ('file', 'old.dll'),
                               ('workingDirectory', 'wrong'), ('workingDirectory', '..')]:
            before = item[field]
            item[field] = invalid
            self.rejected()
            item[field] = before

    def test_pr_body(self):
        import documentation_ci as ci
        pr = dict(user=dict(login='person', type='User'), body='- [x] NoUpdateRequired')
        self.assertIsNone(ci.check_event(dict(pull_request=pr), self.paths, True, self.data))
        for body in ('', '- [x] UpdateRequired', pr['body'] + chr(10) + pr['body']):
            pr['body'] = body
            with self.assertRaises(ValueError):
                ci.check_event(dict(pull_request=pr), self.paths, True, self.data)

    def test_decision(self):
        self.assertTrue(self.check())
        self.entry.pop('decision')
        self.rejected()

    def test_multiple(self):
        extra = copy.deepcopy(self.entry)
        self.data['entries'].append(extra)
        self.rejected()
        self.entry.update(changedPaths=['src.txt'])
        self.paths['test']= (None, b'test')
        self.bind()
        extra.update(changeId='CHG002',changedPaths=['test'])
        self.assertTrue(self.check())
        extra.update(changedPaths=['src.txt'])
        self.rejected()

    def test_no_update(self):
        for key in ('rationale','planningReview','finalReview','reviewedDocuments','exampleVerification','languageParity','validationResults'):
            value = self.entry.pop(key)
            self.rejected()
            self.entry[key]=value

    def test_stale(self):
        self.paths['src.txt']=(b'old', b'another')
        self.rejected()
        self.bind()
        self.data['changedPaths']=[]
        self.rejected()

    def test_documents_and_links(self):
        self.entry.update(decision='UpdateRequired',documents=['README.md'],affectedDocuments=['README.md'])
        self.rejected()
        self.paths['README.md']=(b'old',self.files['README.md'])
        self.bind()
        self.assertTrue(self.check())
        self.files['README.md']=b'[missing](missing.md)'
        self.paths['README.md']=(b'old',self.files['README.md'])
        self.bind()
        self.rejected()
        self.files['missing.md']=b'#ok'
        self.entry['languagePartners']=['en.md']
        self.rejected()

    def test_generated(self):
        self.entry.update(decision='GeneratedUpdate',documents=['README.md'],affectedDocuments=['README.md'],
                          generatedSource={'path':'src.txt','renderer':'never run text'})
        self.paths['README.md']=(None,b'# Start')
        self.bind()
        self.rejected()
        self.entry['generatedSource']['outputs']={'README.md':impact.sha(b'# Start')}
        self.rejected()
        self.entry['changedPaths'] = ['README.md']
        source = dict(self.entry, changeId='CHG002', decision='UpdateRequired',
                      reviewedDocuments=['src.txt'], affectedDocuments=['src.txt'],
                      documents=['src.txt'], changedPaths=['src.txt'])
        source.pop('generatedSource')
        self.data['entries'].append(source)
        self.assertTrue(self.check())
        self.entry['generatedSource']['outputs']['README.md']='0'*64
        self.rejected()

    def test_followup(self):
        self.entry.update(decision='FollowUp',risk='User guide mismatch',criticality='Usage')
        self.rejected()
        self.entry.update(scopeReason='External guide',dueDate='2099-01-02')
        self.rejected()
        self.entry.update(acceptedRiskEvidence='acceptance.md')
        self.rejected()
        self.files['acceptance.md']=b'Accepted by owner'
        self.assertTrue(self.check())
        self.entry.update(dueDate='2000-01-01')
        self.rejected()

    def test_boundary(self):
        for path in ('../etc','/etc','a/../outside','C:/tmp/file','bad\\file'):
            self.entry['evidence']=path
            self.rejected()
        with self.assertRaises(ValueError):
            impact.load('{"decision":1,"decision":2}')

    def test_legacy_not_current(self):
        for v in ['1.0','1.1']:
            self.data['schemaVersion']=v
            self.rejected()


if __name__ == '__main__':
    unittest.main()
