import unittest
from io import StringIO
from airbyte_jev import transform

class Contract(unittest.TestCase):
    def test_blank_lines_are_ignored_and_non_records_pass(self):
        target=StringIO()
        transform(['\n', '{"type":"TRACE"}\n'],target,field='name',question='Synthetic')
        self.assertEqual(target.getvalue(),'{"type":"TRACE"}\n')

    def test_oversize_fails_before_parse_or_call(self):
        class Judge:
            def decide(self, _): self.fail("unexpected provider")
        with self.assertRaisesRegex(ValueError,'Line too long'):
            transform(['é'*600000],StringIO(),field='name',question='Synthetic',client=Judge())
