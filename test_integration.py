import io
import json
import unittest
from airbyte_jev import transform

class ProtocolTest(unittest.TestCase):
    def test_record_enrichment_and_state_preservation(self):
        messages = [{'type':'RECORD','record':{'stream':'reviews','data':{'review':'excellent'},'emitted_at':42}},
                    {'type':'STATE','state':{'data':{'cursor':7}}}]
        output = io.StringIO()
        class Client:
            def decide(self, text):
                assert text == 'excellent'
                return {'route':'yes','probability':0.9,'state_sha256':'abc'}
        transform((json.dumps(m) for m in messages), output, field='review', question='Good?', client=Client())
        result = [json.loads(x) for x in output.getvalue().splitlines()]
        self.assertEqual('yes', result[0]['record']['data']['jev_route'])
        self.assertEqual(messages[1], result[1])
