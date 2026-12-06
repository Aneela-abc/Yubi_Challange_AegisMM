"""Yubi protocol boundary.

The assessment PDF does not define a wire schema. This adapter intentionally
fails closed until the official input/output contract is supplied. Map the
documented fields in parse_observation() and serialize_action(); do not guess.
"""
import json

class ProtocolNotConfigured(RuntimeError): pass

def parse_observation(payload):
    raise ProtocolNotConfigured("Yubi tournament schema not supplied; configure this adapter from official docs.")

def serialize_action(action):
    raise ProtocolNotConfigured("Yubi tournament schema not supplied; configure this adapter from official docs.")

def run_once(line):
    payload=json.loads(line)
    observation=parse_observation(payload)
    action=observation  # Replace with strategy decision after schema mapping.
    return json.dumps(serialize_action(action))
